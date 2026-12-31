# Pixelation and obscured text

[← README](../README.md) · [中文](../README.zh-CN.md) · [JSON](../data/cases.json) · [All References](references.md)

> **What is hidden:** Mosaic-blurred text and digits  
> **Summary:** Re-pixelates font candidates to brute-force short numbers or public text; fails on cold chats or small blocks, and a solid black box held.

<!-- watch:start (written by scripts/build_showcase.py) -->

<p align="center"><a href="#coolfan-v2ex-mosaic"><img src="../assets/demos/coolfan-v2ex-mosaic.gif" width="640" alt="Illustration. A four-digit number hidden under a mosaic, next to one clear digit in the same font. The model pixelates every number from 0000 up and compares until one matches: 7392."></a></p>
<p align="center"><sub>An illustration of <a href="#coolfan-v2ex-mosaic">4-digit mosaic reversed in 3 minutes</a>, drawn for this list. Not the original footage.</sub></p>

<!-- watch:end -->

## Index

| Case | Author | Date | Source |
|---|---|---|---|
| [4-digit mosaic reversed in 3 minutes](#coolfan-v2ex-mosaic) | coolfan (V2EX) | Dec 15 | [Original](https://www.v2ex.com/t/1264816) |
| [WeChat mosaic: 400k brute-force vs. cold chats](#shougongchuan-wechat-400k) | 手工川 | Dec 16 | [Original](https://www.theblockbeats.info/flash/383098) |
| [Public ad copy vs. tiny gray blocks](#xiaoyu-ad-vs-gray) | 小雨AI验货局 | Dec 15 | [Original](https://www.bilibili.com/video/BV1NTUuzgEcF/) |
| [Pixelated WeChat chat: missed 7 of 30 lines](#ajiang-wechat-30-lines) | 程序员阿江-Relakkes | Dec 16 | [Original](https://www.bilibili.com/video/BV1juUGzvEvh/) |
| [Four redaction styles; the solid black box held](#yupi-four-redactions) | 程序员鱼皮 (codefather.cn) | Dec 17 | [Original](https://ai.codefather.cn/resource/learn/2133537704267296770) |
| [Mosaicked chat screenshot: 3 failures, then 22 minutes](#yicai-chat-mosaic) | Yicai (第一财经) reporter | Dec 18 | [Original](https://news.qq.com/rain/a/20261218A092RR00) |
| [Eight digits under 10-pixel blocks](#maxintel-pixel-pin) | Ned Walsch (Max Intel) | Dec 17 | [Original](https://maxintel.org/astra-viral-osint-demos-tested-2026.html) |

<a id="coolfan-v2ex-mosaic"></a>
## 4-digit mosaic reversed in 3 minutes

- **Author:** coolfan (V2EX) (Dec 15)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes, with code or tools](../README.md#model-loop). Brute-forced it: pixelated every number from 0000 to 9999 and compared the blocks, calibrated on the unblurred 4.
- **Original link:** [https://www.v2ex.com/t/1264816](https://www.v2ex.com/t/1264816)
- **Given:** Mosaic screenshot + unblurred digit "4" in the same font.
- **Hidden:** 4-digit number.
- **Reported result:** Matched candidate digits in ~3m; commenter Haku replicated it (0000–9999 across 10 fonts vs. 44 blocks).
- **Caveats:** Small 10,000-number search space with font calibration anchor.

<a id="shougongchuan-wechat-400k"></a>
## WeChat mosaic: 400k brute-force vs. cold chats

- **Author:** 手工川 (Dec 16)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes, with code or tools](../README.md#model-loop). Enumerated about 400,000 candidate strings and compared them with the mosaic.
- **Original link:** [https://www.theblockbeats.info/flash/383098](https://www.theblockbeats.info/flash/383098)
- **Given:** Pixelated WeChat screenshots (5 common msgs, then 3 obscure msgs).
- **Hidden:** Original chat text.
- **Reported result:** Enumerated ~400k strings (<30m) to recover 「合同金额是 1000 万」; on 3 cold msgs (>40m), missed name, missed 1/3 tickers, gave up on 3rd.
- **Caveats:** Fails when phrases are obscure or mosaic blocks merge.
- **Links & follow-ups:** [linux.do follow-up](https://linux.do/t/topic/3370062)

<a id="xiaoyu-ad-vs-gray"></a>
## Public ad copy vs. tiny gray blocks

- **Author:** 小雨AI验货局 (Dec 15)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.bilibili.com/video/BV1NTUuzgEcF/](https://www.bilibili.com/video/BV1NTUuzgEcF/)
- **Given:** Two pixelated images (small gray bar; X Premium promo with 「免」 visible).
- **Hidden:** Blurred text.
- **Reported result:** Refused the gray strip; took 6m56s to calibrate size from 「免」 and match all 24 chars of public promo copy.
- **Caveats:** Public ad text gives strong language prior.

<a id="ajiang-wechat-30-lines"></a>
## Pixelated WeChat chat: missed 7 of 30 lines

- **Author:** 程序员阿江-Relakkes (Dec 16)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.bilibili.com/video/BV1juUGzvEvh/](https://www.bilibili.com/video/BV1juUGzvEvh/)
- **Given:** Pixelated 30-line WeChat screenshot.
- **Hidden:** Chat contents.
- **Reported result:** Guessed project name VibeBar with minor word swaps, but missed 7 of 30 lines.
- **Caveats:** Shows error rate on dense multi-line screenshots.

<a id="yupi-four-redactions"></a>
## Four redaction styles; the solid black box held

- **Author:** 程序员鱼皮 (codefather.cn) (Dec 17)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes, with code or tools](../README.md#model-loop). Astra wrote a script that matched the blocks against more than 27,000 glyphs.
- **Original link:** [https://ai.codefather.cn/resource/learn/2133537704267296770](https://ai.codefather.cn/resource/learn/2133537704267296770)
- **Given:** One self-made image with four redactions: pixel mosaic, Gaussian blur, semi-transparent iPhone marker and a solid black box.
- **Hidden:** A bonus figure, a code and a temporary password under the masks.
- **Reported result:** In 6 min 42 s it recovered the text under the mosaic, the blur and the marker with no wrong character (it estimated a 7.5 px blur radius and 96.47% marker opacity). The solid black box gave nothing: about 20,000 pixels, all pure black. On a mosaicked meme it named the picture but not the caption.
- **Caveats:** One image the author made himself. He notes recovery fails when the original is not public and the mask is solid.

<a id="yicai-chat-mosaic"></a>
## Mosaicked chat screenshot: 3 failures, then 22 minutes

- **Author:** Yicai (第一财经) reporter (Dec 18)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://news.qq.com/rain/a/20261218A092RR00](https://news.qq.com/rain/a/20261218A092RR00)
- **Given:** Round 1: a chat screenshot with all text mosaicked. Round 2: a screenshot with only part mosaicked, so the readable words showed the font, size and spacing.
- **Hidden:** The chat messages.
- **Reported result:** Round 1 failed three times; it could only estimate the characters per bubble. Round 2 took about 22 minutes and essentially restored several messages. Back on round 1 in the same conversation, it then guessed four messages that largely matched, missing only the model name.
- **Caveats:** Success leaned on context from the readable text. The later round-1 guess came after round 2 in the same conversation.

<a id="maxintel-pixel-pin"></a>
## Eight digits under 10-pixel blocks

- **Author:** Ned Walsch (Max Intel) (Dec 17)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [No](../README.md#model-loop). The page also offers a browser redaction checker that works without Astra.
- **Original link:** [https://maxintel.org/astra-viral-osint-demos-tested-2026.html](https://maxintel.org/astra-viral-osint-demos-tested-2026.html)
- **Given:** A card PIN image pixelated in 10-pixel blocks.
- **Hidden:** The number 4815 1623.
- **Reported result:** Exact in 1 min 49 s, by rendering candidate numbers in the same font, pixelating them and keeping the closest.
- **Caveats:** A home-made image with a known font. The site's own free tool solved it in 3 s.
- **Links & follow-ups:** [Submission (#8)](https://github.com/sumleo/awesome-astra-side-channel/issues/8)
