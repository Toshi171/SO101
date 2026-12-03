# 学習・収集記録

整理日：2026-12-02。確認したローカルLeRobotの版は `f25ac02e`（0.4.0更新コミット）です。

## 学習

`outputs/train/act_dart-eraser-placement/checkpoints/` に、20k / 40k / 60k / 80k / 100kのモデル重み・設定・training stateが残っています。[設定](../configs/step-100000.recorded.json)と[保存点一覧](../results/checkpoints.csv)を掲載しています。

## データ収集と評価

データセットの `meta/info.json` とepisode parquetを照合しました。

| 用途 | エピソード数 | フレーム数 |
|---|---:|---:|
| 学習 | 35 | 14,636 |
| 実機評価 | 14 | 11,426 |

タスクの指示は「Pick up the white eraser and place it on the center of the dartboard」です。front / wristの2視点、30fpsで収集しました。エピソードごとのフレーム数は[一覧](../evidence/episodes.csv)に残しています。

収集メモとコマンド履歴から、リーダー／フォロワーの構成、カメラ設定、学習と実機推論のコマンドを整理しました。

## 実機動画

消しゴム配置タスクの約38秒の[動作動画](../media/so101-demo.mp4)を掲載しています。
