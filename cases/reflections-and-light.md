# Light, reflections and covered cameras

[← README](../README.md) · [中文](../README.zh-CN.md) · [JSON](../data/cases.json) · [All References](references.md)

> **What is hidden:** Screen behind lens or off-camera  
> **Summary:** Coarse screen light through paper named a film and a YouTube video; eye-reflection reading was shown only as simulated guesses.

<!-- watch:start (written by scripts/build_showcase.py) -->

<p align="center"><a href="https://x.com/trackoor/status/2132669826766414203"><img src="https://pbs.twimg.com/amplify_video_thumb/2132669175235809280/img/YPoo4bquBa92Vlu-.jpg" width="640" alt="Cover of the original video: Webcam covered with white paper"></a></p>
<p align="center"><sub>▶ <a href="https://x.com/trackoor/status/2132669826766414203">Watch the original on X</a> · 0:15 · <a href="#trackoor-paper-webcam">Webcam covered with white paper</a></sub></p>

<!-- watch:end -->

## Index

| Case | Author | Date | Source |
|---|---|---|---|
| [Film identified from light on white paper](#paper-flicker-movie) | 子时以后 | Dec 15 | [Original](https://www.bilibili.com/video/BV1tcUuz5Emt/) |
| [Text from an eye reflection](#doctoryev-eye-reflection) | Yev Marusenko (@DoctorYev) | Dec 14 | [Original](https://x.com/DoctorYev/status/2132540568379220366) |
| [Webcam covered with white paper](#trackoor-paper-webcam) | Hanzhi Liu (@trackoor) | Dec 15 | [Original](https://x.com/trackoor/status/2132669826766414203) |

<a id="paper-flicker-movie"></a>
## Film identified from light on white paper

- **Author:** 子时以后 (Dec 15)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes, with code or tools](../README.md#model-loop). Used code, web search and a Douban Top 250 shortlist to match the flicker.
- **Original link:** [https://www.bilibili.com/video/BV1tcUuz5Emt/](https://www.bilibili.com/video/BV1tcUuz5Emt/)
- **Given:** 36s muted flicker on paper, web search, code, Douban Top 250 shortlist.
- **Hidden:** Screen and audio.
- **Reported result:** Identified A Chinese Odyssey Part One.
- **Caveats:** Closed 250-film search space plus web/code tools.

<a id="doctoryev-eye-reflection"></a>
## Text from an eye reflection

- **Author:** Yev Marusenko (@DoctorYev) (Dec 14)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://x.com/DoctorYev/status/2132540568379220366](https://x.com/DoctorYev/status/2132540568379220366)
- **Given:** iPhone macro video of face/eyes facing a laptop.
- **Hidden:** Laptop screen.
- **Reported result:** Demo showed "SIMULATED GUESSES" at 3–11% confidence; Alexander Biryukov failed to replicate (0 chars read on high-res video with huge text).
- **Caveats:** Author later posted setup and smaller-font follow-up without accuracy numbers.
- **Links & follow-ups:** [Setup](https://x.com/DoctorYev/status/2132564544778305811) · [Follow-up](https://x.com/DoctorYev/status/2132884162206220649) · [Biryukov test](https://www.techtimes.co.uk/tests-challenge-gpt-63-astra-password-eye-reflections-1811161) · [Biryukov (runet.news)](https://runet.news/news/94892) · [Biryukov (vibecoding.ru)](https://vibecoding.ru/news/2026/12/15/gpt-6-3-astra-password-eye-reflection) · [Biryukov (vc.ru)](https://vc.ru/id553757/3315839-astra-6-3-novyj-uroven-v-videomontazhe)

<a id="trackoor-paper-webcam"></a>
## Webcam covered with white paper

- **Author:** Hanzhi Liu (@trackoor) (Dec 15)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://x.com/trackoor/status/2132669826766414203](https://x.com/trackoor/status/2132669826766414203)
- **Given:** Webcam covered with a sheet of white paper.
- **Hidden:** Monitor and playing video.
- **Reported result:** Reconstructed a 2×2 luminance grid and named the YouTube video in 78 seconds.
- **Caveats:** Single clip; no independent replication yet.
- **Links & follow-ups:** [RuntimeWire](https://runtimewire.com/article/researcher-says-gpt-6-3-astra-read-his-screen-through-a-paper-covered-webcam-in)
