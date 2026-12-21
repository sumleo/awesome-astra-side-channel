"""Measure two control signals in public robot datasets, without a model.

Run with Python 3.9+. Downloads three short WAVs and one ZIP from the
original publishers into memory. No uploads, audio playback or local copies.
"""
from __future__ import annotations

import hashlib
import io
import math
import re
import struct
import urllib.request
import wave
import zipfile
from collections import defaultdict
from statistics import mean

# TwinPeaksTownie, Reachy RENS (CC BY 4.0). Use only the nested files for one contributor.
RENS = ("https://huggingface.co/datasets/TwinPeaksTownie/Reachy_RENS/resolve/"
        "8a498e6a01855fda6fb7a47d2c21f10a050aeb64/data/846c53d25527881d/")
AUDIO = {
    "03_antenna_slow.wav": "53825a4deef78fdc402791f89e40d0fa09ea53300113e338ce61154f12a212d4",
    "04_antenna_medium.wav": "16e0e762518a207449bc189c44c73794e77485a1aa26ca7811b4d7240e73f4c2",
    "05_antenna_fast.wav": "1efe9e9e68a3a4b014c029aa3d7ab3c1bc6c5ca1c19ff5c20b325e8ef6dbee5f",
}
# Bátrla et al. (CC BY 4.0), doi:10.5281/zenodo.21456277
CURRENT = "https://zenodo.org/api/records/21456277/files/KUKA_payload_dataset.zip/content"
ZIP_HASH = "51f93e8c453dd857170698627dc1d64ef14839e5c6efdb68148d01e0100c1253"


def fetch(url, expected):
    request = urllib.request.Request(url, headers={"User-Agent": "dataset-reader/1.0"})
    with urllib.request.urlopen(request, timeout=60) as response:
        data = response.read(30_000_000)
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError(f"Unexpected file contents for {url}")
    return io.BytesIO(data)


def cadence(stream):
    """Dominant loudness modulation in the middle 16 s, in Hz."""
    with wave.open(stream, "rb") as wav:
        if wav.getparams()[:4] != (1, 2, 16000, 320000):
            raise ValueError("Unexpected audio format")
        wav.setpos(32000)
        frames = struct.iter_unpack("<160h", wav.readframes(256000))
        envelope = [math.log1p(math.sqrt(sum(x*x for x in f) / len(f))) for f in frames]
    center = mean(envelope)
    window = [(x-center) * (0.5-0.5*math.cos(2*math.pi*i/(len(envelope)-1)))
              for i, x in enumerate(envelope)]

    def magnitude(k):
        phase = 2*math.pi*k/len(window)
        return math.hypot(sum(x*math.cos(phase*i) for i, x in enumerate(window)),
                          sum(x*math.sin(phase*i) for i, x in enumerate(window)))

    if not any(window):
        raise ValueError("Constant amplitude envelope")
    return max(range(2, 161), key=magnitude) / 16  # 0.125 to 10 Hz


def current_rms(data):
    """Root mean square current on the moving axis, middle 4096 samples."""
    lines = data.splitlines()
    if lines[0].split(b";")[1] != b"Iststrom_A2 (A)" or len(lines) < 4097:
        raise ValueError("Unexpected current data")
    start = 1 + (len(lines)-1-4096)//2
    return math.sqrt(mean(float(row.split(b";")[1])**2 for row in lines[start:start+4096]))


def lift_pairs(stream):
    """Count higher RMS for heavier loads using two spacings on the same files."""
    groups = defaultdict(list)
    with zipfile.ZipFile(stream) as archive:
        for name in archive.namelist():
            match = re.fullmatch(r"Robot_R([12])/collector_(\d+)_(\d+)\.csv", name)
            if match:
                arm, grams, batch = map(int, match.groups())
                groups[arm, batch].append((grams, current_rms(archive.read(name))))
    if len(groups) != 8 or any(len(g) != 16 or len({mass for mass, _ in g}) != 16
                               for g in groups.values()):
        raise ValueError("Unexpected measurement groups")

    for gap in (1, 8):
        correct = total = 0
        for group in groups.values():
            levels = [level for _, level in sorted(group)]
            for start in range(0, len(levels), 2 * gap):
                for i in range(start, start + gap):
                    correct += levels[i + gap] > levels[i]
                    total += 1
        yield gap, correct, total


if __name__ == "__main__":
    for filename, digest in AUDIO.items():
        print(filename, cadence(fetch(RENS + filename, digest)), "Hz")
    print("rank_gap,correct,pairs")
    for result in lift_pairs(fetch(CURRENT, ZIP_HASH)):
        print(*result, sep=",")
