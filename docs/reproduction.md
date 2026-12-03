# 収集・学習・実機評価の手順

保存設定とコマンド履歴を基にまとめた手順です。接続先とカメラは環境変数で指定します。

## 準備と収集

[LeRobot公式SO101ドキュメント](https://huggingface.co/docs/lerobot/so101)に従って組み立て、モーター設定、リーダー／フォロワーのキャリブレーション、2カメラの確認を行う構成です。確認したローカルソースは0.4.0相当です。現行CLIと相違する場合はその版の `lerobot-record --help` と照合します。

収集履歴では、SO101 follower/leader、front/wristカメラ、30fps、消しゴム配置の言語指示を使っています。episode上限は当初30秒、その後15秒のコマンドが残っています。各episodeの実際の長さは保存フレーム数で確認できます。

```bash
# 手順例。FOLLOWER_PORT / LEADER_PORT / CAMERAS_JSONは本人の環境で指定する。
# CAMERAS_JSONはfrontとwristの2視点、各640×480・30fps。
lerobot-record \
  --robot.type=so101_follower --robot.port="$FOLLOWER_PORT" \
  --robot.id=portfolio_follower --robot.cameras="$CAMERAS_JSON" \
  --teleop.type=so101_leader --teleop.port="$LEADER_PORT" \
  --teleop.id=portfolio_leader \
  --dataset.repo_id=local/dart-eraser-placement \
  --dataset.root=data/dart-eraser-placement \
  --dataset.single_task="Pick up the white eraser and place it on the center of the dartboard" \
  --dataset.fps=30 --dataset.episode_time_s=15 --dataset.num_episodes=5 \
  --dataset.push_to_hub=false
```

上のコマンドはデバイスID・保存先をローカル用に変更した例です。収集先には新規ディレクトリを指定します。

## 学習

`configs/step-*.recorded.json` は保存点からの設定記録、`configs/train.local.json` はアップロードを無効化し、データroot・出力先をローカル用へ変更した設定です。

```bash
# 学習の実行
lerobot-train --config_path=configs/train.local.json
```

ACT：chunk=100、実行長=100、ResNet18 ImageNet初期値、VAEあり・KL weight=10、batch=8、lr=1e-5、seed=1000、100k steps、20kごと保存。画像拡張は無効。学習コード自体はLeRobotの機能です。

## 評価と記録

実機推論はLeRobotのrecord機能でpolicy pathを指定する構成です。過去の履歴には20k・40kを指定した例があります。checkpointごとに別の評価データ保存先を使い、混在を防ぐ形に整理します。

```bash
# 20kの保存点で実機評価
lerobot-record \
  --robot.type=so101_follower --robot.port="$FOLLOWER_PORT" \
  --robot.id=portfolio_follower --robot.cameras="$CAMERAS_JSON" \
  --policy.path=outputs/train/act-dart-eraser-reproduction/checkpoints/020000/pretrained_model \
  --dataset.repo_id=local/eval-act-20k --dataset.root=data/eval-act-20k \
  --dataset.single_task="Pick up the white eraser and place it on the center of the dartboard" \
  --dataset.fps=30 --dataset.episode_time_s=15 --dataset.num_episodes=5 \
  --dataset.push_to_hub=false
```

評価方法の改善案は[今後取り組みたいこと](next_steps.md)にまとめています。

既存記録だけの軽い確認は `python3 -B evaluation/check_records.py` で行えます。設定とCSVの整合性を検査します。
