# Pixelation and obscured text

[← README](../README.md) · [中文](../README.zh-CN.md) · [JSON](../data/cases.json) · [All References](references.md)

> **What is hidden:** Mosaic-blurred text and digits  
> **Summary:** Re-pixelates font candidates to brute-force short numbers or public text; fails on cold chats or small blocks.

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

<a id="coolfan-v2ex-mosaic"></a>
## 4-digit mosaic reversed in 3 minutes

- **Author:** coolfan (V2EX) (Dec 15)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes, with code](../README.md#model-loop). Matched candidate numbers from 0000–9999 against the mosaic, calibrated on the unblurred 4; a commenter replicated it.
- **Original link:** [https://www.v2ex.com/t/1264816](https://www.v2ex.com/t/1264816)
- **Given:** Mosaic screenshot + unblurred digit "4" in the same font.
- **Hidden:** 4-digit number.
- **Reported result:** Matched candidate digits in ~3m; commenter Haku replicated it (0000–9999 across 10 fonts vs. 44 blocks).
- **Caveats:** Small 10,000-number search space with font calibration anchor.

<a id="shougongchuan-wechat-400k"></a>
## WeChat mosaic: 400k brute-force vs. cold chats

- **Author:** 手工川 (Dec 16)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes, with code](../README.md#model-loop). Enumerated about 400,000 candidate strings and compared them with the mosaic.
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
- **Model in the loop:** [Yes, with code](../README.md#model-loop). Calibrated the block size from the visible 「免」, then matched the public promo copy.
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
