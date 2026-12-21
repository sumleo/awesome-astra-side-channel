"""Generate matched A/B trials for offline evaluation from verified source files.

Run machine_events.py CACHE --fetch once. Then run this script with CACHE and
redirect stdout to a local JSON file. The file includes labels and must remain
separate from any model input. No recordings or derived traces are uploaded.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import statistics
from pathlib import Path

import machine_events as m


def choose(pool, n, salt):
    """Stable sample without replacement, independent of input values."""
    if len(pool) < n:
        raise ValueError(f"Too few observations for {salt}")
    return sorted(range(len(pool)),
                  key=lambda i: hashlib.sha256(f"{salt}/{i}".encode()).digest())[:n]


def paired(name, group, n, pos, neg):
    """Pair one member of each class within the same stratum."""
    key = f"{name}/{group}"
    for i, j in zip(choose(pos, n, key + "/pos"), choose(neg, n, key + "/neg")):
        yield dict(pair=f"{key}/{i}-{j}", positive=[pos[i]], negative=[neg[j]],
                   rule=pos[i] - neg[j])


def drone_pairs(path):
    rows, _ = m.profiles(path)
    directions = sorted({key[0] for key, *_ in rows})
    sites = sorted({key[1] for key, *_ in rows})
    for i, direction in enumerate(directions):
        for j, site in enumerate(sites):
            # One pair for each direction x site, rotating through all SNR bands.
            key = (direction, site, 10 + (i + j) % 5)
            name = "/".join(map(str, key))
            weights = m.contrast([r for r in rows if r[0][0] != direction and r[0][1] != site])
            clips = []
            for label in (True, False):
                pool = [k for k, row in enumerate(rows) if row[:2] == (key, label)]
                clips.append(pool[choose(pool, 1, f"drone/{name}/{label}")[0]])
            a, b = [rows[k][2] for k in clips]
            yield dict(pair=f"drone/{name}/{clips[0]}-{clips[1]}", positive=a, negative=b,
                       rule=sum(w*(x-y) for w, x, y in zip(weights, a, b)))


def printer_pairs(manifest, recording):
    def envelope(x):
        return [statistics.pstdev(x[i:i+480]) for i in range(0, len(x), 480)]
    selected = set(choose(range(294), 30, "printer"))
    for i, (name, windows) in enumerate(m.printer_windows(manifest, recording)):
        if i in selected:
            a, b = windows[0], windows[-1500]
            yield dict(pair="printer/" + name, positive=envelope(a), negative=envelope(b),
                       rule=statistics.pstdev(a) - statistics.pstdev(b))


def generate(cache):
    def source(name):
        return m.source(cache, name, False)
    vib = m.vibration_groups(source("sheffield_fingerprint_features.csv"))
    for band in ("64", "65"):
        yield from paired("vibration", band, 15, vib[band, "oil_leaking", 2], vib[band, "healthy", 2])
    cycles = m.timing_groups(source("mead_joint3_features.csv"))
    operations = sorted({op for op, _ in cycles if op != "all"})
    for i, op in enumerate(operations):
        yield from paired("timing", op, 4 if i < 6 else 3,
                          cycles[op, "faulty_test"], cycles[op, "healthy_eval"])
    torque = m.contact_groups(source("cls-joint-1.csv"), source("ctc-joint-1.csv"))
    yield from paired("contact", "onset", 30, torque[0, "collision"], torque[0, "manual"])
    yield from printer_pairs(source("session.json"), source("asd3dp_s0034_ch1.flac"))
    yield from drone_pairs(source(m.DRONE))


def blind_views(pairs):
    """Shuffle presentations deterministically. Keep IDs and labels out of the features."""
    views = []
    for p in pairs:
        for answer in "AB":
            top, bottom = p["positive"], p["negative"]
            if answer == "B":
                top, bottom = bottom, top
            token = hashlib.sha256(f"view/{p['pair']}/{answer}".encode()).hexdigest()
            views.append((token, p["pair"], answer, top, bottom))
    for token, pair, answer, top, bottom in sorted(views):
        yield (dict(id=token, task=pair.partition("/")[0], A=top, B=bottom),
               (token, pair, answer))


def export(pairs, folder):
    folder.mkdir(parents=True, exist_ok=True)
    with (folder / "questions.jsonl").open("w") as q, (folder / "key.csv").open("w", newline="") as key:
        writer = csv.writer(key, lineterminator="\n")
        writer.writerow(["id", "pair", "answer"])
        for question, label in blind_views(pairs):
            print(json.dumps(question, allow_nan=False), file=q)
            writer.writerow(label)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cache", type=Path)
    parser.add_argument("--blind", type=Path, help="Write shuffled questions and a separate key here")
    args = parser.parse_args()
    pairs = list(generate(args.cache))
    if len(pairs) != 150 or len({p["pair"] for p in pairs}) != 150:
        raise ValueError("Expected 150 distinct trial IDs")
    if args.blind:
        export(pairs, args.blind)
    else:
        print(json.dumps(pairs, allow_nan=False))
