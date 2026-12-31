# Lip reading

[← README](../README.md) · [中文](../README.zh-CN.md) · [JSON](../data/cases.json) · [All References](references.md)

> **What is hidden:** Audio track (muted video)  
> **Summary:** Raw model hits ~8% to about half; 72–86% came only with outside lip-reading tools. Many viral clips have no audio to check against.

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
| [The Verge retest: his own muted lines](#verge-hart-lip-miss) | Robert Hart (The Verge) | Dec 17 | [Original](https://www.theverge.com/ai-artificial-intelligence/1058449/openai-gpt-astra-surveillance-machine) |
| [Muted 35 s of himself: 88 of 102 words with an outside model](#creatormagic-lip-tools) | Mike Russell (Creator Magic) | Dec 16 | [Original](https://creatormagic.ai/blog/gpt-6-3-astra-video-audio-tests/) |
| [Muted 60 Minutes clip of Dario Amodei](#hqmank-amodei-60-minutes) | Kai (@hqmank) | Dec 15 | [Original](https://x.com/hqmank/status/2132724874850484735) |
| [Shedeur Sanders's mimed interview, three angles](#alexmichael-shedeur-sanders) | Alex (@alexmichael) | Dec 15 | [Original](https://x.com/alexmichael/status/2132975458799198260) |
| [Muted Kylie Jenner clip, then re-voiced](#chetaslua-kylie-jenner) | Chetaslua (@chetaslua) | Dec 16 | [Original](https://x.com/chetaslua/status/2133105216136602093) |
| [Xi Jinping and Wang Yi leaving the G20 plenary](#realsert-xi-wang-yi) | 真實荒漠 (@realsert8964) | Dec 15 | [Original](https://x.com/realsert8964/status/2132976740696006837) |
| ["100% accuracy" on her own muted clip](#alliekmiller-own-footage) | Allie K. Miller (@alliekmiller) | Dec 14 | [Original](https://x.com/alliekmiller/status/2132613793620664400) |
| [A requested clip at medium, high and max effort](#break-the-build-effort) | Daniel Luedke (@break_the_build) | Dec 17 | [Original](https://x.com/break_the_build/status/2133610143447425460) |
| [18 silent clips: 66% word error alone, 15% with Auto-AVSR](#lipreadpro-18-clips) | Lip Reader Pro | Dec 19 | [Original](https://lipreadpro.com/blog/how-to-read-lips-with-gpt-6-3-astra) |
| [MotionLeak: 20 silent messages, none recovered](#motionleak-lip-miss) | Wu and Cong (MotionLeak) | Dec 21 | [Original](https://arxiv.org/abs/2612.35017) |
| [Two colleagues chatting on mute: near-perfect with two lip models](#better-stack-lip) | Better Stack | Dec 18 | [Original](https://www.youtube.com/watch?v=1-khcO1reIM) |
| [Muted 2016 weekly address: invented text](#maxintel-weekly-address-lip) | Ned Walsch (Max Intel) | Dec 17 | [Original](https://maxintel.org/astra-viral-osint-demos-tested-2026.html) |
| [Three home tests: lips yes, thumb typing half, lies no](#informative-media-lip) | Informative Media | Dec 22 | [Original](https://www.youtube.com/watch?v=AF3yj4qmueM) |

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

<a id="verge-hart-lip-miss"></a>
## The Verge retest: his own muted lines

- **Author:** Robert Hart (The Verge) (Dec 17)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.theverge.com/ai-artificial-intelligence/1058449/openai-gpt-astra-surveillance-machine](https://www.theverge.com/ai-artificial-intelligence/1058449/openai-gpt-astra-surveillance-machine)
- **Given:** His own video reading lines from TV shows, with the audio removed.
- **Hidden:** The spoken lines.
- **Reported result:** Missed. It guessed he was talking about pasta or a project benchmark, with very low confidence. The lip-tracking overlay seen in viral clips did not appear by default.
- **Caveats:** Few details on the attempt; no trial count.
- **Links & follow-ups:** [Unite.AI summary](https://www.unite.ai/gpt-6-3-astra-reconstructs-unseen-writing-in-mixed-privacy-tests/)

<a id="creatormagic-lip-tools"></a>
## Muted 35 s of himself: 88 of 102 words with an outside model

- **Author:** Mike Russell (Creator Magic) (Dec 16)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes, with code or tools](../README.md#model-loop). Astra found and ran an outside lip-reading model.
- **Original link:** [https://creatormagic.ai/blog/gpt-6-3-astra-video-audio-tests/](https://creatormagic.ai/blog/gpt-6-3-astra-video-audio-tests/)
- **Given:** 35 seconds of himself talking with the audio removed; told to use only what it could see.
- **Hidden:** The spoken words.
- **Reported result:** 88 of 102 words right (86%), scored against the original audio. The model found a lip-reading model, ran it and compared the passes.
- **Caveats:** One short clip of the author's own face; not the bare model.
- **Links & follow-ups:** [X post](https://x.com/CreatorMagicAI/status/2133121944413143317) · [Video](https://www.youtube.com/watch?v=TqntZENSyL8)

<a id="hqmank-amodei-60-minutes"></a>
## Muted 60 Minutes clip of Dario Amodei

- **Author:** Kai (@hqmank) (Dec 15)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://x.com/hqmank/status/2132724874850484735](https://x.com/hqmank/status/2132724874850484735)
- **Given:** 12.5 s of a 60 Minutes interview with the audio removed, at High effort. Four setups, from grids of cropped mouth images to the full silent video.
- **Hidden:** The spoken words.
- **Reported result:** The best run got 15 of 29 words, including "in the world of AI", and invented "being one of the pioneers", which Amodei never said.
- **Caveats:** The author's conclusion: about half, far from 100%. The person in the clip did not take part in the test.

<a id="alexmichael-shedeur-sanders"></a>
## Shedeur Sanders's mimed interview, three angles

- **Author:** Alex (@alexmichael) (Dec 15)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://x.com/alexmichael/status/2132975458799198260](https://x.com/alexmichael/status/2132975458799198260)
- **Given:** Three camera angles of the interview in which the quarterback only mouthed his answers.
- **Hidden:** His answers to five questions.
- **Reported result:** Reconstructed replies to all five questions.
- **Caveats:** The answers were never spoken aloud, so nothing can be checked. The person in the clip did not take part in the test.
- **Links & follow-ups:** [Decrypt](https://decrypt.co/385260/reading-lips-guessing-pins-gpt-6-3-astra-getting-creepy) · [Pasquale Pillitteri](https://pasqualepillitteri.it/en/news/43221/chatgpt-lip-reading-gpt-6-3-viral-videos-tests)

<a id="chetaslua-kylie-jenner"></a>
## Muted Kylie Jenner clip, then re-voiced

- **Author:** Chetaslua (@chetaslua) (Dec 16)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://x.com/chetaslua/status/2133105216136602093](https://x.com/chetaslua/status/2133105216136602093)
- **Given:** A Kylie Jenner video with no audio.
- **Hidden:** What was said.
- **Reported result:** Says Astra worked out the words; he then generated the voices and background sound with Higgsfield.
- **Caveats:** No accuracy figure and no original audio to compare. The people in the clip did not take part in the test.

<a id="realsert-xi-wang-yi"></a>
## Xi Jinping and Wang Yi leaving the G20 plenary

- **Author:** 真實荒漠 (@realsert8964) (Dec 15)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://x.com/realsert8964/status/2132976740696006837](https://x.com/realsert8964/status/2132976740696006837)
- **Given:** Footage of a brief exchange between Xi Jinping and Wang Yi before Xi left the plenary.
- **Hidden:** What they said.
- **Reported result:** Captioned a few short lines ("All right", "You go ahead"), each with a fit score between 10% and 30%.
- **Caveats:** The clip labels itself 拟对白 / 非原话 (simulated dialogue, not the original words) and says the fit score is not the chance a line was spoken; many reposts dropped that label. Wang Yi barely moves his mouth. The people in the clip did not take part in the test.
- **Links & follow-ups:** [Pasquale Pillitteri](https://pasqualepillitteri.it/en/news/43221/chatgpt-lip-reading-gpt-6-3-viral-videos-tests)

<a id="alliekmiller-own-footage"></a>
## "100% accuracy" on her own muted clip

- **Author:** Allie K. Miller (@alliekmiller) (Dec 14)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://x.com/alliekmiller/status/2132613793620664400](https://x.com/alliekmiller/status/2132613793620664400)
- **Given:** A clip of herself talking, with no audio.
- **Hidden:** Her words.
- **Reported result:** Says it worked out her exact words, 100% accuracy, and that muting on Zoom no longer protects you.
- **Caveats:** The post attaches a screenshot, not the clip; no blind protocol.
- **Links & follow-ups:** [Pasquale Pillitteri](https://pasqualepillitteri.it/en/news/43221/chatgpt-lip-reading-gpt-6-3-viral-videos-tests)

<a id="break-the-build-effort"></a>
## A requested clip at medium, high and max effort

- **Author:** Daniel Luedke (@break_the_build) (Dec 17)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://x.com/break_the_build/status/2133610143447425460](https://x.com/break_the_build/status/2133610143447425460)
- **Given:** A 41 s video that another account asked people to "lip-sync" with GPT-6.3 Astra.
- **Hidden:** What is said in the clip.
- **Reported result:** Medium "didn't really work", high did better, max "finally gave me results". He was not impressed overall.
- **Caveats:** No accuracy check. The clip came from another account, and the people in it did not take part in the test.
- **Links & follow-ups:** [Request](https://x.com/_Zaraquin/status/2133562549086138629)

<a id="lipreadpro-18-clips"></a>
## 18 silent clips: 66% word error alone, 15% with Auto-AVSR

- **Author:** Lip Reader Pro (Dec 19)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [No](../README.md#model-loop). Auto-AVSR, the public model it was compared with, reads lips without Astra.
- **Original link:** [https://lipreadpro.com/blog/how-to-read-lips-with-gpt-6-3-astra](https://lipreadpro.com/blog/how-to-read-lips-with-gpt-6-3-astra)
- **Given:** 18 public English clips of 9-15 s without audio (564 words), one fresh session each.
- **Hidden:** The spoken words.
- **Reported result:** Astra alone had a 66.49% word error rate and left out 308 of the 564 words. The dedicated model Auto-AVSR had 20.74%, and Astra reviewing that model's draft brought it to 15.25%.
- **Caveats:** Published by a company that sells a lip-reading service, which it reports at 6-9%. Astra's three exact transcripts were all actor clips, some with lines it recognised.
- **Links & follow-ups:** [Auto-AVSR ONNX](https://huggingface.co/eschmechel/auto-avsr-lrs3-vsr-int8-onnx)

<a id="motionleak-lip-miss"></a>
## MotionLeak: 20 silent messages, none recovered

- **Author:** Wu and Cong (MotionLeak) (Dec 21)
- **Models:** GPT-6.3 Astra, Qwen3-Omni, Ming-Lite-Omni-1.5
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://arxiv.org/abs/2612.35017](https://arxiv.org/abs/2612.35017)
- **Given:** Silent video of people speaking, as a close-up of the lower face (20 cm) and from 2-3 m.
- **Hidden:** The spoken messages, in Chinese, English or both.
- **Reported result:** No model recovered a complete message. Astra averaged 2.74% similarity up close and 1.58% at a distance; Qwen and Ming scored zero.
- **Caveats:** Astra was limited to its video tool, with no outside lip-reading model. The same people's handwriting was read far better.

<a id="better-stack-lip"></a>
## Two colleagues chatting on mute: near-perfect with two lip models

- **Author:** Better Stack (Dec 18)
- **Models:** GPT-6.3 Astra, Claude Fable 5.2
- **Model in the loop:** [Yes, with code or tools](../README.md#model-loop). Astra downloaded and ran Auto-AVSR and AV-HuBERT.
- **Original link:** [https://www.youtube.com/watch?v=1-khcO1reIM](https://www.youtube.com/watch?v=1-khcO1reIM)
- **Given:** A silent clip of a conversation between team members.
- **Hidden:** The conversation.
- **Reported result:** Astra's transcript was nearly word for word. Told to rely on its own video understanding, it did much worse. Claude first invented a chat about books, then recovered the speech with the same lip-reading model.
- **Caveats:** One conversation; no word count given in the summary.
- **Links & follow-ups:** [Write-up (Stork.AI)](https://www.stork.ai/blog/gpt-63-astra-reconstructed-hidden-handwriting-and-typing) · [Auto-AVSR](https://github.com/mpc001/auto_avsr) · [AV-HuBERT](https://github.com/facebookresearch/av_hubert)

<a id="maxintel-weekly-address-lip"></a>
## Muted 2016 weekly address: invented text

- **Author:** Ned Walsch (Max Intel) (Dec 17)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://maxintel.org/astra-viral-osint-demos-tested-2026.html](https://maxintel.org/astra-viral-osint-demos-tested-2026.html)
- **Given:** 25 seconds of a public-domain presidential address with the sound removed.
- **Hidden:** The speech, about a medical research programme.
- **Reported result:** Failed. It got "last year" right, rated itself about 15% and filled in lines about unemployment insurance.
- **Caveats:** One clip, no outside lip-reading model.
- **Links & follow-ups:** [Source video](https://commons.wikimedia.org/wiki/File:2016-03-12_President_Obama%27s_Weekly_Address.webm) · [Submission (#8)](https://github.com/sumleo/awesome-astra-side-channel/issues/8)

<a id="informative-media-lip"></a>
## Three home tests: lips yes, thumb typing half, lies no

- **Author:** Informative Media (Dec 22)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.youtube.com/watch?v=AF3yj4qmueM](https://www.youtube.com/watch?v=AF3yj4qmueM)
- **Given:** A muted video of the creator talking; a thumb-typing clip with the keyboard hidden; a video of a family member answering questions.
- **Hidden:** The speech, the typed text and which answers were lies.
- **Reported result:** By the creator's own score: full marks for lip reading, half for typing, zero for lie detection.
- **Caveats:** Scores are from the video description, which gives no word counts and does not say whether outside tools ran.
