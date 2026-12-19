# Typing

[← README](../README.md) · [中文](../README.zh-CN.md) · [JSON](../data/cases.json) · [All References](references.md)

> **What is hidden:** Keyboard or screen  
> **Summary:** Needs key audio plus language priors; collapses on random characters or unfamiliar keyboards. One streamer's visible typing became training data for the hidden part.

<!-- watch:start (written by scripts/build_showcase.py) -->

<p align="center"><a href="#thereal4982-typing"><img src="../assets/demos/thereal4982-typing.gif" width="640" alt="Illustration. Hands type with the keyboard out of frame while the key sound is recorded. The model gets a sentence right and random letters wrong."></a></p>
<p align="center"><sub>An illustration of <a href="#thereal4982-typing">Phone video of typing, keyboard out of frame</a>, drawn for this list. Not the original footage.</sub></p>

<!-- watch:end -->

## Index

| Case | Author | Date | Source |
|---|---|---|---|
| [Phone video of typing, keyboard out of frame](#thereal4982-typing) | u/TheReal4982 | Dec 12 | [Original](https://www.reddit.com/r/OpenAI/comments/1yj4jm9/) |
| [Typing audio only, Chinese text](#op7418-typing-audio) | 歸藏 (@op7418) | Dec 13 | [Original](https://x.com/op7418/status/2132000510773432730) |
| [23s public WAV: Astra vs. GLM 5.4 Max](#menzi11-public-wav) | menzi11 / Zhihu | Dec 2026 | [Original](https://github.com/menzi11/my-keyboard-snitched) |
| [Astra vs. Claude on a typed poem](#andsomer-astra-vs-claude) | AndsomeR | Dec 15 | [Original](https://linux.do/t/topic/3362295) |
| [Mechanical keyboard audio & guardrail bypass](#linan-guardrail-bypass) | 李楠 / @第欧根尼 | Dec 16 | [Original](https://www.ithome.com/1/043/143.htm) |
| [48s phone keyboard audio with Backspace edits](#ajiang-backspace-audio) | 程序员阿江-Relakkes | Dec 16 | [Original](https://www.bilibili.com/video/BV1juUGzvEvh/) |
| [Hinted vs. unhinted typing sentences](#qimaomao-hinted-sentences) | 琪猫猫来了全秒了 | Dec 14 | [Original](https://www.bilibili.com/video/BV19pCQzhE14/) |
| [Open-source acoustic decoder distilled from Astra](#rocketeee-decoder) | rocketeee | Dec 2026 | [Original](https://github.com/rocketeee/acoustic-keystroke-decoder) |
| [Typing video in Persistent mode](#zhang-baoqing-persistent) | 鸡毛哥 (@zhang_baoqing) | Dec 13 | [Original](https://x.com/zhang_baoqing/status/2132043418088206589) |
| [Classical poem from key sounds](#pobi-classical-poem) | 破壁人5th | Dec 13 | [Original](https://www.bilibili.com/video/BV1FnC2ztE2V/) |
| [Typed Chinese poetry across poems](#majuan-poetry-swap) | 马娟 / linux.do | Dec 2026 | [Original](https://linux.do/t/topic/3365373) |
| [Pure-audio typing with alphabet layout hint](#reddit-azerty-hint-audio) | Reddit user (r/ChatGPT) | Dec 2026 | [Original](https://www.reddit.com/r/ChatGPT/comments/1yjy2cj/63_astra_is_able_to_recognize_my_typing_via_pure/) |
| [Typing inferred from keyboard video clip](#coolish-typing-video) | @coolish | Dec 14 | [Original](https://x.com/coolish/status/2132492456851829048) |
| [Air-typing on an "invisible phone" (53 thumb taps)](#thunderbeanage-invisible-phone) | u/ThunderBeanage | Dec 16 | [Original](https://www.reddit.com/r/singularity/comments/1ymltj4/astra_can_read_typing_on_an_invisible_phone/) |
| [Finger typing on bare surface without keyboard](#localghost-air-typing) | @localghost / u/WaqarKhanHD | Dec 16 | [Original](https://x.com/localghost/status/2133295916090261980) |
| [Streamer types in Notepad, clears the screen halfway](#ttolsam-chzzk-notepad) | 똘삼 (Chzzk streamer) | Dec 17 | [Original](https://www.ajunews.com/view/20261218145252090) |

<a id="thereal4982-typing"></a>
## Phone video of typing, keyboard out of frame

- **Author:** u/TheReal4982 (Dec 12)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.reddit.com/r/OpenAI/comments/1yj4jm9/](https://www.reddit.com/r/OpenAI/comments/1yj4jm9/)
- **Given:** Phone video of hands typing with keystroke sound.
- **Hidden:** Keyboard and monitor.
- **Reported result:** Recovered several English words and withheld a mock password; failed mostly on random characters.
- **Caveats:** What the Fact rated "simply from video" misleading; leaned on audio and prior keyboard clips.
- **Links & follow-ups:** [X repost 1](https://x.com/1Umairshaikh/status/2131804016153878874) · [X repost 2](https://x.com/TrungTPhan/status/2131925071069663676) · [What the Fact](https://whatthefact.app/fact-checks/2026-12-13-gpt-6-3-astra-reads-keystrokes-from-phone-video-of-hands) · [Pasquale Pillitteri](https://pasqualepillitteri.it/en/news/42305/gpt-6-3-astra-keystrokes-from-video-test)

<a id="op7418-typing-audio"></a>
## Typing audio only, Chinese text

- **Author:** 歸藏 (@op7418) (Dec 13)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://x.com/op7418/status/2132000510773432730](https://x.com/op7418/status/2132000510773432730)
- **Given:** Typing audio recording alone.
- **Hidden:** Keyboard, hands, and text.
- **Reported result:** Author got a match; two friends failed on the same file until given his prompt (then got partial text).
- **Caveats:** Gemini log audit found no local-file cheating.
- **Links & follow-ups:** [Friends failed](https://x.com/op7418/status/2132026916198871121) · [Log check](https://x.com/op7418/status/2132044620922278186) · [With prompt](https://x.com/op7418/status/2132057296339616066)

<a id="menzi11-public-wav"></a>
## 23s public WAV: Astra vs. GLM 5.4 Max

- **Author:** menzi11 / Zhihu (Dec 2026)
- **Models:** GPT-6.3 Astra, GLM 5.4 Max, DeepSeek
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://github.com/menzi11/my-keyboard-snitched](https://github.com/menzi11/my-keyboard-snitched)
- **Given:** 23s public WAV recording and prompt.
- **Hidden:** Typed text.
- **Reported result:** Astra named the classical poem; GLM 5.4 Max missed after 47m; Ultra missed char count on non-poem audio.
- **Caveats:** DeepSeek cited online posts (not blind); open repo lets anyone retest.
- **Links & follow-ups:** [Zhihu thread](https://www.zhihu.com/question/2115855807636160853) · [Poem vs GLM](https://www.zhihu.com/question/2115855807636160853/answer/2116114462168069257) · [Non-poem miss](https://www.zhihu.com/question/2115855807636160853/answer/2116341137623495608)

<a id="andsomer-astra-vs-claude"></a>
## Astra vs. Claude on a typed poem

- **Author:** AndsomeR (Dec 15)
- **Models:** GPT-6.3 Astra, Claude
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://linux.do/t/topic/3362295](https://linux.do/t/topic/3362295)
- **Given:** Keyboard typing recording with same prompt.
- **Hidden:** Typed poem.
- **Reported result:** Hit for Astra, miss for Claude.
- **Caveats:** Claude version and trial count undisclosed; classical poem prior.
- **Links & follow-ups:** [Bilibili](https://www.bilibili.com/video/BV1w5UFzCE8x/)

<a id="linan-guardrail-bypass"></a>
## Mechanical keyboard audio & guardrail bypass

- **Author:** 李楠 / @第欧根尼 (Dec 16)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.ithome.com/1/043/143.htm](https://www.ithome.com/1/043/143.htm)
- **Given:** Mechanical keyboard audio recording.
- **Hidden:** Typed Chinese sentences.
- **Reported result:** Missed 2 chars ("今天") in sentence 1; explaining the attack triggered refusal, but ~6m coaxing bypassed it.
- **Caveats:** Bypass details reported via SMZDM.
- **Links & follow-ups:** [SMZDM](https://post.m.smzdm.com/p/arzlk3dz/)

<a id="ajiang-backspace-audio"></a>
## 48s phone keyboard audio with Backspace edits

- **Author:** 程序员阿江-Relakkes (Dec 16)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.bilibili.com/video/BV1juUGzvEvh/](https://www.bilibili.com/video/BV1juUGzvEvh/)
- **Given:** 48s phone typing audio; only "!!!" left on screen at end.
- **Hidden:** Typed and deleted lines.
- **Reported result:** Detected two rounds of Backspace deletions; punctuation and casing had errors.
- **Caveats:** Single video.

<a id="qimaomao-hinted-sentences"></a>
## Hinted vs. unhinted typing sentences

- **Author:** 琪猫猫来了全秒了 (Dec 14)
- **Models:** GPT-6.3 Astra Max
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.bilibili.com/video/BV19pCQzhE14/](https://www.bilibili.com/video/BV19pCQzhE14/)
- **Given:** Keyboard audio; hints provided on first two sentences.
- **Hidden:** Typed text.
- **Reported result:** Creator notes hints drove first two hits and suspects sentence 3 leaned on session context.
- **Caveats:** Shows how multi-turn prompts inflate accuracy.

<a id="rocketeee-decoder"></a>
## Open-source acoustic decoder distilled from Astra

- **Author:** rocketeee (Dec 2026)
- **Models:** DSP + LM skill
- **Model in the loop:** [No](../README.md#model-loop). The signal-processing scripts run locally; whichever AI coding agent loads the skill does the final text step, so it no longer needs Astra but still needs a language model.
- **Original link:** [https://github.com/rocketeee/acoustic-keystroke-decoder](https://github.com/rocketeee/acoustic-keystroke-decoder)
- **Given:** 106-key Chinese Pinyin WAV + 76-key blind trap WAV.
- **Hidden:** Typed Pinyin & Chinese sentences.
- **Reported result:** 84.7% strict Top-1 (93.9% Top-3) on 106-key raw transients vs. 40.8% Log-Mel; 86.1% Top-1 & 100% text on 76-key blind trap.
- **Caveats:** Reproducible code & waveforms published in GitHub repo.

<a id="zhang-baoqing-persistent"></a>
## Typing video in Persistent mode

- **Author:** 鸡毛哥 (@zhang_baoqing) (Dec 13)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://x.com/zhang_baoqing/status/2132043418088206589](https://x.com/zhang_baoqing/status/2132043418088206589)
- **Given:** Typing video with audio.
- **Hidden:** Typed text.
- **Reported result:** Reported original text recovered.
- **Caveats:** Single clip.

<a id="pobi-classical-poem"></a>
## Classical poem from key sounds

- **Author:** 破壁人5th (Dec 13)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.bilibili.com/video/BV1FnC2ztE2V/](https://www.bilibili.com/video/BV1FnC2ztE2V/)
- **Given:** Keyboard sound recording.
- **Hidden:** Poem text.
- **Reported result:** Named the poem being typed.
- **Caveats:** Famous poem is a narrow target vs. random text.

<a id="majuan-poetry-swap"></a>
## Typed Chinese poetry across poems

- **Author:** 马娟 / linux.do (Dec 2026)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://linux.do/t/topic/3365373](https://linux.do/t/topic/3365373)
- **Given:** Keyboard audio of typing a poem.
- **Hidden:** Poem title and text.
- **Reported result:** Hit Quiet Night Thought; reader reported Calming the Waves misidentified as Water Melody.
- **Caveats:** Reader reply did not name the model.
- **Links & follow-ups:** [Reader miss](https://linux.do/t/topic/3365373/9)

<a id="reddit-azerty-hint-audio"></a>
## Pure-audio typing with alphabet layout hint

- **Author:** Reddit user (r/ChatGPT) (Dec 2026)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.reddit.com/r/ChatGPT/comments/1yjy2cj/63_astra_is_able_to_recognize_my_typing_via_pure/](https://www.reddit.com/r/ChatGPT/comments/1yjy2cj/63_astra_is_able_to_recognize_my_typing_via_pure/)
- **Given:** Pure keystroke audio plus a reference audio file of typing the alphabet (AZERTY/AZER layout).
- **Hidden:** Video, keyboard, and screen.
- **Reported result:** Reconstructed typed words and proverbs from the audio spectrum and layout hint, and flagged a typo.
- **Caveats:** Requires a user-supplied calibration/alphabet hint recording and strong proverb priors; no blind random-string trial counts. Exact Reddit handle unobserved (403).

<a id="coolish-typing-video"></a>
## Typing inferred from keyboard video clip

- **Author:** @coolish (Dec 14)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://x.com/coolish/status/2132492456851829048](https://x.com/coolish/status/2132492456851829048)
- **Given:** Video clip of a user typing on a keyboard.
- **Hidden:** Typed output and screen.
- **Reported result:** Viral quote-tweet ("奇点已来，隐私已死", 2.1M views) claiming GPT-6.3 Astra inferred typed text from the clip.
- **Caveats:** Single viral clip with no trial counts, prompt details, or audio-ablation documentation.
- **Links & follow-ups:** [Quoted clip](https://x.com/coolish/status/2132485375662928327)

<a id="thunderbeanage-invisible-phone"></a>
## Air-typing on an "invisible phone" (53 thumb taps)

- **Author:** u/ThunderBeanage (Dec 16)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.reddit.com/r/singularity/comments/1ymltj4/astra_can_read_typing_on_an_invisible_phone/](https://www.reddit.com/r/singularity/comments/1ymltj4/astra_can_read_typing_on_an_invisible_phone/)
- **Given:** Raw phone video of thumbs air-typing 53 taps with no physical phone or keyboard visible.
- **Hidden:** Target text (no physical screen).
- **Reported result:** Determined the exact typed text in 11 minutes (1 clip).
- **Caveats:** Posted clip is a separate visualization overlay; author noted reading spelling off a screen while air-typing; 11m offline run with unclear dictionary-prior reliance.

<a id="localghost-air-typing"></a>
## Finger typing on bare surface without keyboard

- **Author:** @localghost / u/WaqarKhanHD (Dec 16)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://x.com/localghost/status/2133295916090261980](https://x.com/localghost/status/2133295916090261980)
- **Given:** Video of hands/fingers typing on a bare surface with no physical keyboard or screen.
- **Hidden:** Intended typed text.
- **Reported result:** Claimed Astra 6.3 inferred what the user was trying to type (single clip, no trial counts).
- **Caveats:** Top-voted Reddit skepticism (u/slacy) noted the video looks like a polished Final Cut Pro mock without showing the actual inference process.
- **Links & follow-ups:** [Reddit discussion](https://www.reddit.com/r/singularity/comments/1ymk9fl/astra_63_can_understand_what_youre_trying_to_type/)

<a id="ttolsam-chzzk-notepad"></a>
## Streamer types in Notepad, clears the screen halfway

- **Author:** 똘삼 (Chzzk streamer) (Dec 17)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes, with code or tools](../README.md#model-loop). Astra trained a keystroke classifier on the visible first part.
- **Original link:** [https://www.ajunews.com/view/20261218145252090](https://www.ajunews.com/view/20261218145252090)
- **Given:** Live-stream video of typing sentences into Notepad: the first part with the text on screen, the rest with the screen cleared. Told to use no other information.
- **Hidden:** The text typed after the screen was cleared.
- **Reported result:** Trained a classifier on 223 keystrokes from the visible part. Its 5-fold cross-validation, with keystroke timing known: top-1 78.0%, top-3 88.8%, top-5 91.5%. The recovered text was nearly identical to what was typed.
- **Caveats:** The accuracy figures are the model's own check on the visible part; it warned the hidden part may score lower. Reported by Ajunews; the stream recording was not found.
