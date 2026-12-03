# SO101 — ACT

SO101とLeRobotを使った模倣学習の記録。白い消しゴムをつかみ、ダーツボードの中央に置くタスクで、デモ収集・ACTの学習・実機での動作確認を行った。

[![SO101の実機動作](media/so101-demo.jpg)](media/so101-demo.mp4)

[実機動画](media/so101-demo.mp4)（約38秒）

## 設定

| 項目 | 設定 |
|---|---|
| ロボット | SO101 leader / follower |
| カメラ | front / wrist、640×480、30fps |
| 学習データ | 35エピソード、14,636フレーム |
| モデル | LeRobot ACT、ResNet18、state/action各6次元 |
| 学習 | 100,000 steps、batch=8、lr=1e-5、seed=1000 |
| Action chunk | chunk_size=100、n_action_steps=100 |
| 保存点 | 20k / 40k / 60k / 80k / 100k |

## 実機で試したこと

学習ステップ数の異なるモデルを比較した。長く学習したモデルが必ずしもよい動きを示さず、デモ動作の一貫性や物体配置を見直した。実機評価データは14エピソード、11,426フレームを保存した。

[比較メモ](docs/comparison.md) · [学習・収集記録](docs/evidence.md)

## 使い方

[収集・学習・実機評価の手順](docs/reproduction.md)にコマンドをまとめた。学習設定は [configs/](configs/)、保存点とエピソードの一覧は [results/](results/) と [evidence/](evidence/) にある。

記録の整合性を確認：

```bash
python3 -B evaluation/check_records.py
```

[使用ライブラリ](THIRD_PARTY.md) · [今後やりたいこと](docs/next_steps.md)
