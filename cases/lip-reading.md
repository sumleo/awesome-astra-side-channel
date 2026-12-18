# Lip reading

[← README](../README.md) · [中文](../README.zh-CN.md) · [JSON](../data/cases.json) · [All References](references.md)

> **What is hidden:** Audio track (muted video)  
> **Summary:** Raw model hits ~8% blind; rises to ~72% only by calling open-source lip-reading tools.

<!-- watch:start (written by scripts/build_showcase.py) -->

<p align="center"><a href="#volkov-podcast-lip"><img src="../assets/demos/volkov-podcast-lip.gif" width="640" alt="Illustration. A muted video of a person talking; 184 words were spoken. On its own the model reads 15 of them, 8.2 percent. After calling four lip-reading tools, 132 of them, 71.7 percent."></a></p>
<p align="center"><sub>An illustration of <a href="#volkov-podcast-lip">Blind test on own 52s podcast clip</a>, drawn for this list. Not the original footage.</sub></p>

<!-- watch:end -->

## Index

| Case | Author | Date | Source |
|---|---|---|---|
| [Blind test on own 52s podcast clip](#volkov-podcast-lip) | Alex Volkov (ThursdAI) | Dec 16 | [Original](https://www.tokenpost.com/news/technology/76517) |
| [40 of 90 Chinese characters (with tools)](#op7418-40-of-90) | 歸藏 (@op7418) | Dec 13 | [Original](https://x.com/op7418/status/2132015279509328183) |
| [Pacers courtside couple](#pacers-couple) | Alex (@alexmichael) | Dec 15 | [Original](https://x.com/alexmichael/status/2132910727107080670) |
| [LeBron 2024 courtside clip](#kriskay-lebron) | Kris Kay (@thekriskay) | Dec 14 | [Original](https://x.com/thekriskay/status/2132498722500083835) |
| [100% silent lip-reading claim, retracted](#caleb-retraction) | Caleb Eom (@calebfoundry) | Dec 13–14 | [Original](https://x.com/calebfoundry/status/2132211633027961219) |
| [Chinese dialect movie scenes (muted)](#chinese-dialect-lip) | 梅干菜烧饼不加肉 | Dec 15 | [Original](https://www.bilibili.com/video/BV1zjUuzAE9D/) |
| [Purported zero-audio courtside lip-reading demo](#lakshya-zero-audio-lip) | Lakshya (@Its_lakshya_ai) | Dec 15 | [Original](https://x.com/Its_lakshya_ai/status/2132681247487074457) |
| [Independent muted lip-reading test (~1/3 words, hallucinations)](#gostev-muted-lip-miss) | Peter Gostev | Dec 15 | [Original](https://pasqualepillitteri.it/news/43220/gpt-6-3-astra-legge-labiale-video-test) |
| [Bleeped company names in public interview](#weibo-bleeped-company-lip) | Weibo poster (via ai-privacy-atlas) | Dec 2026 | [Original](https://m.weibo.cn/2/detail/5376274233033335) |

<a id="volkov-podcast-lip"></a>
## Blind test on own 52s podcast clip

- **Author:** Alex Volkov (ThursdAI) (Dec 16)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes, with code or tools](../README.md#model-loop). Ran four open-source lip-reading models and combined their output; 8.2% without tools.
- **Original link:** [https://www.tokenpost.com/news/technology/76517](https://www.tokenpost.com/news/technology/76517)
- **Given:** 52s silent clip (184 words) with audio stripped.
- **Hidden:** Spoken audio.
- **Reported result:** 8.2% (15/184) without tools; 71.7% after Astra ran 4 open-source lip-reading models and combined them.
- **Caveats:** Shows gap between raw visual perception and tool orchestration.
- **Links & follow-ups:** [MarsBit](https://news.marsbit.co/flash/20261216175115218873.html) · [EconoTimes](https://econotimes.com/GPT-6-3-Astra-Accuracy-Rises-From-8-2-to-71-7-After-Tool-Access-1787278)

<a id="op7418-40-of-90"></a>
## 40 of 90 Chinese characters (with tools)

- **Author:** 歸藏 (@op7418) (Dec 13)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes, with code or tools](../README.md#model-loop). Used external lip-reading tools.
- **Original link:** [https://x.com/op7418/status/2132015279509328183](https://x.com/op7418/status/2132015279509328183)
- **Given:** Muted speaking clip with tool access.
- **Hidden:** Spoken words.
- **Reported result:** 40/90 characters matched; author noted low accuracy and tool usage.
- **Caveats:** Single run.

<a id="pacers-couple"></a>
## Pacers courtside couple

- **Author:** Alex (@alexmichael) (Dec 15)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://x.com/alexmichael/status/2132910727107080670](https://x.com/alexmichael/status/2132910727107080670)
- **Given:** Silent viral courtside footage.
- **Hidden:** Conversation audio.
- **Reported result:** Returned full dialogue, but couple had already told the press what they said.
- **Caveats:** Cannot separate lip reading from web/training knowledge.

<a id="kriskay-lebron"></a>
## LeBron 2024 courtside clip

- **Author:** Kris Kay (@thekriskay) (Dec 14)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://x.com/thekriskay/status/2132498722500083835](https://x.com/thekriskay/status/2132498722500083835)
- **Given:** Famous 2024 silent courtside clip.
- **Hidden:** Audio.
- **Reported result:** ITavisen and Read My Lips AI noted the clip was transcribed online in 2024 and failed blind tests without hints.
- **Caveats:** No uncontaminated ground truth.
- **Links & follow-ups:** [ITavisen](https://itavisen.no/2026/12/16/ai-avslorer-pin-koder-passord-personvern/) · [Read My Lips AI](https://www.youtube.com/watch?v=6lnYL2c4Kb0)

<a id="caleb-retraction"></a>
## 100% silent lip-reading claim, retracted

- **Author:** Caleb Eom (@calebfoundry) (Dec 13–14)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes, with code or tools](../README.md#model-loop). A separate transcription service produced the text; Astra only edited it.
- **Original link:** [https://x.com/calebfoundry/status/2132211633027961219](https://x.com/calebfoundry/status/2132211633027961219)
- **Given:** Clip presented as silent lip reading.
- **Hidden:** Audio.
- **Reported result:** After a Community Note, clarified a separate transcription service produced the text and Astra only edited it.
- **Caveats:** Author clarification on Dec 14.
- **Links & follow-ups:** [Clarification](https://x.com/calebfoundry/status/2132503593827627151) · [差生数码](https://www.youtube.com/watch?v=Vxv6zkmdtyc)

<a id="chinese-dialect-lip"></a>
## Chinese dialect movie scenes (muted)

- **Author:** 梅干菜烧饼不加肉 (Dec 15)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.bilibili.com/video/BV1zjUuzAE9D/](https://www.bilibili.com/video/BV1zjUuzAE9D/)
- **Given:** Audio stripped from famous movie clips.
- **Hidden:** Dialogue audio.
- **Reported result:** Claimed accurate lines and synthesized dialect dubs; famous scenes carry strong memorization risk.
- **Caveats:** Also see 沧溟客- and 白毛钢板萝莉大王 (explicitly disclaimed as guessing).
- **Links & follow-ups:** [沧溟客-](https://www.bilibili.com/video/BV1JLm2zvEm7/) · [白毛钢板萝莉大王](https://www.bilibili.com/video/BV1MVUKzBEaa/)

<a id="lakshya-zero-audio-lip"></a>
## Purported zero-audio courtside lip-reading demo

- **Author:** Lakshya (@Its_lakshya_ai) (Dec 15)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://x.com/Its_lakshya_ai/status/2132681247487074457](https://x.com/Its_lakshya_ai/status/2132681247487074457)
- **Given:** Muted public/courtside video footage with zero audio.
- **Hidden:** Spoken dialogue audio.
- **Reported result:** Purported lip-reading from silent video; accuracy and edit history unverified.
- **Caveats:** Informal single demo without blind ground-truth metrics; reply (@PeteSchmidinger) noted captions appeared before the full sentence was spoken, suggesting editing or pre-existing transcripts.
- **Links & follow-ups:** [Reply critique](https://x.com/PeteSchmidinger/status/2133175621240906011)

<a id="gostev-muted-lip-miss"></a>
## Independent muted lip-reading test (~1/3 words, hallucinations)

- **Author:** Peter Gostev (Dec 15)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://pasqualepillitteri.it/news/43220/gpt-6-3-astra-legge-labiale-video-test](https://pasqualepillitteri.it/news/43220/gpt-6-3-astra-legge-labiale-video-test)
- **Given:** Muted speaking video analyzed with Astra's native video-understanding tool in Codex (no audio, no auxiliary lip-reading models).
- **Hidden:** Spoken dialogue audio.
- **Reported result:** Got only ~1/3 of words right; produced fluent but fabricated substitutions (e.g., "developmental disabilities" -> "this amazing ability").
- **Caveats:** Independent negative/partial-miss test warning against claims without blind evaluation.

<a id="weibo-bleeped-company-lip"></a>
## Bleeped company names in public interview

- **Author:** Weibo poster (via ai-privacy-atlas) (Dec 2026)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://m.weibo.cn/2/detail/5376274233033335](https://m.weibo.cn/2/detail/5376274233033335)
- **Given:** Public interview clip with visible mouth movements and surrounding dialogue; two company names bleeped out.
- **Hidden:** Bleeped company names.
- **Reported result:** Model suggested two candidate company names (1 clip, no trial count).
- **Caveats:** No unedited original audio provided for ground-truth verification; surrounding topic context alone may yield plausible guesses.
- **Links & follow-ups:** [Aliyun discussion](https://developer.aliyun.com/article/1799660)
