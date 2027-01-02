# Can a recording reveal equipment condition?

[中文](machine-events.zh-CN.md) · [Español](machine-events.es.md) · [Back to the catalog](../README.md#robots-and-3d-printers)

Run these comparisons on archived measurements from physical hardware. The programs use the released labels to form comparisons and evaluate scores. No model or robot connection is needed. The comparison rates are descriptive. A pair may share its clips with other pairs, and consecutive cycles may come from the same run.

## Run locally

Use Python 3.9 or later and FFmpeg for the audio tests. The Python script uses only the standard library. The optional listening example also needs ffplay. Set CACHE to a folder outside the repository. The five comparisons together download about 830 MB. Allow another 600 MB of temporary space for decoded printer audio.

    CACHE="$HOME/.cache/robot-events"
    python3 scripts/machine_events.py "$CACHE" --only vibration --fetch
    python3 scripts/machine_events.py "$CACHE" --only drone --fetch --listen
    python3 scripts/machine_events.py "$CACHE" --fetch > results.json
    python3 scripts/machine_events.py "$CACHE" > repeated.json

The first command needs less than 1 MB. Each download is checked against a SHA-256 digest. Omit `--fetch` to work entirely offline. Other individual tests are `--only timing`, `--only printer` and `--only contact`. Compare the JSON with [the aggregate measurements](../data/machine_events.json). Small floating-point differences can occur between platforms.

## Can the choice survive a swap?

After caching all five releases, verify the measurements and create 30 pairs per task. The two orders give 60 questions per task. They reuse the same observations.

    python3 scripts/machine_events.py "$CACHE" --check data/machine_events.json
    python3 scripts/machine_pairs.py "$CACHE" --blind "$CACHE/trials"

Keep `key.csv` separate. Use only the task and the A and B values in `questions.jsonl` to prepare each question. Ask which item represents a cut propeller, an oil leak, a final test cycle, a printer event or a collision. Match the predictions by `id` to the key after testing. Save a CSV with columns `model,pair,answer,choice` using A or B for the correct and chosen rows.

    python3 scripts/summarize_trials.py predictions.csv

The summary counts correct and top-row choices out of 60. It counts consistent pairs and pairs correct in both orders out of 30. A fixed choice of B gets 30 correct and zero consistent pairs. For a second run on identical questions add `--repeat second.csv`.

## Which clip has a cut propeller?

[Yi, Choi and Lee, 2023](https://doi.org/10.5281/zenodo.7779574) · CC BY 4.0 · [Recording protocol](https://arxiv.org/abs/2304.11708).

The listening example plays an intact and a cut-propeller recording in random order at matched peak amplitude. Both are half-second forward maneuvers with pond noise in the 12–13 dB signal-to-noise band. The first matching normal and PC1 files in archive order are used. Press Enter to reveal the labels and spectral ranking. Playback is optional and its order does not change the aggregate scores.

We read the contiguous test/mic1 directory of drone_A.tar, bytes 2073308672 through 2313998335 inclusive. Save that range as `drone_A_test_mic1.tar` for a manual download. The test files have WAV names and FLAC contents. FFmpeg reads only numerically named temporary copies. We compare all 1,200 normal and 4,800 propeller-cut clips in that partition, excluding motor faults. The aircraft was tethered in an anechoic chamber. The release adds background recordings to the microphone signal.

For each 8,000-sample clip we omit 32 samples at each end, center 31 non-overlapping 256-sample frames, apply a Hann window and sum power per frequency bin. We take logs of the 128 positive-frequency bins and subtract their mean to cancel uniform gain. For each tested maneuver and noise site, both are absent from the recordings used to estimate the two mean profiles. A dot product with the cut-minus-normal profile ranks clips in the same order as the difference in squared distances to the two means. File labels determine grouping and references. Neither filenames nor label values enter an individual clip's features.

Within each maneuver, noise site and 1 dB band we compare all cut and intact pairs, counting ties as half. The unweighted mean over the 150 groups is 83.8% for spectral shape and 44.3% for choosing the louder clip by AC RMS. These are exploratory comparisons within one drone's test partition. We used the partition for both reference estimation and evaluation across disjoint conditions. A new aircraft or recording session would be needed to assess transfer.

## What changes in a wear test?

Both calculations use the [Robot Joint Early-Warning Benchmark](https://doi.org/10.5281/zenodo.25072537) by forgottenl5 (2026), [pinned feature tables](https://huggingface.co/datasets/forgottenl5/robot-joint-early-warning/tree/41cd30c501c5d4db24f838ed8689f78c5872f33e/data). The benchmark already describes the timing cue. The comparisons use its numerical summaries of physical tests.

- [Moore and Sawyer, KR16, 2025](https://doi.org/10.15131/shef.data.27368490.v1) · CC BY 4.0. Select running tests at 25.6 kHz, joint 3 moving at full speed, joint 3 temperature from 64 °C inclusive to 66 °C exclusive. Exclude 9–19 January 2023 inclusive for transition uncertainty and 3 February for sensor dropout. In 179 healthy and 329 oil-leak records, median RMS vibration at joint 2 rose from 7.37 to 10.42 m/s². At joint 3 it fell from 11.37 to 9.90 m/s². Both directions persist in each one-degree band. Temperature and the running flag are selection controls. Date and phase remain confounded.
- [Giacomuzzo et al., ME-AD, 2026](https://doi.org/10.5281/zenodo.20817531) · CC BY-SA 4.0. Count cycles at least two samples longer than usual for each operation code, using the published cycle_extra_samples field. Counts are 18/10,334 in healthy_eval, 174/1,208 in late and 354/400 in faulty_test. The last group comprises the final 50 cycles per operation code. The JSON also shows the one-sample cutoff and each operation separately. A difference in telemetry length alone cannot establish time to failure.

## Does the comparison require the event itself?

- [Kim et al., ASD3DP, 2026](https://doi.org/10.5281/zenodo.21313911) · [CC BY 4.0](https://github.com/LUDO-Lab-Research/ASD3DP/blob/main/LICENSE_NOTICE.md). Use session 0034, channel 1, with controlled motion and no filament. Keep audible intervals that start in the printing-motion phase, last at least 200 ms and begin at least two seconds after the previous interval. Compare each 200 ms window's AC RMS with a reference starting 1.5 s before onset. The last pre-onset window was louder in 174/294 comparisons and the first window starting at onset in 237/294. Listeners marked the boundaries from sound. This measures audibility at a known annotation, without an independent physical contact time.
- [Zhang, KUKA LWR4+, 2022](https://doi.org/10.5281/zenodo.6461868) · CC BY 4.0. From joint 1 alone, take the largest absolute difference between consecutive samples within each 100 ms window. Compare all 6,960 collision traces against all 7,583 manual-contact traces. The proportion ranking collision higher was 45.8% immediately before the annotated 256 ms onset, 81.0% in the window beginning there and 30.4% in the next window. These labels describe the contact protocol. The release does not establish contact location, independence of traces or human intent.

All comparisons are retrospective. They do not establish safe warning times, identify sabotage or qualify a protective function. The original data stay with their publishers under the indicated terms.
