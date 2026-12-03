"""Portfolio preparation utility: validate metadata without running a robot."""
import csv
import json
from pathlib import Path


def main():
    root = Path(__file__).resolve().parents[1]
    rows = []
    for step in (20000, 40000, 60000, 80000, 100000):
        cfg = json.loads((root / f"configs/step-{step}.recorded.json").read_text())
        state = json.loads((root / f"evidence/step-{step}.json").read_text())
        assert state["step"] == step
        assert cfg["policy"]["type"] == "act"
        rows.append(dict(checkpoint_step=step, configured_total_steps=cfg["steps"],
                         batch_size=cfg["batch_size"], seed=cfg["seed"],
                         model_file_seen_during_audit=True,
                         model_included=False, success_rate="unknown"))
    with (root / "evidence/episodes.csv").open() as f:
        episodes = list(csv.DictReader(f))
    inventory = json.loads((root / "evidence/dataset_inventory.json").read_text())
    for dataset in ("dart-eraser-placement", "eval_act_dart-eraser-placement"):
        selected = [e for e in episodes if e["dataset"] == dataset]
        info = next(d for d in inventory if d["dataset"] == dataset)
        assert len(selected) == info["total_episodes"]
        assert sum(int(e["length_frames"]) for e in selected) == info["total_frames"]
        assert len({e["episode_index"] for e in selected}) == len(selected)
    out = root / "results"
    out.mkdir(exist_ok=True)
    with (out / "checkpoints.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=rows[0])
        w.writeheader()
        w.writerows(rows)
    print("Validated 5 checkpoint states and 49 episode metadata rows; no success rates inferred")


if __name__ == "__main__":
    main()
