"""Measure what MP3 duration alone reveals in the public 3D printer dataset.

Pass the twelve original numbered ZIPs from doi:10.5281/zenodo.13329934
(Madamopoulos and Tsoutsos, CC BY 4.0). No extraction or network access.
"""
from __future__ import annotations

import argparse
import hashlib
import re
import zipfile
from collections import Counter
from pathlib import Path


def frame_count(header: bytes) -> int:
    """The release uses MPEG-1 Layer III at 44.1 kHz, 1152 samples per frame."""
    start = 0
    if header.startswith(b"ID3"):
        start = 10 + sum(n << (7 * (3 - i)) for i, n in enumerate(header[6:10]))
    frame = header[start:]
    if len(frame) < 4 or frame[:2] != b"\xff\xfb" or frame[2] & 0x0C:
        raise ValueError("Expected 44.1 kHz MPEG-1 Layer III without CRC")
    offset = 21 if frame[3] >> 6 == 3 else 36
    info = frame[offset:offset + 12]
    if len(info) != 12 or info[:4] not in (b"Info", b"Xing") or not info[7] & 1:
        raise ValueError("Missing MP3 frame count")
    count = int.from_bytes(info[8:], "big")
    if not count:
        raise ValueError("Empty recording")
    return count


def recordings(paths: list[Path]):
    """Object labels come from the numbered archive names, never the prediction."""
    for path in paths:
        match = re.match(r"^(\d\d)_", path.name)
        if not match:
            raise ValueError(f"Expected a numbered object archive: {path.name}")
        with zipfile.ZipFile(path) as archive:
            for info in archive.infolist():
                name = info.filename.lower()
                if not name.endswith(".mp3") or "__macosx/" in name:
                    continue
                printers = [p for p in ("A1mini", "P1P") if p.lower() in name]
                if len(printers) != 1:
                    raise ValueError(f"Unknown printer: {info.filename}")
                with archive.open(info) as audio:
                    header = audio.read(16384)
                    frames = frame_count(header)
                    digest = hashlib.sha256(header)
                    for chunk in iter(lambda: audio.read(1024 * 1024), b""):
                        digest.update(chunk)
                yield printers[0], int(match[1]), frames, digest.digest()


def score(rows: list[tuple[int, int]]) -> tuple[int, int]:
    """Leave out one file. Equally near matches with different labels are misses."""
    hits = ties = 0
    for i, (label, length) in enumerate(rows):
        others = [(abs(n - length), obj) for j, (obj, n) in enumerate(rows) if j != i]
        nearest = min(others)[0]
        labels = {obj for gap, obj in others if gap == nearest}
        hits += labels == {label}
        ties += len(labels) > 1
    return hits, ties


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archives", type=Path, nargs=12)
    args = parser.parse_args()
    files = list(recordings(args.archives))
    groups = Counter((p, obj) for p, obj, _, _ in files)
    if any(groups[p, obj] != 3 for p in ("A1mini", "P1P") for obj in range(1, 13)) or len(files) != 72:
        parser.error("Expected three recordings per object and printer")
    counts = Counter(digest for _, _, _, digest in files)
    print("printer,excluded,correct,scored,ties")
    for printer in ("A1mini", "P1P"):
        rows = [(obj, n) for p, obj, n, digest in files if p == printer and counts[digest] == 1]
        if len(rows) < 2:
            parser.error(f"Too few unique recordings for {printer}")
        hits, ties = score(rows)
        print(printer, 36 - len(rows), hits, len(rows), ties, sep=",")


if __name__ == "__main__":
    main()
