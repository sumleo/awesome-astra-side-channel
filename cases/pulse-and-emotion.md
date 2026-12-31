# Pulse, emotion and lying

[← README](../README.md) · [中文](../README.zh-CN.md) · [JSON](../data/cases.json) · [All References](references.md)

> **What is hidden:** Pulse and state of mind  
> **Summary:** One pulse reading came within 5 bpm of a smartwatch and another had nothing to check it against; lie-detector overlays on interviews have no ground truth.

## Index

| Case | Author | Date | Source |
|---|---|---|---|
| [Pulse from 4K video of his face](#creatormagic-heart-rate) | Mike Russell (Creator Magic) | Dec 16 | [Original](https://creatormagic.ai/blog/gpt-6-3-astra-video-audio-tests/) |
| ["Lie detector" on a Dario Amodei interview](#aimikoda-lie-detector) | Kōda (@aimikoda) | Dec 12 | [Original](https://x.com/aimikoda/status/2131560823101546625) |
| ["Lie detector" on Elizabeth Holmes footage](#sobradob-holmes-lie) | Boaz Sobrado (@sobradob) | Dec 16 | [Original](https://x.com/sobradob/status/2133279679331373204) |
| [Micro-expression scan of a Justin Sun interview](#leafyeah-justin-sun) | Leaf Yeah (Bilibili: PyTorchChina) | Dec 14 | [Original](https://www.bilibili.com/video/BV1D3CXzoEd8/) |
| [Micro-expression timeline from a 32 s face video](#getllms-micro-expressions) | GetLLMs | Dec 2026 | [Original](https://m.163.com/tech/article/LECA9COH00098IEO.html) |
| [Pulse from a talking video: 73 against a watch's 78](#telegraph-pulse-watch) | The Telegraph Online (India) | Dec 2026 | [Original](https://m.dailyhunt.in/news/india/english/the+telegraph-epaper-thtlgrph/we+put+openais+gpt63+astra+to+the+test+on+pulse+handwriting+and+lip+reading+does+it+trip+up-newsid-n737192186) |

<a id="creatormagic-heart-rate"></a>
## Pulse from 4K video of his face

- **Author:** Mike Russell (Creator Magic) (Dec 16)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://creatormagic.ai/blog/gpt-6-3-astra-video-audio-tests/](https://creatormagic.ai/blog/gpt-6-3-astra-video-audio-tests/)
- **Given:** Raw 4K60 studio footage of his face, plus a 1080p copy.
- **Hidden:** His pulse.
- **Reported result:** Estimated 77 beats per minute from slight skin-colour changes on the forehead and cheeks, and warned not to trust it much. Only 113 of its 393 readings passed its own checks.
- **Caveats:** No reference measurement ("I was not wearing a watch"). The author calls it a fun test, not a medical one.
- **Links & follow-ups:** [X post](https://x.com/CreatorMagicAI/status/2133138561415184401) · [Video](https://www.youtube.com/watch?v=TqntZENSyL8)

<a id="aimikoda-lie-detector"></a>
## "Lie detector" on a Dario Amodei interview

- **Author:** Kōda (@aimikoda) (Dec 12)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes, with code or tools](../README.md#model-loop). Astra wrote face-tracking and pitch-analysis code to build the overlay.
- **Original link:** [https://x.com/aimikoda/status/2131560823101546625](https://x.com/aimikoda/status/2131560823101546625)
- **Given:** A clip of his TIME interview answer on whether AI companies should merge, with a prompt for a lie-detection video that tracks face and voice.
- **Hidden:** Whether he was telling the truth.
- **Reported result:** An 82 s overlay tracking head position, pitch against a baseline, repeated phrases and hedges. Verdict: "Truthfulness: Inconclusive", with each card noting that the cues cannot tell whether he lied.
- **Caveats:** One clip and no truth label. Chinese reposts headlined it as "not one true word". The person in the clip did not take part in the test.
- **Links & follow-ups:** [AITOP100 (Chinese)](https://www.aitop100.cn/infomation/details/35145.html)

<a id="sobradob-holmes-lie"></a>
## "Lie detector" on Elizabeth Holmes footage

- **Author:** Boaz Sobrado (@sobradob) (Dec 16)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://x.com/sobradob/status/2133279679331373204](https://x.com/sobradob/status/2133279679331373204)
- **Given:** Footage of the former Theranos CEO, with a prompt to act as a lie detector.
- **Hidden:** Whether she was lying.
- **Reported result:** A panel of deception scores ending in a "LIE" verdict. He claims 100% accuracy and that it caught Holmes in six seconds.
- **Caveats:** The clip's last frame footnotes the SEC's 2018 complaint, so public case facts may have fed the verdict. Community note: one success is shown, with failed tries and prompt hints left out. The person in the clip did not take part in the test.
- **Links & follow-ups:** [Tech Times UK](https://www.techtimes.co.uk/ai-demos-trump-epstein-recording-lie-detection-1811233)

<a id="leafyeah-justin-sun"></a>
## Micro-expression scan of a Justin Sun interview

- **Author:** Leaf Yeah (Bilibili: PyTorchChina) (Dec 14)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.bilibili.com/video/BV1D3CXzoEd8/](https://www.bilibili.com/video/BV1D3CXzoEd8/)
- **Given:** An 82 s interview clip of Justin Sun talking with Shao Ailun about a relationship controversy and the limits of wealth.
- **Hidden:** His state of mind.
- **Reported result:** Flagged five moments (pitch rising to 291 Hz against a 157 Hz baseline, pauses, gestures, glances) as defensive and evasive, without calling anything a lie.
- **Caveats:** Presented as entertainment; no ground truth. The person in the clip did not take part in the test.
- **Links & follow-ups:** [KongchangAI](https://kongchang.com/en/articles/560k-viewers-watch-gpt-6-3-astra-turned-into-an-ai-lie-detector-flagging-5-defensive-signals-in-a-justin-sun-interview)

<a id="getllms-micro-expressions"></a>
## Micro-expression timeline from a 32 s face video

- **Author:** GetLLMs (Dec 2026)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes, with code or tools](../README.md#model-loop). MediaPipe tracked facial landmarks across 800 frames.
- **Original link:** [https://m.163.com/tech/article/LECA9COH00098IEO.html](https://m.163.com/tech/article/LECA9COH00098IEO.html)
- **Given:** A 32 s video of a face.
- **Hidden:** When the person smiled, opened their mouth, closed their eyes or moved their brows.
- **Reported result:** The model analysed 160 sampled frames and MediaPipe tracked landmarks over 800 frames, giving live curves for smiling, mouth opening, eye closing and brow movement.
- **Caveats:** It records when someone smiled, not why; no validation. Reported by NetEase; the original GetLLMs post was not found.

<a id="telegraph-pulse-watch"></a>
## Pulse from a talking video: 73 against a watch's 78

- **Author:** The Telegraph Online (India) (Dec 2026)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://m.dailyhunt.in/news/india/english/the+telegraph-epaper-thtlgrph/we+put+openais+gpt63+astra+to+the+test+on+pulse+handwriting+and+lip+reading+does+it+trip+up-newsid-n737192186](https://m.dailyhunt.in/news/india/english/the+telegraph-epaper-thtlgrph/we+put+openais+gpt63+astra+to+the+test+on+pulse+handwriting+and+lip+reading+does+it+trip+up-newsid-n737192186)
- **Given:** A video of the reporter speaking.
- **Hidden:** Heart rate, read from a smartwatch at the time.
- **Reported result:** Astra said 73 beats per minute; the smartwatch read 78.
- **Caveats:** One reading. The paper says it is not for medical use. Read through a syndicated copy on Dailyhunt.
