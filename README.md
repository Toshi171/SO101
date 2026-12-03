# SO101：ACTによる実機模倣学習

SO101で操作デモを収集し、LeRobotのACTを学習して実機で動作を確認しました。タスクは、**白い消しゴムをつかみ、ダーツボードの中央に置くこと**です。

取り組んだのは、デモ収集、学習設定・実行、学習ステップ数が異なるモデルの実機比較、データ品質の見直しです。テレオペレーション・ACT学習・実機推論にはLeRobotの既存機能を利用しています。

## 実機動作

[![SO101の実機動作](media/so101-demo.jpg)](media/so101-demo.mp4)

[動画を再生・ダウンロード](media/so101-demo.mp4)（約38秒・音声なし）。消しゴム配置タスクでの実機動作を収録しています。チェックポイント別の定量評価とは区別しています。

## 取り組みから得た知見

学習を長く続けたモデルが必ずしも望ましい動きを示さない経験があり、デモ動作の一貫性や物体配置など、学習データの品質を見直しました。学習ステップ数だけでなく、収集したデモと実行時の条件を確かめる必要性を学びました。

これは実機を試した際の定性的な観察です。残る評価記録では各エピソードとモデルの対応・成功判定が不足しているため、ステップ数別の成功率や、見直しによる改善率は報告していません。[比較記録と限界](docs/comparison.md)に根拠を整理しています。

## 実施内容と保存記録

| 項目 | 内容 | 根拠 |
|---|---|---|
| データ収集 | SO101リーダーによるテレオペレーション。front / wristの2視点 | [収集・実行手順](docs/reproduction.md) |
| 学習データ | 35エピソード、14,636フレーム、30fps | [データ目録](evidence/dataset_inventory.json)、[episode一覧](evidence/episodes.csv) |
| 使用モデル | ACT、ResNet18、state/action各6次元、画像各640×480 | [保存学習設定](configs/step-100000.recorded.json) |
| 学習条件 | batch=8、lr=1e-5、seed=1000、100,000 steps | 同設定と各保存点のtraining state |
| Action chunk | chunk_size=100、n_action_steps=100、temporal ensembleなし | 同設定 |
| 保存点 | 20k / 40k / 60k / 80k / 100kの重み・設定・training stateを確認 | [保存点一覧](results/checkpoints.csv) |
| 実機評価記録 | 14エピソード、11,426フレームのデータ・動画を保存 | [episode一覧](evidence/episodes.csv) |

実機評価コマンドの履歴には20k・40kの保存点指定が残っています。保存点の存在と、そのモデルでの実機評価結果は区別しています。

```mermaid
flowchart LR
  A[操作デモの収集] --> B[画像・状態・行動データ]
  B --> C[LeRobot ACT学習]
  C --> D[実機で動作確認]
  D --> E[デモの一貫性・物体配置の見直し]
```

## 設定・手順を見る

- [収集・学習・実機評価の手順](docs/reproduction.md)
- [確認した資料と実施範囲](docs/evidence.md)
- [比較結果の状態](docs/comparison.md)
- [LeRobot等の出典と担当の区別](THIRD_PARTY.md)

`configs/step-*.recorded.json` は過去の保存設定です。履歴として `push_to_hub=true` を含むため、そのまま実行せず、[ローカル再現用設定](configs/train.local.json)を参照してください。後者はアップロードとW&Bを無効化した整理版です。モデル重み・データ本体・キャリブレーションは同梱していません。

設定とepisode集計の整合性は、[記録確認コード](evaluation/check_records.py)で検査できます。このコードは今回の整理時に追加したもので、実機やモデルを起動しません。
