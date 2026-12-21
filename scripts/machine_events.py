"""Reproduce the hardware comparisons. Python 3.9+, FFmpeg for audio only.

    python3 scripts/machine_events.py /path/to/cache --fetch
    python3 scripts/machine_events.py /path/to/cache --only drone --listen

Downloads are opt-in. The cache holds the unmodified public inputs. For drone A
only the contiguous test/mic1 part of the uncompressed archive is needed.
"""
from __future__ import annotations

import argparse
import array
import bisect
import cmath
import csv
import hashlib
import json
import math
import random
import statistics
import subprocess
import sys
import tarfile
import tempfile
import urllib.request
from collections import defaultdict
from pathlib import Path

FEATURES = ("https://huggingface.co/datasets/forgottenl5/robot-joint-early-warning/"
            "resolve/41cd30c501c5d4db24f838ed8689f78c5872f33e/data/")
CONTACT = "https://zenodo.org/records/6461868/files/"
PRINTER = "https://asd3dp.ludo-demo.com/"
DRONE = "drone_A_test_mic1.tar"
START, STOP = 2073308672, 2313998336  # end exclusive
FILES = {
    DRONE: ("https://zenodo.org/records/7779574/files/drone_A.tar",
            "6d326f55ae889b3d76dcffac201cf0dcea6f32b5f0970eeaf668376972344774"),
    "mead_joint3_features.csv": (FEATURES + "mead_joint3_features.csv",
        "747e0548edb1691198dc50f4d507a206137ccd71dba51370152151890c481212"),
    "sheffield_fingerprint_features.csv": (FEATURES + "sheffield_fingerprint_features.csv",
        "7638a796ff48fd845db6798a5c324422af15f294fc086d0ddd87cc9a84216083"),
    "session.json": (PRINTER + "data/asd3dp_s0034/session.json",
        "0abb21b28742836959a043334da2ea7238cca97fa3bd092c3954040db3872a51"),
    "asd3dp_s0034_ch1.flac": (PRINTER + "media/asd3dp_s0034_ch1.flac",
        "59d47298333db4670eb2fc43e535311cdfca01259212a4448a5749fa189d1707"),
    "cls-joint-1.csv": (CONTACT + "cls-joint-1.csv",
        "67138349e724de6b45129e7bc1ac631339d5b792ec666e085d8060b8936bf6fd"),
    "ctc-joint-1.csv": (CONTACT + "ctc-joint-1.csv",
        "ac3de502877c6c35ae833f817350e3cc5ec6c7bc4ca8302addf621ed7b82ccfd"),
}


def digest(stream):
    h = hashlib.sha256()
    for chunk in iter(lambda: stream.read(1024 * 1024), b""):
        h.update(chunk)
    return h.hexdigest()


def source(folder, name, fetch):
    path = folder / name
    url, expected = FILES[name]
    if not path.exists() and fetch:
        folder.mkdir(parents=True, exist_ok=True)
        headers = {"User-Agent": "dataset-reader/1.0"}
        if name == DRONE:
            headers["Range"] = f"bytes={START}-{STOP - 1}"
        print(f"Downloading {name}", file=sys.stderr)
        with tempfile.TemporaryDirectory(dir=folder) as tmp:
            target = Path(tmp) / name
            request = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(request, timeout=180) as response, target.open("wb") as out:
                if name == DRONE and response.status != 206:
                    raise ValueError("Expected HTTP range support for the drone archive")
                for chunk in iter(lambda: response.read(1024 * 1024), b""):
                    out.write(chunk)
            with target.open("rb") as stream:
                if digest(stream) != expected:
                    raise ValueError(f"Unexpected download for {name}")
            target.rename(path)
    if not path.exists():
        raise FileNotFoundError(f"{path} missing. Pass --fetch to retrieve it.")
    with path.open("rb") as stream:
        if digest(stream) != expected:
            raise ValueError(f"Input differs from the checked release: {path}")
    return path


def rate(positive, negative):
    """Fraction of all cross-class pairs ranked correctly, with half credit for ties."""
    ordered = sorted(negative)
    count = sum(bisect.bisect_left(ordered, x) + bisect.bisect_right(ordered, x)
                for x in positive)
    return count / (2 * len(positive) * len(ordered))


def vibration_groups(path):
    groups = defaultdict(list)
    with path.open() as stream:
        for row in csv.DictReader(stream):
            phase = row["readme_label"]
            day = row["timestamp"][:10]
            temp = float(row["temp_joint3_C"])
            if (phase not in ("healthy", "oil_leaking") or row["running_test"] != "True"
                    or int(row["accel_sample_rate_Hz"]) != 25600 or not 64 <= temp < 66
                    or "2023-01-09" <= day <= "2023-01-19" or day == "2023-02-03"):
                continue
            for joint in (2, 3):
                rms = float(row[f"acc{joint}rms_3_100"])
                for band in ("all", str(int(temp))):
                    groups[band, phase, joint].append(rms)
    return groups


def vibration(path):
    groups = vibration_groups(path)
    return {band: {phase: dict(n=len(groups[band, phase, 2]),
                               joint2=statistics.median(groups[band, phase, 2]),
                               joint3=statistics.median(groups[band, phase, 3]))
                   for phase in ("healthy", "oil_leaking")} for band in ("all", "64", "65")}


def timing_groups(path):
    groups = defaultdict(list)
    splits = ("healthy_eval", "late", "faulty_test")
    with path.open() as stream:
        for row in csv.DictReader(stream):
            if row["split"] in splits:
                for op in ("all", row["operation"]):
                    groups[op, row["split"]].append(int(row["cycle_extra_samples"]))

    return groups


def timing(path):
    groups = timing_groups(path)
    splits = ("healthy_eval", "late", "faulty_test")

    def counts(values):
        return dict(n=len(values), one=sum(x >= 1 for x in values), two=sum(x >= 2 for x in values))
    return {op: {key: counts(groups[op, key]) for key in splits}
            for op in sorted({op for op, _ in groups})}


def contact_groups(collision, guided):
    # External torque at joint 1, 1 kHz. Differences stay inside each 100 ms window.
    rows = defaultdict(list)
    offsets = (-200, -100, 0, 100, 200)
    for label, path in (("collision", collision), ("manual", guided)):
        with path.open() as stream:
            for row in csv.reader(stream):
                if len(row) != 1024:
                    raise ValueError("Expected 1024 samples per contact trace")
                for offset in offsets:
                    start = 256 + offset
                    values = list(map(float, row[start:start + 100]))
                    rows[offset, label].append(max(abs(b - a) for a, b in zip(values, values[1:])))
    return rows


def contact(collision, guided):
    rows = contact_groups(collision, guided)
    offsets = sorted({t for t, _ in rows})
    return {str(t): dict(collision_n=len(rows[t, "collision"]), manual_n=len(rows[t, "manual"]),
                         collision_median=statistics.median(rows[t, "collision"]),
                         manual_median=statistics.median(rows[t, "manual"]),
                         rank=rate(rows[t, "collision"], rows[t, "manual"])) for t in offsets}


def samples(raw, code):
    result = array.array(code, raw)
    if sys.byteorder != "little":
        result.byteswap()
    return result


def printer_windows(manifest, recording):
    info = json.loads(manifest.read_text())
    audio = info["session_audio"][0]
    phase = next(p for p in info["phases"] if p["name"] == "printing_motion")
    with tempfile.TemporaryFile() as raw:
        subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-i", str(recording),
                        "-f", "s16le", "-"], stdout=raw, check=True)
        raw.seek(0)
        if digest(raw) != audio["pcm_validation"]["published_decoded_pcm_sha256"]:
            raise ValueError("Decoded samples differ from published PCM")

        def window(t):
            hz = audio["sample_rate_hz"]
            raw.seek(2 * round(t * hz))
            x = samples(raw.read(2 * (hz // 5)), "h")
            return x

        last_end = 0
        for e in info["fault_intervals"]:
            t = e["start_seconds"]
            gap = t - last_end
            last_end = e["end_seconds"]
            if gap < 2 or e["duration_seconds"] < .2 or not phase["start"] <= t < phase["end"]:
                continue
            yield e["interval_id"], {ms: window(t + ms / 1000)
                                     for ms in (-1500, -1000, -800, -600, -400, -200, 0)}


def printer(manifest, recording):
    counts = defaultdict(list)
    for _, windows in printer_windows(manifest, recording):
        reference = 20 * math.log10(statistics.pstdev(windows[-1500]))
        for ms, x in windows.items():
            if ms != -1500:
                counts[ms].append(20 * math.log10(statistics.pstdev(x)) - reference)
    return {str(ms): dict(n=len(d), louder=sum(x > 0 for x in d),
                          median_db=round(statistics.median(d), 4)) for ms, d in counts.items()}


# Fixed 256-point FFT. Only the non-DC positive frequencies enter the template.
N = 256
HANN = [.5 - .5 * math.cos(2 * math.pi * i / (N - 1)) for i in range(N)]
REVERSED = [int(f"{i:08b}"[::-1], 2) for i in range(N)]
ROOTS = [[cmath.exp(-1j * math.pi * k / size) for k in range(size)]
         for size in (1, 2, 4, 8, 16, 32, 64, 128)]


def spectrum(x):
    power = [0.] * (N // 2)
    for start in range(32, len(x) - N + 1, N):  # 31 central, non-overlapping frames
        frame = x[start:start + N]
        dc = sum(frame) / N
        a = [(frame[i] - dc) * HANN[i] for i in REVERSED]
        for roots in ROOTS:
            half = len(roots)
            for base in range(0, N, 2 * half):
                for i, root in enumerate(roots, base):
                    v = root * a[i + half]
                    a[i + half] = a[i] - v
                    a[i] += v
        for i in range(N // 2):
            power[i] += abs(a[i + 1]) ** 2
    logs = list(map(math.log, power))
    center = sum(logs) / len(logs)
    return [v - center for v in logs]


def decode(batch, tmp):
    # Archive members have .wav names but the test split contains FLAC streams.
    # Give FFmpeg only generated basenames, never archive-controlled paths.
    names = []
    for i, blob in enumerate(batch):
        name = f"clip{i}.flac"
        (tmp / name).write_bytes(blob)
        names.append(f"file {name}\n")
    (tmp / "clips.txt").write_text("".join(names))
    pcm = subprocess.check_output(["ffmpeg", "-v", "error", "-nostdin", "-f", "concat",
                                   "-safe", "1", "-i", "clips.txt", "-f", "s32le", "-"], cwd=tmp)
    if len(pcm) != 32000 * len(batch):
        raise ValueError("Unexpected drone sample count")
    for start in range(0, len(pcm), 32000):
        yield samples(pcm[start:start + 32000], "i")


def clips(path):
    with tarfile.open(path, "r:") as archive, tempfile.TemporaryDirectory() as tmp:
        batch, keys = [], []
        for m in archive:
            if not m.isfile():
                continue
            _, direction, fault, index, site, _, snr = Path(m.name).stem.split("_")
            if fault != "N" and not fault.startswith("PC"):
                continue
            keys.append((direction, site, int(float(snr[4:])), fault, index))
            batch.append(archive.extractfile(m).read())
            if len(batch) == 100:
                yield from zip(keys, decode(batch, Path(tmp)))
                keys.clear()
                batch.clear()
        if batch:
            yield from zip(keys, decode(batch, Path(tmp)))


def contrast(rows):
    # Distance to two class means gives the same ordering as this dot product.
    means = []
    for damaged in (True, False):
        group = [features for _, label, features, _ in rows if label == damaged]
        means.append([sum(values) / len(group) for values in zip(*group)])
    return [x - y for x, y in zip(*means)]


def profiles(path, listen=False):
    rows, seen, demo = [], set(), {}
    for (direction, site, snr, fault, index), x in clips(path):
        seen.add((direction, fault, index))
        key = direction, site, snr
        damaged = fault != "N"
        rows.append((key, damaged, spectrum(x), statistics.pstdev(x)))
        if listen and key == ("F", "DuckPond", 12) and fault in ("N", "PC1"):
            demo.setdefault(damaged, (x, rows[-1][2]))
    if len(rows) != 6000 or len(seen) != len(rows):
        raise ValueError("Unexpected drone split or repeated clip ID")
    return rows, demo


def drone(path, listen=False):
    rows, demo = profiles(path, listen)
    directions = sorted({key[0] for key, *_ in rows})
    groups = sorted({key for key, *_ in rows})
    out = {}
    for direction in directions:
        results = []
        for site in sorted({key[1] for key in groups}):
            # Both the tested direction and the test noise site must be absent.
            w = contrast([r for r in rows if r[0][0] != direction and r[0][1] != site])

            def score(v):
                return sum(a * b for a, b in zip(w, v))

            for key in groups:
                if key[:2] != (direction, site):
                    continue
                pos, neg = [[(score(v), rms) for k, label, v, rms in rows
                             if k == key and label == kind] for kind in (True, False)]
                if not pos or not neg:
                    raise ValueError("Unpaired matching stratum")
                cut_score, cut_rms = zip(*pos)
                intact_score, intact_rms = zip(*neg)
                results.append([rate(cut_score, intact_score), rate(cut_rms, intact_rms)])
                if listen and key == ("F", "DuckPond", 12):
                    playback(demo, score)
        out[direction] = dict(strata=len(results), spectral=statistics.mean(r[0] for r in results),
                              louder=statistics.mean(r[1] for r in results))
    if len(groups) != 150 or len(directions) != 6:
        raise ValueError("Expected six maneuvers, five noise sites and five SNR bands")
    out["mean"] = {k: statistics.mean(r[k] for r in out.values()) for k in ("spectral", "louder")}
    return out


def playback(demo, score):
    order = [True, False]
    random.SystemRandom().shuffle(order)
    for letter, label in zip("AB", order):
        print(f"Playing {letter}", file=sys.stderr, flush=True)
        x = demo[label][0]
        gain = 16000 / max(map(abs, x))
        pcm = array.array("h", (round(v * gain) for v in x))
        if sys.byteorder != "little":
            pcm.byteswap()
        subprocess.run(["ffplay", "-v", "error", "-nodisp", "-autoexit", "-f", "s16le",
                        "-ar", "16000", "-i", "-"], input=pcm.tobytes(), stdout=subprocess.DEVNULL, check=True)
    print("Which propeller was cut? Press Enter to reveal.", file=sys.stderr)
    input()
    winner = max(range(2), key=lambda i: score(demo[order[i]][1]))
    print(f"Label: {'AB'[order.index(True)]}. Spectral rule: {'AB'[winner]}.", file=sys.stderr)


def compare(actual, expected, key="results"):
    """Fail on changed group membership or results beyond floating-point noise."""
    if isinstance(expected, dict):
        if not isinstance(actual, dict) or actual.keys() != expected.keys():
            raise ValueError(f"{key}: different keys")
        for field in expected:
            compare(actual[field], expected[field], f"{key}/{field}")
    elif isinstance(expected, float) and isinstance(actual, (float, int)):
        if not math.isclose(actual, expected, rel_tol=1e-9, abs_tol=1e-12):
            raise ValueError(f"{key}: {actual} differs from {expected}")
    elif actual != expected:
        raise ValueError(f"{key}: {actual} differs from {expected}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cache", type=Path)
    parser.add_argument("--fetch", action="store_true")
    parser.add_argument("--listen", action="store_true", help="Play an anonymous drone pair via ffplay")
    tasks = {"drone": (drone, [DRONE]), "vibration": (vibration, ["sheffield_fingerprint_features.csv"]),
             "timing": (timing, ["mead_joint3_features.csv"]),
             "printer": (printer, ["session.json", "asd3dp_s0034_ch1.flac"]),
             "contact": (contact, ["cls-joint-1.csv", "ctc-joint-1.csv"])}
    parser.add_argument("--only", choices=tasks)
    parser.add_argument("--check", type=Path, help="Compare calculated values to an aggregate JSON file")
    args = parser.parse_args()
    if args.listen and args.only not in (None, "drone"):
        parser.error("--listen requires the drone comparison")
    out = {}
    for name, (task, files) in tasks.items():
        if not args.only or name == args.only:
            inputs = [source(args.cache, f, args.fetch) for f in files]
            options = {"listen": args.listen} if name == "drone" else {}
            out[name] = task(*inputs, **options)
    if args.check:
        expected = json.loads(args.check.read_text())
        compare(out, {args.only: expected[args.only]} if args.only else expected)
        print(f"Verified {len(out)} comparisons", file=sys.stderr)
    print(json.dumps(out, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
