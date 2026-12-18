# Cards and hidden objects

[← README](../README.md) · [中文](../README.zh-CN.md) · [JSON](../data/cases.json) · [All References](references.md)

> **What is hidden:** Card faces and objects inside fists  
> **Summary:** Failed a card-cut test; the main Go-stone demo carried an entertainment-skit disclaimer.

<!-- watch:start (written by scripts/build_showcase.py) -->

<p align="center"><a href="#zimubang-cut-deck"><img src="../assets/demos/zimubang-cut-deck.gif" width="640" alt="Illustration. A deck in a known order is cut on camera. The model says the top card is the 8 of hearts, the 16th card. It was the 10 of spades, the 11th."></a></p>
<p align="center"><sub>An illustration of <a href="#zimubang-cut-deck">Cutting a deck of cards</a>, drawn for this list. Not the original footage.</sub></p>

<!-- watch:end -->

## Index

| Case | Author | Date | Source |
|---|---|---|---|
| [Cutting a deck of cards](#zimubang-cut-deck) | 字母榜 | Dec 2026 | [Original](https://www.zhihu.com/question/2079054472190469850/answer/2116322388166165958) |
| [23-round riffle shuffle tracking](#zheryouliao-23-shuffle) | 这儿有料 | Dec 15 | [Original](https://www.bilibili.com/video/BV1i5UAzgExr/) |
| [Go nigiri (stones inside closed fist)](#yike-go-nigiri) | 弈客万里行 | Dec 16 | [Original](https://www.bilibili.com/video/BV1o6UMzoEea/) |
| [Card shuffling and sequence tracking demo](#paradigma-card-shuffle) | Paradigma Education (@ParadigmaEdu) | Dec 15 | [Original](https://x.com/ParadigmaEdu/status/2132805792831299735) |
| [Riffle-shuffle card position via Codex + audio waveform](#alannnnc-codex-shuffle) | u/alannnnC | Dec 16 | [Original](https://www.reddit.com/r/ChatGPT/comments/1ymkkq1/i_gave_codex_a_25second_video_of_me_shuffling/) |

<a id="zimubang-cut-deck"></a>
## Cutting a deck of cards

- **Author:** 字母榜 (Dec 2026)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.zhihu.com/question/2079054472190469850/answer/2116322388166165958](https://www.zhihu.com/question/2079054472190469850/answer/2116322388166165958)
- **Given:** Starting deck order plus video of the cut.
- **Hidden:** Face of the top card after cut.
- **Reported result:** Guessed 8 of hearts (16th card) instead of 10 of spades (11th card).
- **Caveats:** Clean miss.
- **Links & follow-ups:** [36Kr](https://eu.36kr.com/zh/p/4113471639799298)

<a id="zheryouliao-23-shuffle"></a>
## 23-round riffle shuffle tracking

- **Author:** 这儿有料 (Dec 15)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.bilibili.com/video/BV1i5UAzgExr/](https://www.bilibili.com/video/BV1i5UAzgExr/)
- **Given:** Video of 23 shuffles without flipping cards face-up.
- **Hidden:** Card positions.
- **Reported result:** Claimed Astra tracked interleave order across 23 rounds.
- **Caveats:** Single unverified clip.

<a id="yike-go-nigiri"></a>
## Go nigiri (stones inside closed fist)

- **Author:** 弈客万里行 (Dec 16)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.bilibili.com/video/BV1o6UMzoEea/](https://www.bilibili.com/video/BV1o6UMzoEea/)
- **Given:** Video of fist holding Go stones.
- **Hidden:** Odd or even stone count inside fist.
- **Reported result:** Description explicitly states it is an entertainment skit, not a real test ("本片为趣味演绎,非产品实测").
- **Caveats:** Included so readers do not cite the clip as real evidence.

<a id="paradigma-card-shuffle"></a>
## Card shuffling and sequence tracking demo

- **Author:** Paradigma Education (@ParadigmaEdu) (Dec 15)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://x.com/ParadigmaEdu/status/2132805792831299735](https://x.com/ParadigmaEdu/status/2132805792831299735)
- **Given:** Initial view of all card faces plus video/audio of shuffling movements and card drops.
- **Hidden:** Card order and identity after shuffling.
- **Reported result:** Viral demo claiming AI tracked a truco deck shuffle by counting how many cards fell from each half via sound.
- **Caveats:** Author clarified it requires seeing all cards upfront (different cards sound identical); no trial counts or blind verification.
- **Links & follow-ups:** [Challenge](https://x.com/megagarra/status/2132575633012297998) · [Author note](https://x.com/ParadigmaEdu/status/2133221725663887837) · [Method limit](https://x.com/ParadigmaEdu/status/2133177629201375251)

<a id="alannnnc-codex-shuffle"></a>
## Riffle-shuffle card position via Codex + audio waveform

- **Author:** u/alannnnC (Dec 16)
- **Models:** GPT-6.3 Astra / Codex
- **Model in the loop:** [Yes, with code or tools](../README.md#model-loop). Codex wrote and ran FFmpeg and Python waveform scripts for this clip.
- **Original link:** [https://www.reddit.com/r/ChatGPT/comments/1ymkkq1/i_gave_codex_a_25second_video_of_me_shuffling/](https://www.reddit.com/r/ChatGPT/comments/1ymkkq1/i_gave_codex_a_25second_video_of_me_shuffling/)
- **Given:** 25s video + audio of inserting Queen of Clubs and riffle-shuffling, analyzed via FFmpeg + Python packet/waveform scripts.
- **Hidden:** Final position of the Queen of Clubs.
- **Reported result:** Predicted 45th from top / 8th from bottom (+/-2 cards) in ~11 minutes; exact hit on 1st try (1 trial).
- **Caveats:** Author explicitly noted 1 trial could involve luck and repeatability is untested; reveal was recorded separately and Codex session recreated for clarity.
