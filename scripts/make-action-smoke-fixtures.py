"""Write a small, synthetic Inspect evaluation and its independent case plan."""

import json
import sys
from pathlib import Path


def main(destination: Path) -> None:
    planned = [{"id": "case-a", "epoch": 1}, {"id": "case-b", "epoch": 1}]
    samples = [
        {**case, "scores": {"grade": {"value": result}}}
        for case, result in zip(planned, ("C", "I"), strict=True)
    ]
    run = {
        "version": 2,
        "status": "success",
        "eval": {
            "run_id": "synthetic-run",
            "eval_id": "synthetic-evaluation",
            "packages": {"inspect_ai": "0.3.297"},
            "scorers": [{"name": "grade", "score_name": "grade"}],
        },
    }
    (destination / "planned cases.json").write_text(json.dumps(planned))
    for name, observed in (("complete", samples), ("incomplete", samples[:1])):
        report = {
            **run,
            "samples": observed,
            "results": {"total_samples": len(planned), "completed_samples": len(observed)},
        }
        (destination / f"{name} run.json").write_text(json.dumps(report))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
