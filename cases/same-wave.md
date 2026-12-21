# Same wave, not side channels

[← README](../README.md) · [中文](../README.zh-CN.md) · [JSON](../data/cases.json) · [All References](references.md)

> **What is hidden:** Direct evidence visible (shredded strips or photos)  
> **Summary:** Shredded-page assembly works only when strips are spread flat; several geolocation clips are dramatized, and a key was rebuilt from photos of it.

<!-- watch:start (written by scripts/build_showcase.py) -->

<p align="center"><a href="https://x.com/thijs/status/2132926162313920640"><img src="https://pbs.twimg.com/amplify_video_thumb/2132926060530675712/img/Q39clM3Jto9eb0jT.jpg" width="640" alt="Cover of the original video: P-4 cross-cut shredded documents"></a></p>
<p align="center"><sub>▶ <a href="https://x.com/thijs/status/2132926162313920640">Watch the original on X</a> · 1:02 · <a href="#thijs-shredder">P-4 cross-cut shredded documents</a></sub></p>

<!-- watch:end -->

## Index

| Case | Author | Date | Source |
|---|---|---|---|
| [P-4 cross-cut shredded documents](#thijs-shredder) | thijs (@thijs) | Dec 15 | [Original](https://x.com/thijs/status/2132926162313920640) |
| [Shredded Sam Altman resume (41m, swapped columns)](#kazike-altman-resume) | 数字生命卡兹克 | Dec 16 | [Original](https://c.m.163.com/news/a/LE9L1P2600097U7T.html) |
| [16-strip homemade train ticket](#chasheng-16-strips) | 差生数码 | Dec 15 | [Original](https://www.youtube.com/watch?v=Vxv6zkmdtyc) |
| [Torn paper puzzle (Gemini 3)](#spacekangaroo-gemini-torn) | Space Kangaroo | Dec 2026 | [Original](https://www.youtube.com/watch?v=yyZWQ8q6l4M) |
| [Geolocating a Myanmar FPV drone clip](#asiaintel-myanmar-drone) | @Asia_Intel | Dec 12 | [Original](https://x.com/Asia_Intel/status/2131853420709793890) |
| [Four unpublished photos geolocated](#matiks-four-photos) | matiksのあい | Dec 15 | [Original](https://www.bilibili.com/video/BV1GTUKzkE3R/) |
| [Finland–Sweden ferry photo geolocation](#chaoyang-ferry-photo) | 朝阳不吐不快 | Dec 16 | [Original](https://www.bilibili.com/video/BV1EbmDzGEpE/) |
| [Dramatized geolocation & flight-ID clips](#dramatized-geo-disclaimers) | 并非吉米 / ChanticoC | Dec 15–16 | [Original](https://www.bilibili.com/video/BV1Z1UgzwERV/) |
| [Scrambled jigsaw puzzle ID and piece placement](#dazzaondmic-scrambled-puzzle) | u/dazzaondmic / u/Dull_Flatworm777 | Dec 14 | [Original](https://www.reddit.com/r/ChatGPT/comments/1ykqgkq/guessing_the_image_from_a_scrambled_puzzle/) |
| [2,304-piece shuffled dog photo (592 pieces wrong)](#costatattooz-2304-pieces) | u/CostaTattooz | Dec 16 | [Original](https://www.reddit.com/r/ArtificialNtelligence/comments/1ymmra1/i_gave_astra_63_a_photo_in_2304_shuffled_pieces/) |
| [House key rebuilt from photos and 3D-printed](#skalski-key-blender) | Piotr Skalski (@skalskip92) | Dec 17 | [Original](https://x.com/skalskip92/status/2133621869232160816) |
| [Where you live, from one webcam frame](#noclipepe-webcam-location) | @noclipepe | Dec 17 | [Original](https://x.com/noclipepe/status/2133613989615784232) |

<a id="thijs-shredder"></a>
## P-4 cross-cut shredded documents

- **Author:** thijs (@thijs) (Dec 15)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://x.com/thijs/status/2132926162313920640](https://x.com/thijs/status/2132926162313920640)
- **Given:** Single overhead scan of strips spread flat on glass.
- **Hidden:** Original document layout (strips are visible).
- **Reported result:** Reassembled 4 docs in ~20m (edited video, not raw log). Hardik Desai failed on a single photo; close-ups got closer.
- **Caveats:** Requires non-overlapping flat layout; edited presentation. He told The Verge that laying out the pieces took about 90 minutes.
- **Links & follow-ups:** [Shredder model](https://x.com/thijs/status/2132945718017232942) · [Hardik test](https://x.com/hardiksd/status/2132934369367269654) · [Hardik close-ups](https://x.com/hardiksd/status/2132939367463457262) · [RuntimeWire](https://runtimewire.com/article/gpt-6-3-astra-shredded-documents) · [ITHome](https://www.ithome.com/1/042/665.htm) · [Fstoppers](https://fstoppers.com/artificial-intelligence/stanford-student-says-ai-model-rebuilt-shredded-photo-and-three-documents-20-906019) · [HN critique](https://news.ycombinator.com/item?id=50910824) · [Reddit critique](https://www.reddit.com/r/antiai/comments/1ym6lxs/me_when_i_lie/) · [The Verge](https://www.theverge.com/ai-artificial-intelligence/1058449/openai-gpt-astra-surveillance-machine)

<a id="kazike-altman-resume"></a>
## Shredded Sam Altman resume (41m, swapped columns)

- **Author:** 数字生命卡兹克 (Dec 16)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://c.m.163.com/news/a/LE9L1P2600097U7T.html](https://c.m.163.com/news/a/LE9L1P2600097U7T.html)
- **Given:** Photo of strips laid flat and face-up (30m manual prep); web search disabled.
- **Hidden:** Original resume layout.
- **Reported result:** Recovered name and jobs in 41m, but swapped the bottom two sections (investments/teaching vs. education).
- **Caveats:** Public figure's resume; cannot rule out memorization.

<a id="chasheng-16-strips"></a>
## 16-strip homemade train ticket

- **Author:** 差生数码 (Dec 15)
- **Models:** Local seam script
- **Model in the loop:** [No](../README.md#model-loop). Shown with a local pixel-seam matching script.
- **Original link:** [https://www.youtube.com/watch?v=Vxv6zkmdtyc](https://www.youtube.com/watch?v=Vxv6zkmdtyc)
- **Given:** 16 clean strips with known orientation and no overlaps.
- **Hidden:** Original ticket.
- **Reported result:** Demonstrated pixel-seam matching locally to show why clean flat scans succeed.
- **Caveats:** Educational demo.

<a id="spacekangaroo-gemini-torn"></a>
## Torn paper puzzle (Gemini 3)

- **Author:** Space Kangaroo (Dec 2026)
- **Models:** Gemini 3
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.youtube.com/watch?v=yyZWQ8q6l4M](https://www.youtube.com/watch?v=yyZWQ8q6l4M)
- **Given:** Torn paper pieces (4 pieces, then 6 pieces).
- **Hidden:** Reassembled sentence.
- **Reported result:** Read the 4-piece sentence, then missed twice on a different 6-piece sentence.
- **Caveats:** Both sentence and piece count changed.
- **Links & follow-ups:** [Supercar Blondie](https://tech.supercarblondie.com/man-tests-if-gemini-3-ai-can-successfully-repair-torn-piece-of-paper-as-image-puzzle/)

<a id="asiaintel-myanmar-drone"></a>
## Geolocating a Myanmar FPV drone clip

- **Author:** @Asia_Intel (Dec 12)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://x.com/Asia_Intel/status/2131853420709793890](https://x.com/Asia_Intel/status/2131853420709793890)
- **Given:** 19s FPV clip plus Burmese caption.
- **Hidden:** Village coordinates.
- **Reported result:** Placed at a Myanmar village (~25m margin); critics note the caption narrowed the region.
- **Caveats:** Not independently verified.
- **Links & follow-ups:** [Clash Report](https://clashreport.com/world/articles/openai-astra-geolocation-myanmar-drone-video-r5vnkpp5y2)

<a id="matiks-four-photos"></a>
## Four unpublished photos geolocated

- **Author:** matiksのあい (Dec 15)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.bilibili.com/video/BV1GTUKzkE3R/](https://www.bilibili.com/video/BV1GTUKzkE3R/)
- **Given:** Four unpublished travel photos.
- **Hidden:** Shooting locations.
- **Reported result:** Creator reports all 4 locations found.
- **Caveats:** Single video.

<a id="chaoyang-ferry-photo"></a>
## Finland–Sweden ferry photo geolocation

- **Author:** 朝阳不吐不快 (Dec 16)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.bilibili.com/video/BV1EbmDzGEpE/](https://www.bilibili.com/video/BV1EbmDzGEpE/)
- **Given:** Personal photo taken on a ferry.
- **Hidden:** Route and location.
- **Reported result:** Reported finding the Finland–Sweden ferry route.
- **Caveats:** Single video.

<a id="dramatized-geo-disclaimers"></a>
## Dramatized geolocation & flight-ID clips

- **Author:** 并非吉米 / ChanticoC (Dec 15–16)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.bilibili.com/video/BV1Z1UgzwERV/](https://www.bilibili.com/video/BV1Z1UgzwERV/)
- **Given:** Viral Bilibili geolocation and open-ocean flight-ID clips.
- **Hidden:** Location / flight.
- **Reported result:** Both video descriptions disclose the reasoning visuals are artistically dramatized or model-generated.
- **Caveats:** Important filter against viral hype.
- **Links & follow-ups:** [ChanticoC](https://www.bilibili.com/video/BV1pbUKztEFB/)

<a id="dazzaondmic-scrambled-puzzle"></a>
## Scrambled jigsaw puzzle ID and piece placement

- **Author:** u/dazzaondmic / u/Dull_Flatworm777 (Dec 14)
- **Models:** GPT-6.3 Astra, GPT-6.2 Astra
- **Model in the loop:** [Yes, with code or tools](../README.md#model-loop). Identified the puzzle box by cross-referencing online images.
- **Original link:** [https://www.reddit.com/r/ChatGPT/comments/1ykqgkq/guessing_the_image_from_a_scrambled_puzzle/](https://www.reddit.com/r/ChatGPT/comments/1ykqgkq/guessing_the_image_from_a_scrambled_puzzle/)
- **Given:** Photos of scattered jigsaw puzzle pieces plus web search.
- **Hidden:** Finished puzzle box image.
- **Reported result:** 6.3 Astra (5m) cross-referenced online images to identify the exact Clementoni box; u/Dull_Flatworm777 replicated and mapped 156 piece placements (80 stronger matches).
- **Caveats:** Disputed as blind visual reconstruction ("cheated" via online image lookup); model noted full reconstruction is impossible where pieces overlap or hide.
- **Links & follow-ups:** [r/singularity](https://www.reddit.com/r/singularity/comments/1yktvlq/63_astra_guessing_the_image_from_a_scrambled/)

<a id="costatattooz-2304-pieces"></a>
## 2,304-piece shuffled dog photo (592 pieces wrong)

- **Author:** u/CostaTattooz (Dec 16)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://www.reddit.com/r/ArtificialNtelligence/comments/1ymmra1/i_gave_astra_63_a_photo_in_2304_shuffled_pieces/](https://www.reddit.com/r/ArtificialNtelligence/comments/1ymmra1/i_gave_astra_63_a_photo_in_2304_shuffled_pieces/)
- **Given:** Photo of a dog cut into 2,304 shuffled grid pieces.
- **Hidden:** Original unshuffled photo.
- **Reported result:** Placed 1,712/2,304 pieces correctly and got 592 wrong (~74.3%); author noted "I could barely tell on a picture of my dog."
- **Caveats:** Single stress test without prompt or runtime details.

<a id="skalski-key-blender"></a>
## House key rebuilt from photos and 3D-printed

- **Author:** Piotr Skalski (@skalskip92) (Dec 17)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes, with code or tools](../README.md#model-loop). Astra built the key as a 3D model in Blender.
- **Original link:** [https://x.com/skalskip92/status/2133621869232160816](https://x.com/skalskip92/status/2133621869232160816)
- **Given:** Photos of his own key.
- **Hidden:** The exact cut of the key (the key itself is in the photos).
- **Reported result:** Asked it to recreate the key in Blender, 3D-printed the model, tried it in the lock and says it worked.
- **Caveats:** One key and one lock; no model file, measurements or photo count shared.

<a id="noclipepe-webcam-location"></a>
## Where you live, from one webcam frame

- **Author:** @noclipepe (Dec 17)
- **Models:** GPT-6.3 Astra
- **Model in the loop:** [Yes](../README.md#model-loop).
- **Original link:** [https://x.com/noclipepe/status/2133613989615784232](https://x.com/noclipepe/status/2133613989615784232)
- **Given:** A single webcam frame.
- **Hidden:** Where the person lives (only the room is visible).
- **Reported result:** Claims GPT-6.3 Astra can guess where you live from it, and suggests taping over your webcam.
- **Caveats:** The post gives no method, no trial count and does not say whose webcam it was.
