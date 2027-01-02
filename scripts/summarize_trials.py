"""Score paired choices in both row orders. Python 3.9+, no model required."""
from __future__ import annotations

import argparse
from collections import defaultdict
import csv
import json
from pathlib import Path

TASKS = ("drone", "vibration", "timing", "printer", "contact")


def read_trials(path):
    trials = {}
    with path.open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            model, pair, answer, choice = (row[k] for k in ("model", "pair", "answer", "choice"))
            key = model, pair, answer
            if (not model or pair.partition("/")[0] not in TASKS or key in trials
                    or answer not in ("A", "B") or choice not in ("A", "B")):
                raise ValueError(f"Invalid or duplicate trial: {key}")
            trials[key] = row
    if not trials:
        raise ValueError("No trials")
    return trials


def summarize(trials):
    """The swap succeeds if both answers select the same physical item."""
    groups = defaultdict(dict)
    for (model, pair, answer), row in trials.items():
        groups[model, pair.partition("/")[0]][pair, answer] = row["choice"]
    result = {}
    for model in sorted({key[0] for key in trials}):
        result[model] = {}
        for task in TASKS:
            views = groups[model, task]
            pairs = {p for p, _ in views}
            if len(pairs) != 30 or len(views) != 60:
                raise ValueError(f"{model}/{task}: expected 30 pairs in both orders")
            if views.keys() != groups[min(result), task].keys():
                raise ValueError(f"{model}/{task}: different pair IDs")
            result[model][task] = dict(
                correct=sum(ans == choice for (_, ans), choice in views.items()),
                top=sum(choice == "A" for choice in views.values()),
                consistent=sum(views[p, "A"] != views[p, "B"] for p in pairs),
                both_correct=sum(views[p, "A"] == "A" and views[p, "B"] == "B" for p in pairs))
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("predictions", type=Path)
    parser.add_argument("--repeat", type=Path, help="Second run on exactly the same items")
    args = parser.parse_args()
    trials = read_trials(args.predictions)
    output = summarize(trials)
    if args.repeat:
        repeat = read_trials(args.repeat)
        if trials.keys() != repeat.keys():
            parser.error("The runs use different trial IDs")
        for model, tasks in output.items():
            for task, stats in tasks.items():
                stats["repeat_agreement"] = sum(row["choice"] == repeat[key]["choice"]
                    for key, row in trials.items() if key[0] == model and key[1].startswith(task + "/"))
    print(json.dumps(output, indent=2))
