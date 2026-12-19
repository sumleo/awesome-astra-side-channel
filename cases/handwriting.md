# Handwriting and drawing

[← README](../README.md) · [中文](../README.zh-CN.md) · [JSON](../data/cases.json) · [All References](references.md)

> **What is hidden:** Pen tip and paper  
> **Summary:** Works on slow, large, or familiar phrases with sound; misses on noisy audio, cursive, or messy writing. One retest worked only at high reasoning effort.

<!-- watch:start (written by scripts/build_showcase.py) -->

<p align="center"><a href="https://x.com/hqmank/status/2131982229488492833"><img src="https://pbs.twimg.com/amplify_video_thumb/2131981699231997952/img/FJKZTQfL9HYFKaRy.jpg" width="640" alt="Cover of the original video: &quot;Hello World&quot; from upper pen barrel"></a></p>
<p align="center"><sub>▶ <a href="https://x.com/hqmank/status/2131982229488492833">Watch the original on X</a> · 0:08 · <a href="#kai-hello-world">&quot;Hello World&quot; from upper pen barrel</a></sub></p>

<!-- watch:end -->

## Index

| Case | Author | Date | Source |
|---|---|---|---|
| [Handwriting from hand motion and pen sound](#saad-pen-ablation) | Saad (@saad_im5) | Dec 12 | [Original](https://x.com/saad_im5/status/2131861614479769869) |
| ["Hello World" from upper pen barrel](#kai-hello-world) | Kai (@hqmank) | Dec 13 | [Original](https://x.com/hqmank/status/2131982229488492833) |
| ["I'm better than Claude" + redrawn strokes](#techguyver-better-than-claude) | Techguyver (@techguyver) | Dec 12 | [Original](https://x.com/techguyver/status/2131599554143510807) |
| [Letters and drawings from pen motion](#skalski-stick-letters) | Piotr Skalski (@skalskip92) | Dec 13 | [Original](https://x.com/skalskip92/status/2132156440534270400) |
| [Archival 2019 footage (Meghan Markle)](#skalski-meghan-markle) | Piotr Skalski (@skalskip92) | Dec 14 | [Original](https://x.com/skalskip92/status/2132499277264105716) |
| [Stick-figure doodle (self-scored 90/100)](#ice-stick-figure) | Ice Universe (@UniverseIce) | Dec 13 | [Original](https://x.com/UniverseIce/status/2132086979034767730) |
| [A, B, C, or D across three input modes](#nfs360-abcd) | NFS360 | Dec 13 | [Original](https://www.bilibili.com/video/BV1ScCyzaEKE/) |
| [Nine Chinese characters, 6 of 9 right](#maosan-9-chars) | 毛三说 | Dec 2026 | [Original](https://zhuanlan.zhihu.com/p/2116216345616504767) |
| [Journalist test: "第一财经" in 31 minutes](#yicai-31min) | 刘晓洁 (Yicai) | Dec 16 | [Original](https://www.yicai.com/news/103484142.html) |
| [36Kr test: Tang poem hit, English cursive miss](#appso-poem-vs-cursive) | APPSO / 36Kr | Dec 2026 | [Original](https://www.kocpc.com.tw/archives/707409) |
| [Messy Chinese: Astra vs. Gemini & Qwen4 35B](#dycsrl-cross-model) | dycsrl | Dec 13 | [Original](https://www.bilibili.com/video/BV1r5CyzXEH4/) |
| [Three full misses: 蔡蔡TV, TVBS, and 七际_Sun](#caicai-tvbs-qiji-misses) | 蔡蔡TV / TVBS / 七际_Sun | Dec 13–14 | [Original](https://news.tvbs.com.tw/life/4065744) |
| [Chinese characters from barrel and sound](#wangbooth-chinese) | WangBooth (@_wangbooth) | Dec 12 | [Original](https://x.com/_wangbooth/status/2131750398017012027) |
| ["Do not study hard" below frame](#buhanxi-do-not-study-hard) | 卜寒兮 | Dec 2026 | [Original](https://www.zhihu.com/question/2115698343007593278/answer/2115961480625628257) |
| ["南昌大学" in 12 minutes](#yuumi-nanchang) | Yuumi | Dec 13 | [Original](https://c.m.163.com/news/a/LE9L1P2600097U7T.html) |
| [Audio-only handwriting: seven-character quatrain](#xiangcao-audio-poem) | 香草豐川祥 | Dec 14 | [Original](https://www.bilibili.com/video/BV1hQCXz8ENS/) |
| [Audio-only handwriting (no video)](#shidaduizhang-audio-writing) | 史大队长 | Dec 14 | [Original](https://www.bilibili.com/video/BV1gqUFzZEdF/) |
| [25-second pen-motion clip](#skyxiaoyu-pen) | Sky小羽 | Dec 14 | [Original](https://www.bilibili.com/video/BV1ftCUz8E6n/) |
| [Complex English word test](#fusheng-complex-word) | 傅盛 | Dec 14 | [Original](https://www.bilibili.com/video/BV1vrCDzbEjd/) |
| [19s clip, 27m analysis, 9 letters](#chaoxia-9-letters) | 超侠NuCris | Dec 13 | [Original](https://www.bilibili.com/video/BV153C1zyEDR/) |
| [13 Chinese characters with length hint](#hhr-13-chars) | HHR小胡 | Dec 14 | [Original](https://www.bilibili.com/video/BV1RZCSzZE4E/) |
| [6 Chinese characters out of frame](#huaju-6-chars) | 一个话剧爱好者 | Dec 13 | [Original](https://www.bilibili.com/video/BV1BHCkzgEPy/) |
| [6-minute pen-sound inference](#tripfz-6min) | TRIPFZ | Dec 13 | [Original](https://www.bilibili.com/video/BV1aqC2z1EbC/) |
| [Pen-motion test noting context & anchor tweaks](#huanle-tracking-adjust) | 欢乐时光就要来啦 | Dec 13 | [Original](https://www.bilibili.com/video/BV1UNC2zqE7H/) |
| [8-second English pen-shaft clip](#caoyifan-8s) | 曹一凡同学 | Dec 13 | [Original](https://www.bilibili.com/video/BV15DCCzgEzA/) |
| [Child's handwriting from pen-cap trajectory (13m)](#muma-child-13m) | 木妈 | Dec 2026 | [Original](https://www.xiaohongshu.com/explore/6b2002d6000000000901985d) |
| [Pen-barrel stripe anchor leak](#xhs-barrel-stripes) | Xiaohongshu creator | Dec 2026 | [Original](https://www.xiaohongshu.com/explore/6b215172000000001402385b) |
| [V2EX user note: Opus 5.5 vs. Astra](#idigger-v2ex-opus) | idigger | Dec 14 | [Original](https://www.v2ex.com/t/1264589) |
| [Out-of-frame handwriting via 186-frame tracking code](#floydbishop-186-frames) | Floyd Bishop (@floydbishop) | Dec 16 | [Original](https://www.youtube.com/watch?v=TuoWDKsftJk) |
| [Dex-Writing: pen motion to MuJoCo hand replay](#studeas-dex-writing) | Studeas (GitHub) | Dec 13 | [Original](https://github.com/Studeas/Dex-Writing) |
| [The Verge retest: handwriting only at high effort](#verge-hart-handwriting) | Robert Hart (The Verge) | Dec 17 | [Original](https://www.theverge.com/ai-artificial-intelligence/1058449/openai-gpt-astra-surveillance-machine) |

<a id="saad-pen-ablation"></a>
## Handwriting from hand motion and pen sound

- **Author:** Saad (@saad_im5) (Dec 12)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://x.com/saad_im5/status/2131861614479769869](https://x.com/saad_im5/status/2131861614479769869)
- **Given:** Video of hand and upper pen shaft with paper scratch sound.
- **Hidden:** Pen tip, paper, and written English phrase.
- **Reported result:** Claimed exact text match with capitals; SMZDM later reported an ablation on the same clip dropped from 5/5 words with audio to 1/5 without audio (a note later dropped from the original post).
- **Caveats:** Original post does not show the target text or raw output.
- **Links & follow-ups:** [SMZDM analysis](https://post.m.smzdm.com/p/arzlk3dz/)

<a id="kai-hello-world"></a>
## "Hello World" from upper pen barrel

- **Author:** Kai (@hqmank) (Dec 13)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://x.com/hqmank/status/2131982229488492833](https://x.com/hqmank/status/2131982229488492833)
- **Given:** Hand and upper half of pen, with writing sound.
- **Hidden:** Pen tip, paper, and written text.
- **Reported result:** Returned "Hello World" with both capitals.
- **Caveats:** Short cliché phrase written large and slowly.

<a id="techguyver-better-than-claude"></a>
## "I'm better than Claude" + redrawn strokes

- **Author:** Techguyver (@techguyver) (Dec 12)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://x.com/techguyver/status/2131599554143510807](https://x.com/techguyver/status/2131599554143510807)
- **Given:** Hand and upper pen shaft with audio.
- **Hidden:** Pen tip and paper.
- **Reported result:** Reconstructed the English phrase and plotted stroke paths.
- **Caveats:** Single demo clip; stroke plot relied on text inference first.
- **Links & follow-ups:** [The Code](https://thecode.media/gpt-63-astra-prochitala-rukopisnyj-tekst-ne-vidya-samu-nadpis/)

<a id="skalski-stick-letters"></a>
## Letters and drawings from pen motion

- **Author:** Piotr Skalski (@skalskip92) (Dec 13)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://x.com/skalskip92/status/2132156440534270400](https://x.com/skalskip92/status/2132156440534270400)
- **Given:** Video of hand and pen shaft movement.
- **Hidden:** Pen tip and paper.
- **Reported result:** Reconstructed written letters and simple drawings.
- **Caveats:** No trial count or accuracy figure.
- **Links & follow-ups:** [Tablet News](https://tablet-news.com/gpt-6-3-astra-tests-suggest-hand-movements-can-reveal-writing-outside-a-video-frame/)

<a id="skalski-meghan-markle"></a>
## Archival 2019 footage (Meghan Markle)

- **Author:** Piotr Skalski (@skalskip92) (Dec 14)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://x.com/skalskip92/status/2132499277264105716](https://x.com/skalskip92/status/2132499277264105716)
- **Given:** 2019 video clip of Meghan Markle writing.
- **Hidden:** Written note on paper.
- **Reported result:** Produced a plausible condolence text.
- **Caveats:** Never verified against real text; subject did not consent.

<a id="ice-stick-figure"></a>
## Stick-figure doodle (self-scored 90/100)

- **Author:** Ice Universe (@UniverseIce) (Dec 13)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://x.com/UniverseIce/status/2132086979034767730](https://x.com/UniverseIce/status/2132086979034767730)
- **Given:** Hand and upper pencil barrel.
- **Hidden:** Pencil tip and sketch.
- **Reported result:** Recovered head, eyes, nose, smile, body, and ears; missed eyebrows and hair.
- **Caveats:** 90/100 score is self-reported.

<a id="nfs360-abcd"></a>
## A, B, C, or D across three input modes

- **Author:** NFS360 (Dec 13)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.bilibili.com/video/BV1ScCyzaEKE/](https://www.bilibili.com/video/BV1ScCyzaEKE/)
- **Given:** Ten handwritten letters split into audio-only, muted video, and both.
- **Hidden:** Pen tip and paper.
- **Reported result:** Reported 10/10 in every mode, taking first answer from fresh chats.
- **Caveats:** Closed 4-letter choice set, one writer, one round.

<a id="maosan-9-chars"></a>
## Nine Chinese characters, 6 of 9 right

- **Author:** 毛三说 (Dec 2026)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://zhuanlan.zhihu.com/p/2116216345616504767](https://zhuanlan.zhihu.com/p/2116216345616504767)
- **Given:** 34-second video with fist covering pen tip; no choices or length hint.
- **Hidden:** Pen tip and written question 「你能给人拍宣传片吗」.
- **Reported result:** Guessed 「你能给人物写传记吗」: 6/9 characters matched by position, changing the meaning.
- **Caveats:** Semantic priors filled missing strokes with a different noun.

<a id="yicai-31min"></a>
## Journalist test: "第一财经" in 31 minutes

- **Author:** 刘晓洁 (Yicai) (Dec 16)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.yicai.com/news/103484142.html](https://www.yicai.com/news/103484142.html)
- **Given:** 10s clip (299 frames) with upper pen shaft and sound; highest reasoning.
- **Hidden:** Pen tip and paper.
- **Reported result:** Reconstructed the path and got all 4 Chinese characters in 31 minutes.
- **Caveats:** Notes accuracy drops sharply when recorded in noisy rooms.
- **Links & follow-ups:** [SecRSS](https://www.secrss.com/articles/96620)

<a id="appso-poem-vs-cursive"></a>
## 36Kr test: Tang poem hit, English cursive miss

- **Author:** APPSO / 36Kr (Dec 2026)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.kocpc.com.tw/archives/707409](https://www.kocpc.com.tw/archives/707409)
- **Given:** Pen shaft + audio; "known to be Chinese" hint for the poem.
- **Hidden:** Pen tip and written lines.
- **Reported result:** Got famous poem 「桃花潭水深千尺」 in ~10m; missed first half of cursive "Stay weird, be different".
- **Caveats:** Relied on famous poem prior and water-radical friction alignment.

<a id="dycsrl-cross-model"></a>
## Messy Chinese: Astra vs. Gemini & Qwen4 35B

- **Author:** dycsrl (Dec 13)
- **Models:** GPT-6.3 Astra, Gemini, Qwen4 35B
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.bilibili.com/video/BV1r5CyzXEH4/](https://www.bilibili.com/video/BV1r5CyzXEH4/)
- **Given:** Out-of-frame messy handwriting (「我爱中国」).
- **Hidden:** Pen tip and characters.
- **Reported result:** Astra took 1.5h at max reasoning just for line 1; Gemini replicated it; local Qwen4 35B missed 1 char.
- **Caveats:** Argues viral clips overstate Astra's unique video edge.

<a id="caicai-tvbs-qiji-misses"></a>
## Three full misses: 蔡蔡TV, TVBS, and 七际_Sun

- **Author:** 蔡蔡TV / TVBS / 七际_Sun (Dec 13–14)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://news.tvbs.com.tw/life/4065744](https://news.tvbs.com.tw/life/4065744)
- **Given:** Out-of-frame Chinese and English handwriting clips.
- **Hidden:** Written words (e.g., "We are TVBS").
- **Reported result:** TVBS got "I LOVE YOU" after ~4m; 蔡蔡TV missed all 4 chars; 七际_Sun also missed.
- **Caveats:** Shows failure rates on unscripted replications.
- **Links & follow-ups:** [蔡蔡TV](https://www.bilibili.com/video/BV1mcCyzaEy8/) · [七际_Sun](https://www.bilibili.com/video/BV1cQCQzrEsD/)

<a id="wangbooth-chinese"></a>
## Chinese characters from barrel and sound

- **Author:** WangBooth (@_wangbooth) (Dec 12)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://x.com/_wangbooth/status/2131750398017012027](https://x.com/_wangbooth/status/2131750398017012027)
- **Given:** Pen barrel trajectory and scratch audio.
- **Hidden:** Pen tip and paper.
- **Reported result:** Reportedly reproduced a few written Chinese characters.
- **Caveats:** Single self-reported clip.

<a id="buhanxi-do-not-study-hard"></a>
## "Do not study hard" below frame

- **Author:** 卜寒兮 (Dec 2026)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.zhihu.com/question/2115698343007593278/answer/2115961480625628257](https://www.zhihu.com/question/2115698343007593278/answer/2115961480625628257)
- **Given:** Partial pen barrel above frame edge with sound.
- **Hidden:** Pen tip and writing below frame.
- **Reported result:** Reportedly matched "Do not study hard" in Codex.
- **Caveats:** Single report.

<a id="yuumi-nanchang"></a>
## "南昌大学" in 12 minutes

- **Author:** Yuumi (Dec 13)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://c.m.163.com/news/a/LE9L1P2600097U7T.html](https://c.m.163.com/news/a/LE9L1P2600097U7T.html)
- **Given:** 10.4s vertical Douyin clip with upper pen and scratch audio.
- **Hidden:** Pen tip and paper.
- **Reported result:** Output "南昌大学" (4/4) in 12m19s using Codex.
- **Caveats:** Single demo covered in secondary tech press.
- **Links & follow-ups:** [C114](https://www.c114.net.cn/industry/159136.html)

<a id="xiangcao-audio-poem"></a>
## Audio-only handwriting: seven-character quatrain

- **Author:** 香草豐川祥 (Dec 14)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.bilibili.com/video/BV1hQCXz8ENS/](https://www.bilibili.com/video/BV1hQCXz8ENS/)
- **Given:** 44s pen-scratch audio + hints ("Simplified Chinese", "seven-character quatrain").
- **Hidden:** All video and text.
- **Reported result:** Named the entire classical poem on first answer.
- **Caveats:** Famous poem + explicit genre constraint.

<a id="shidaduizhang-audio-writing"></a>
## Audio-only handwriting (no video)

- **Author:** 史大队长 (Dec 14)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.bilibili.com/video/BV1gqUFzZEdF/](https://www.bilibili.com/video/BV1gqUFzZEdF/)
- **Given:** Writing audio alone.
- **Hidden:** All video and text.
- **Reported result:** Reportedly inferred the written text from audio.
- **Caveats:** Single clip.

<a id="skyxiaoyu-pen"></a>
## 25-second pen-motion clip

- **Author:** Sky小羽 (Dec 14)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.bilibili.com/video/BV1ftCUz8E6n/](https://www.bilibili.com/video/BV1ftCUz8E6n/)
- **Given:** 25s video of pen shaft and hand.
- **Hidden:** Pen tip and paper.
- **Reported result:** Reported hit; widely viewed Chinese replication.
- **Caveats:** Single clip.

<a id="fusheng-complex-word"></a>
## Complex English word test

- **Author:** 傅盛 (Dec 14)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.bilibili.com/video/BV1vrCDzbEjd/](https://www.bilibili.com/video/BV1vrCDzbEjd/)
- **Given:** Pen shaft and writing audio.
- **Hidden:** Pen tip and paper.
- **Reported result:** Reported hit on a longer English word.
- **Caveats:** Single clip.

<a id="chaoxia-9-letters"></a>
## 19s clip, 27m analysis, 9 letters

- **Author:** 超侠NuCris (Dec 13)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.bilibili.com/video/BV153C1zyEDR/](https://www.bilibili.com/video/BV153C1zyEDR/)
- **Given:** 19s pen-shaft video.
- **Hidden:** Pen tip and paper.
- **Reported result:** Reconstructed 9 English letters after ~27 minutes.
- **Caveats:** Single clip.

<a id="hhr-13-chars"></a>
## 13 Chinese characters with length hint

- **Author:** HHR小胡 (Dec 14)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.bilibili.com/video/BV1RZCSzZE4E/](https://www.bilibili.com/video/BV1RZCSzZE4E/)
- **Given:** Pen shaft + audio + exact character count (13).
- **Hidden:** Pen tip and paper.
- **Reported result:** Got all 13 characters; warns familiar phrases are much easier than random text.
- **Caveats:** Author notes language priors help heavily.

<a id="huaju-6-chars"></a>
## 6 Chinese characters out of frame

- **Author:** 一个话剧爱好者 (Dec 13)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.bilibili.com/video/BV1BHCkzgEPy/](https://www.bilibili.com/video/BV1BHCkzgEPy/)
- **Given:** Pen shaft and audio.
- **Hidden:** 6 written characters.
- **Reported result:** Got 6/6 characters.
- **Caveats:** Single clip.

<a id="tripfz-6min"></a>
## 6-minute pen-sound inference

- **Author:** TRIPFZ (Dec 13)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.bilibili.com/video/BV1aqC2z1EbC/](https://www.bilibili.com/video/BV1aqC2z1EbC/)
- **Given:** Writing audio and pen clip.
- **Hidden:** Paper and written text.
- **Reported result:** Guessed written words in ~6 minutes.
- **Caveats:** Single clip.

<a id="huanle-tracking-adjust"></a>
## Pen-motion test noting context & anchor tweaks

- **Author:** 欢乐时光就要来啦 (Dec 13)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.bilibili.com/video/BV1UNC2zqE7H/](https://www.bilibili.com/video/BV1UNC2zqE7H/)
- **Given:** Pen shaft and audio.
- **Hidden:** Pen tip and paper.
- **Reported result:** Recovered text, noting Astra adjusted tracking points when off and relied on context.
- **Caveats:** Creator notes it would likely fail on unrelated random text.

<a id="caoyifan-8s"></a>
## 8-second English pen-shaft clip

- **Author:** 曹一凡同学 (Dec 13)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.bilibili.com/video/BV15DCCzgEzA/](https://www.bilibili.com/video/BV15DCCzgEzA/)
- **Given:** 8s clip showing partial pen barrel and scratch sound.
- **Hidden:** Paper, pen tip, and English sentence.
- **Reported result:** Reconstructed the English sentence.
- **Caveats:** Single clip.

<a id="muma-child-13m"></a>
## Child's handwriting from pen-cap trajectory (13m)

- **Author:** 木妈 (Dec 2026)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.xiaohongshu.com/explore/6b2002d6000000000901985d](https://www.xiaohongshu.com/explore/6b2002d6000000000901985d)
- **Given:** Video of child writing with only pen cap and scratch audio visible.
- **Hidden:** Pen tip and paper.
- **Reported result:** Took 13 minutes to infer the written text.
- **Caveats:** Cited via SMZDM.
- **Links & follow-ups:** [SMZDM](https://post.m.smzdm.com/p/ae6o6053/)

<a id="xhs-barrel-stripes"></a>
## Pen-barrel stripe anchor leak

- **Author:** Xiaohongshu creator (Dec 2026)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.xiaohongshu.com/explore/6b215172000000001402385b](https://www.xiaohongshu.com/explore/6b215172000000001402385b)
- **Given:** Hand covering pen tip, with two black stripes on the barrel visible.
- **Hidden:** Pen tip and paper.
- **Reported result:** Creator realized afterward the two black stripes acted as visual tracking anchors.
- **Caveats:** Shows how small visual cues leak pen kinematics.
- **Links & follow-ups:** [SMZDM](https://post.m.smzdm.com/p/a4q68x77/)

<a id="idigger-v2ex-opus"></a>
## V2EX user note: Opus 5.5 vs. Astra

- **Author:** idigger (Dec 14)
- **Models:** Claude Opus 5.5, GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.v2ex.com/t/1264589](https://www.v2ex.com/t/1264589)
- **Given:** Self-tested pen-tip inference prompt.
- **Hidden:** Pen tip and written text.
- **Reported result:** Reported Claude Opus 5.5 succeeded while GPT-6.3 Astra failed.
- **Caveats:** Forum comment with no clip or prompt log attached.

<a id="floydbishop-186-frames"></a>
## Out-of-frame handwriting via 186-frame tracking code

- **Author:** Floyd Bishop (@floydbishop) (Dec 16)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes, with code or tools](../README.md#model-loop). After zero-shot prompting failed, Astra wrote frame-tracking code for this clip.
- **Original link:** [https://www.youtube.com/watch?v=TuoWDKsftJk](https://www.youtube.com/watch?v=TuoWDKsftJk)
- **Given:** 6.2s video (186 frames) of hand and pen (pen cap, fingernail, knuckle) plus faint pen taps.
- **Hidden:** Paper and written ink.
- **Reported result:** Zero-shot visual prompting failed; after prompting Astra to write custom frame-tracking code, it reconstructed "TESTING".
- **Caveats:** Single short uppercase word (n=1); required explicit code-execution prompting after zero-shot failure.

<a id="studeas-dex-writing"></a>
## Dex-Writing: pen motion to MuJoCo hand replay

- **Author:** Studeas (GitHub) (Dec 13)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [No](../README.md#model-loop). Open-source CLI that runs locally with no API key; built with Astra 6.3.
- **Original link:** [https://github.com/Studeas/Dex-Writing](https://github.com/Studeas/Dex-Writing)
- **Given:** Phone video of hand and upper pen motion with sound.
- **Hidden:** Pen tip and ink trajectory.
- **Reported result:** Open-source CLI + MuJoCo simulation built with Astra 6.3 that replays inferred strokes (42s demo).
- **Caveats:** Single demo prototype; README recommends steady camera and visible finished writing for user clips; no accuracy benchmark.

<a id="verge-hart-handwriting"></a>
## The Verge retest: handwriting only at high effort

- **Author:** Robert Hart (The Verge) (Dec 17)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.theverge.com/ai-artificial-intelligence/1058449/openai-gpt-astra-surveillance-machine](https://www.theverge.com/ai-artificial-intelligence/1058449/openai-gpt-astra-surveillance-machine)
- **Given:** His own video writing short sentences, with the notepad out of view.
- **Hidden:** The written sentences.
- **Reported result:** Reproduced his short sentences word for word on multiple occasions at high reasoning effort or above. At medium effort the same video did not come close.
- **Caveats:** Short sentences; no trial counts published.
- **Links & follow-ups:** [Unite.AI summary](https://www.unite.ai/gpt-6-3-astra-reconstructs-unseen-writing-in-mixed-privacy-tests/) · [AI Weekly](https://aiweekly.co/alerts/openais-gpt-63-astra-viral-surveillance-clips-mostly-hype)
