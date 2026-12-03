# 収集・学習・実機評価の手順整理

以下は保存設定・履歴・公式CLIを基に整えた手順で、今回実行していません。実機の接続先は環境ごとに指定するプレースホルダとし、元の接続情報を載せません。

## 準備と収集

[LeRobot公式SO101ドキュメント](https://huggingface.co/docs/lerobot/so101)に従って組み立て、モーター設定、リーダー／フォロワーのキャリブレーション、2カメラの確認を行う構成です。確認したローカルソースは0.4.0相当です。現行CLIと相違する場合はその版の `lerobot-record --help` と照合します。

収集履歴では、SO101 follower/leader、front/wristカメラ、30fps、消しゴム配置の言語指示を使っています。episode上限は当初30秒、その後15秒のコマンドが残っています。上限値は実際の全episode長を意味せず、保存されたフレーム数を優先します。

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

これは過去コマンドの完全な複製ではありません。デバイスID・保存先を変更しアップロードを無効化した例です。既存35エピソードを上書きしない新規の保存先で利用します。デモの開始姿勢、物体配置、終端動作をどうそろえるかは次の収集前に決めます。過去にその条件を統一していたとは断定しません。

## 学習

`configs/step-*.recorded.json` は保存点からの設定記録、`configs/train.local.json` はアップロードを無効化し、データroot・出力先をローカル用へ変更した再現候補です。データ本体は含めていません。

```bash
# 学習を行う場合だけ実行する。今回未実行。
lerobot-train --config_path=configs/train.local.json
```

ACT：chunk=100、実行長=100、ResNet18 ImageNet初期値、VAEあり・KL weight=10、batch=8、lr=1e-5、seed=1000、100k steps、20kごと保存。画像拡張は無効。学習コード自体はLeRobotの機能です。

## 評価と記録

実機推論はLeRobotのrecord機能でpolicy pathを指定する構成です。過去の履歴には20k・40kを指定した例があります。checkpointごとに別の評価データ保存先を使い、混在を防ぐ形に整理します。

```bash
# 例：20k。実機を動かすため、資料確認だけの場合は実行しない。
lerobot-record \
  --robot.type=so101_follower --robot.port="$FOLLOWER_PORT" \
  --robot.id=portfolio_follower --robot.cameras="$CAMERAS_JSON" \
  --policy.path=outputs/train/act-dart-eraser-reproduction/checkpoints/020000/pretrained_model \
  --dataset.repo_id=local/eval-act-20k --dataset.root=data/eval-act-20k \
  --dataset.single_task="Pick up the white eraser and place it on the center of the dartboard" \
  --dataset.fps=30 --dataset.episode_time_s=15 --dataset.num_episodes=5 \
  --dataset.push_to_hub=false
```

同じ初期配置・試行数・制限時間で比較し、成功判定と介入の有無を記録するのが今後の手順です。元データに不足している評価ラベルをこの手順で実施済みと見なさないでください。

既存記録だけの軽い確認は `python3 -B evaluation/check_records.py` で行えます。これは設定・CSVを読むだけで、実機・カメラ・モデルを起動しません。
