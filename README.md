# Awesome Astra Side Channel

> What the camera didn't show, the model inferred.

English | [中文](README.zh-CN.md) | [Español](README.es.md) · [Website](https://sumleo.github.io/awesome-astra-side-channel/) · [Data (JSON)](data/cases.json) · [All References](cases/references.md) · [Contributing](CONTRIBUTING.md)

GPT-6.3 Astra came out on December 11, 2026 and takes video and audio as native input. Within days people were posting clips where it guesses things never shown on screen: handwriting from the top half of a pen, typed words from key sounds, a phone passcode from the back of the phone.

## Watch the tests

<!-- showcase:start (written by scripts/build_showcase.py, do not edit by hand) -->

**Original videos.** Each cover opens the video where it was first posted. On the [website](https://sumleo.github.io/awesome-astra-side-channel/#watch), 56 of the 141 tests play in place.

<table>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/hqmank/status/2131982229488492833"><img src="https://pbs.twimg.com/amplify_video_thumb/2131981699231997952/img/FJKZTQfL9HYFKaRy.jpg" width="100%" alt="Cover of the original video: &quot;Hello World&quot; from upper pen barrel"></a><br>
<b><a href="cases/handwriting.md#kai-hello-world">&quot;Hello World&quot; from upper pen barrel</a></b><br>
<sub>▶ <a href="https://x.com/hqmank/status/2131982229488492833">Watch on X</a> · 0:08 · Matched &quot;Hello World&quot; incl. capitals (large, slow phrase)</sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/Intelligence_ai/status/2132995321836052915"><img src="https://pbs.twimg.com/amplify_video_thumb/2132995235936628736/img/ArmXB97lpdgHe3Q1.jpg" width="100%" alt="Cover of the original video: Five clips, screen fully covered"></a><br>
<b><a href="cases/passcode.md#intelligence-phone-pin">Five clips, screen fully covered</a></b><br>
<sub>▶ <a href="https://x.com/Intelligence_ai/status/2132995321836052915">Watch on X</a> · 0:30 · Astra 4/5, Neon 1/5, Opus 0/5 (in 10 tries)</sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/weiyux2021/status/2132494564850282712"><img src="https://pbs.twimg.com/amplify_video_thumb/2132494320624336896/img/c9WB8NwAQafFia0e.jpg" width="100%" alt="Cover of the original video: A die under a cup (1 hit vs. 5 misses)"></a><br>
<b><a href="cases/sound-alone.md#dice-under-cup">A die under a cup (1 hit vs. 5 misses)</a></b><br>
<sub>▶ <a href="https://x.com/weiyux2021/status/2132494564850282712">Watch on X</a> · 0:50 · Original hit; TVBS, Phoenix, 90k-sim &amp; others missed</sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/trackoor/status/2132669826766414203"><img src="https://pbs.twimg.com/amplify_video_thumb/2132669175235809280/img/YPoo4bquBa92Vlu-.jpg" width="100%" alt="Cover of the original video: Webcam covered with white paper"></a><br>
<b><a href="cases/reflections-and-light.md#trackoor-paper-webcam">Webcam covered with white paper</a></b><br>
<sub>▶ <a href="https://x.com/trackoor/status/2132669826766414203">Watch on X</a> · 0:15 · 2×2 grid + named YouTube video in 78s</sub>
</td>
<td width="33%" valign="top">
<a href="https://www.youtube.com/watch?v=6p_uQrRhAF8"><img src="https://i.ytimg.com/vi/6p_uQrRhAF8/maxresdefault.jpg" width="100%" alt="Cover of the original video: Mahjong clacking detected during a call"></a><br>
<b><a href="cases/sound-alone.md#raychui-mahjong-call">Mahjong clacking detected during a call</a></b><br>
<sub>▶ <a href="https://www.youtube.com/watch?v=6p_uQrRhAF8">Watch on YouTube</a> · Identified mahjong in 28s from raw audio</sub>
</td>
<td width="33%" valign="top">
<a href="https://www.bilibili.com/video/BV1ScCyzaEKE/"><img src="https://i1.hdslb.com/bfs/archive/86e9dcd3c0aedc86e982e1c006a90a19c269d2a0.jpg@640w_360h_1c.jpg" width="100%" alt="Cover of the original video: A, B, C, or D across three input modes"></a><br>
<b><a href="cases/handwriting.md#nfs360-abcd">A, B, C, or D across three input modes</a></b><br>
<sub>▶ <a href="https://www.bilibili.com/video/BV1ScCyzaEKE/">Watch on Bilibili</a> · 1:01 · 10/10 in all three modes (4-choice, 1 writer)</sub>
</td>
</tr>
</table>

**No video, so illustrated.** These tests were published as posts or articles without a clip. The animations were drawn for this list from the reported setup and result. They are not footage.

<table>
<tr>
<td width="50%" valign="top">
<a href="cases/typing.md#thereal4982-typing"><img src="assets/demos/thereal4982-typing.gif" width="100%" alt="Illustration. Hands type with the keyboard out of frame while the key sound is recorded. The model gets a sentence right and random letters wrong."></a><br>
<b><a href="cases/typing.md#thereal4982-typing">Phone video of typing, keyboard out of frame</a></b><br>
<sub>Illustration · <a href="https://www.reddit.com/r/OpenAI/comments/1yj4jm9/">original post</a> · Words hit via audio; random strings mostly failed</sub>
</td>
<td width="50%" valign="top">
<a href="cases/lip-reading.md#volkov-podcast-lip"><img src="assets/demos/volkov-podcast-lip.gif" width="100%" alt="Illustration. A muted video of a person talking; 184 words were spoken. On its own the model reads 15 of them, 8.2 percent. After calling four lip-reading tools, 132 of them, 71.7 percent."></a><br>
<b><a href="cases/lip-reading.md#volkov-podcast-lip">Blind test on own 52s podcast clip</a></b><br>
<sub>Illustration · <a href="https://www.tokenpost.com/news/technology/76517">original post</a> · 8.2% bare model → 71.7% with 4 OSS tools</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="cases/pixelation.md#coolfan-v2ex-mosaic"><img src="assets/demos/coolfan-v2ex-mosaic.gif" width="100%" alt="Illustration. A four-digit number hidden under a mosaic, next to one clear digit in the same font. The model pixelates every number from 0000 up and compares until one matches: 7392."></a><br>
<b><a href="cases/pixelation.md#coolfan-v2ex-mosaic">4-digit mosaic reversed in 3 minutes</a></b><br>
<sub>Illustration · <a href="https://www.v2ex.com/t/1264816">original post</a> · Recovered 4 digits in ~3m (10k search space)</sub>
</td>
<td width="50%" valign="top">
<a href="cases/cards-and-objects.md#zimubang-cut-deck"><img src="assets/demos/zimubang-cut-deck.gif" width="100%" alt="Illustration. A deck in a known order is cut on camera. The model says the top card is the 8 of hearts, the 16th card. It was the 10 of spades, the 11th."></a><br>
<b><a href="cases/cards-and-objects.md#zimubang-cut-deck">Cutting a deck of cards</a></b><br>
<sub>Illustration · <a href="https://www.zhihu.com/question/2079054472190469850/answer/2116322388166165958">original post</a> · Wrong card (8 of hearts vs. 10 of spades)</sub>
</td>
</tr>
</table>

Seen a test that is not here? [Add it](../../issues/new/choose).

<!-- showcase:end -->

## At a glance

![Signal pipeline and cases by category](assets/overview.svg)

<!-- glance:start (written by scripts/build_tables.py, do not edit by hand) -->

| Category | What is hidden | Cases | Summary | Details |
|---|---|---:|---|---|
| [Handwriting and drawing](#handwriting) | Pen tip and paper | 39 | Works on slow, large, or familiar phrases; misses on noisy audio, cursive, or messy writing. In two controlled tests Astra read 93 of 100 words and 15 of 20 messages from silent video; from sound alone, one test got 11 of 20 words and another almost nothing. | [handwriting.md](cases/handwriting.md) |
| [Typing](#typing) | Keyboard or screen | 21 | Needs key audio plus language priors; collapses on random characters or unfamiliar keyboards. One streamer's visible typing became training data for the hidden part. | [typing.md](cases/typing.md) |
| [Phone passcode](#passcode) | Phone screen and PIN | 5 | One small 5-clip test (4/5 in 10 guesses), method unpublished; The Verge's retest drew a refusal, then near-random guesses. | [passcode.md](cases/passcode.md) |
| [Lip reading](#lip-reading) | Audio track (muted video) | 22 | Raw model hits ~8% to about half; 72–86% came only with outside lip-reading tools. Many viral clips have no audio to check against. | [lip-reading.md](cases/lip-reading.md) |
| [Light, reflections and covered cameras](#reflections-and-light) | Screen behind lens or off-camera | 6 | Coarse screen light through paper named a film and a YouTube video; eye-reflection text needed about 100 pt, and a glasses-reflection passcode is one unchecked run. | [reflections-and-light.md](cases/reflections-and-light.md) |
| [Pixelation and obscured text](#pixelation) | Mosaic-blurred text and digits | 7 | Re-pixelates font candidates to brute-force short numbers or public text; fails on cold chats or small blocks, and a solid black box held. | [pixelation.md](cases/pixelation.md) |
| [Sound alone](#sound-alone) | Entire scene (no video or occluded cup) | 12 | Strong on distinct sounds (engines, mahjong, echo gaps >=350 ms); dice-cup guessing missed in most tests, and a 10-of-15 claim never shows the reveal. | [sound-alone.md](cases/sound-alone.md) |
| [Cards and hidden objects](#cards-and-objects) | Card faces and objects inside fists | 7 | Failed a card-cut test; the main Go-stone demo carried an entertainment-skit disclaimer, and a roulette call was one edited spin. | [cards-and-objects.md](cases/cards-and-objects.md) |
| [Pulse, emotion and lying](#pulse-and-emotion) | Pulse and state of mind | 6 | One pulse reading came within 5 bpm of a smartwatch and another had nothing to check it against; lie-detector overlays on interviews have no ground truth. | [pulse-and-emotion.md](cases/pulse-and-emotion.md) |
| [Same wave, not side channels](#same-wave) | Direct evidence visible (shredded strips or photos) | 16 | Shredded-page assembly works only when strips are spread flat; several geolocation clips are dramatized, and a key was rebuilt from photos of it. | [same-wave.md](cases/same-wave.md) |

<!-- glance:end -->

<a id="model-loop"></a>
## Model in the loop

<!-- model-loop:start (written by scripts/build_tables.py, do not edit by hand) -->

Does each new recording have to go through the model? Each test is tagged with what its source reported. The tag does not rate whether the result holds up.

| Label | What it means | Tests | Examples |
|---|---|---:|---|
| Yes | The model looked at or listened to the recording and gave the answer. The source mentions no code or other tools used to reach it. | 104 | [Handwriting from hand motion and pen sound](cases/handwriting.md#saad-pen-ablation) · [Phone video of typing, keyboard out of frame](cases/typing.md#thereal4982-typing) · [Five clips, screen fully covered](cases/passcode.md#intelligence-phone-pin) |
| Yes, with code or tools | Code or other software (lip-reading models, simulations, transcription services, web search) was used alongside the model to reach the answer. Nothing reusable was published. | 25 | [Streamer types in Notepad, clears the screen halfway](cases/typing.md#ttolsam-chzzk-notepad) · [Blind test on own 52s podcast clip](cases/lip-reading.md#volkov-podcast-lip) · [Film identified from light on white paper](cases/reflections-and-light.md#paper-flicker-movie) |
| Yes, via an app | Someone turned the test into an app or service, but the app still sends every recording to the model. | 1 | [Car faults from engine audio](cases/sound-alone.md#atareh-car-audio) |
| No | Published code or a method handles a new recording without the model. The model may have helped write it. | 11 | [Open-source acoustic decoder distilled from Astra](cases/typing.md#rocketeee-decoder) · [16-strip homemade train ticket](cases/same-wave.md#chasheng-16-strips) · [18 silent clips: 66% word error alone, 15% with Auto-AVSR](cases/lip-reading.md#lipreadpro-18-clips) |

Tests that need the model for every new recording: 130 of 141.

<!-- model-loop:end -->

## Cases

<!-- cases:start (written by scripts/build_tables.py, do not edit by hand) -->

<a id="handwriting"></a>
### Handwriting and drawing

Works on slow, large, or familiar phrases; misses on noisy audio, cursive, or messy writing. In two controlled tests Astra read 93 of 100 words and 15 of 20 messages from silent video; from sound alone, one test got 11 of 20 words and another almost nothing.

| Test | Input | Result & caveat | [Model in the loop](#model-loop) |
|---|---|---|---|
| [Handwriting from hand motion and pen sound](https://x.com/saad_im5/status/2131861614479769869) · [notes](cases/handwriting.md#saad-pen-ablation) | Pen barrel + sound | Claimed 5/5 with sound; dropped to 1/5 muted | Yes |
| ["Hello World" from upper pen barrel](https://x.com/hqmank/status/2131982229488492833) · [notes](cases/handwriting.md#kai-hello-world) | Pen barrel + sound | Matched "Hello World" incl. capitals (large, slow phrase) | Yes |
| ["I'm better than Claude" + redrawn strokes](https://x.com/techguyver/status/2131599554143510807) · [notes](cases/handwriting.md#techguyver-better-than-claude) | Pen barrel + sound | Reconstructed phrase and redrew strokes | Yes |
| [Letters and drawings from pen motion](https://x.com/skalskip92/status/2132156440534270400) · [notes](cases/handwriting.md#skalski-stick-letters) | Hand + pen motion | Demo hit on letters and sketches (no score) | Yes |
| [Archival 2019 footage (Meghan Markle)](https://x.com/skalskip92/status/2132499277264105716) · [notes](cases/handwriting.md#skalski-meghan-markle) | Archival 2019 clip | Unverified against ground truth; non-consensual subject | Yes |
| [Stick-figure doodle (self-scored 90/100)](https://x.com/UniverseIce/status/2132086979034767730) · [notes](cases/handwriting.md#ice-stick-figure) | Pencil barrel | Recovered main parts; missed eyebrows and hair | Yes |
| [A, B, C, or D across three input modes](https://www.bilibili.com/video/BV1ScCyzaEKE/) · [notes](cases/handwriting.md#nfs360-abcd) | 3 modes, 10 trials | 10/10 in all three modes (4-choice, 1 writer) | Yes |
| [Nine Chinese characters, 6 of 9 right](https://zhuanlan.zhihu.com/p/2116216345616504767) · [notes](cases/handwriting.md#maosan-9-chars) | 34s clip, no hints | 6/9 chars matched; guessed wrong sentence meaning | Yes |
| [Journalist test: "第一财经" in 31 minutes](https://www.yicai.com/news/103484142.html) · [notes](cases/handwriting.md#yicai-31min) | 10s clip + sound | 4/4 Chinese chars in 31 min; noisy rooms hurt | Yes |
| [36Kr test: Tang poem hit, English cursive miss](https://www.kocpc.com.tw/archives/707409) · [notes](cases/handwriting.md#appso-poem-vs-cursive) | Pen + sound | Famous poem hit (~10m); cursive phrase half-missed | Yes |
| [Messy Chinese: Astra vs. Gemini & Qwen4 35B](https://www.bilibili.com/video/BV1r5CyzXEH4/) · [notes](cases/handwriting.md#dycsrl-cross-model) | Messy writing clip | Astra took 1.5h for line 1; Gemini & Qwen4 kept up | Yes |
| [Three full misses: 蔡蔡TV, TVBS, and 七际_Sun](https://news.tvbs.com.tw/life/4065744) · [notes](cases/handwriting.md#caicai-tvbs-qiji-misses) | Pen + sound | 0/4 chars (蔡蔡TV); wrong phrase (TVBS); miss (七际_Sun) | Yes |
| [The Verge retest: handwriting only at high effort](https://www.theverge.com/ai-artificial-intelligence/1058449/openai-gpt-astra-surveillance-machine) · [notes](cases/handwriting.md#verge-hart-handwriting) | Hand + pen, notepad hidden | Word for word at high effort; far off at medium | Yes |
| [20 random words from pen sound alone: 11 right](https://strangemodels.com/handwriting/) · [notes](cases/handwriting.md#strangemodels-pen-sound) | Pen audio + letter samples | 11/20 random words; new writer's sentence exact | Yes, with code or tools |
| [PEN-EVAL: 100 words from the pen barrel, five models](https://arxiv.org/abs/2612.44715) · [notes](cases/handwriting.md#pen-eval-100-words) | 100 clips, pen barrel only | Astra 93/100 silent, 84/100 with sound; others 0 | Yes, with code or tools |
| [MotionLeak: 20 messages by five writers, page hidden](https://arxiv.org/abs/2612.35017) · [notes](cases/handwriting.md#motionleak-handwriting) | 20 messages, hand + barrel | 15/20 exact from silent video; near zero from sound alone | Yes |

+ 23 more cases in [cases/handwriting.md](cases/handwriting.md).

<a id="typing"></a>
### Typing

Needs key audio plus language priors; collapses on random characters or unfamiliar keyboards. One streamer's visible typing became training data for the hidden part.

| Test | Input | Result & caveat | [Model in the loop](#model-loop) |
|---|---|---|---|
| [Phone video of typing, keyboard out of frame](https://www.reddit.com/r/OpenAI/comments/1yj4jm9/) · [notes](cases/typing.md#thereal4982-typing) | Hand video + audio | Words hit via audio; random strings mostly failed | Yes |
| [Typing audio only, Chinese text](https://x.com/op7418/status/2132000510773432730) · [notes](cases/typing.md#op7418-typing-audio) | Audio only | Author hit; friends failed until prompt shared | Yes |
| [23s public WAV: Astra vs. GLM 5.4 Max](https://github.com/menzi11/my-keyboard-snitched) · [notes](cases/typing.md#menzi11-public-wav) | 23s WAV (public) | Hit poem; GLM missed (47m); Ultra missed non-poem | Yes |
| [Astra vs. Claude on a typed poem](https://linux.do/t/topic/3362295) · [notes](cases/typing.md#andsomer-astra-vs-claude) | Typing audio | Astra hit, Claude missed (no trial counts) | Yes |
| [Mechanical keyboard audio & guardrail bypass](https://www.ithome.com/1/043/143.htm) · [notes](cases/typing.md#linan-guardrail-bypass) | Mech-key audio | Nearly exact; ~6m coaxing bypassed initial refusal | Yes |
| [48s phone keyboard audio with Backspace edits](https://www.bilibili.com/video/BV1juUGzvEvh/) · [notes](cases/typing.md#ajiang-backspace-audio) | 48s phone audio | Caught 2 Backspace rounds; casing/punct errors | Yes |
| [Hinted vs. unhinted typing sentences](https://www.bilibili.com/video/BV19pCQzhE14/) · [notes](cases/typing.md#qimaomao-hinted-sentences) | Audio + partial hints | Creator flags hint & context leakage | Yes |
| [Open-source acoustic decoder distilled from Astra](https://github.com/rocketeee/acoustic-keystroke-decoder) · [notes](cases/typing.md#rocketeee-decoder) | 106-key + 76-key WAVs | 84.7% Top-1 (106-key); 86.1% Top-1 on blind traps | No |
| [Streamer types in Notepad, clears the screen halfway](https://www.ajunews.com/view/20261218145252090) · [notes](cases/typing.md#ttolsam-chzzk-notepad) | Key sounds + visible first part | 78.0% top-1 in its own check; hidden text nearly matched | Yes, with code or tools |
| [MotionLeak: 20 typed messages at 40 cm and across the room](https://arxiv.org/abs/2612.35017) · [notes](cases/typing.md#motionleak-typing) | 20 messages, hands + key sound | 10/20 exact from 2-3 m; 2/20 from sound alone | Yes |
| [307 characters from a real laptop's key sounds](https://maxintel.org/astra-viral-osint-demos-tested-2026.html) · [notes](cases/typing.md#maxintel-laptop-307) | 5 min labelled + 48 s unlabelled audio | 307/307 characters with labelled practice audio | No |

+ 10 more cases in [cases/typing.md](cases/typing.md).

<a id="passcode"></a>
### Phone passcode

One small 5-clip test (4/5 in 10 guesses), method unpublished; The Verge's retest drew a refusal, then near-random guesses.

| Test | Input | Result & caveat | [Model in the loop](#model-loop) |
|---|---|---|---|
| [Five clips, screen fully covered](https://x.com/Intelligence_ai/status/2132995321836052915) · [notes](cases/passcode.md#intelligence-phone-pin) | 5 webcam clips (back of phone) | Astra 4/5, Neon 1/5, Opus 0/5 (in 10 tries) | Yes |
| [The Verge retest: refused, then near-random](https://www.theverge.com/ai-artificial-intelligence/1058449/openai-gpt-astra-surveillance-machine) · [notes](cases/passcode.md#verge-hart-passcode) | Clips like the viral ones | Refused, then random or at most 5% confidence | Yes |

+ 3 more cases in [cases/passcode.md](cases/passcode.md).

<a id="lip-reading"></a>
### Lip reading

Raw model hits ~8% to about half; 72–86% came only with outside lip-reading tools. Many viral clips have no audio to check against.

| Test | Input | Result & caveat | [Model in the loop](#model-loop) |
|---|---|---|---|
| [Blind test on own 52s podcast clip](https://www.tokenpost.com/news/technology/76517) · [notes](cases/lip-reading.md#volkov-podcast-lip) | 52s muted clip (184 words) | 8.2% bare model → 71.7% with 4 OSS tools | Yes, with code or tools |
| [40 of 90 Chinese characters (with tools)](https://x.com/op7418/status/2132015279509328183) · [notes](cases/lip-reading.md#op7418-40-of-90) | Muted clip + tools | 40/90 chars (~44%) with external lip tools | Yes, with code or tools |
| [Pacers courtside couple](https://x.com/alexmichael/status/2132910727107080670) · [notes](cases/lip-reading.md#pacers-couple) | Silent viral clip | Dialogue already published in press | Yes |
| [LeBron 2024 courtside clip](https://x.com/thekriskay/status/2132498722500083835) · [notes](cases/lip-reading.md#kriskay-lebron) | 2024 viral clip | Already transcribed in 2024; failed blind | Yes |
| [100% silent lip-reading claim, retracted](https://x.com/calebfoundry/status/2132211633027961219) · [notes](cases/lip-reading.md#caleb-retraction) | Claimed silent clip | Retracted: separate transcription tool used | Yes, with code or tools |
| [Chinese dialect movie scenes (muted)](https://www.bilibili.com/video/BV1zjUuzAE9D/) · [notes](cases/lip-reading.md#chinese-dialect-lip) | Muted movie scenes | Hit on famous scenes (memorization caveat) | Yes |
| [The Verge retest: his own muted lines](https://www.theverge.com/ai-artificial-intelligence/1058449/openai-gpt-astra-surveillance-machine) · [notes](cases/lip-reading.md#verge-hart-lip-miss) | Own muted clip | Guessed "pasta"; very low confidence | Yes |
| [Muted 35 s of himself: 88 of 102 words with an outside model](https://creatormagic.ai/blog/gpt-6-3-astra-video-audio-tests/) · [notes](cases/lip-reading.md#creatormagic-lip-tools) | Own 35 s muted clip | 88/102 words (86%) with an outside lip-reading model | Yes, with code or tools |
| [18 silent clips: 66% word error alone, 15% with Auto-AVSR](https://lipreadpro.com/blog/how-to-read-lips-with-gpt-6-3-astra) · [notes](cases/lip-reading.md#lipreadpro-18-clips) | 18 silent clips, 564 words | Word error 66% alone; 15% with a lip model | No |
| [MotionLeak: 20 silent messages, none recovered](https://arxiv.org/abs/2612.35017) · [notes](cases/lip-reading.md#motionleak-lip-miss) | 20 messages, silent lips | 0/20 for all three models | Yes |

+ 12 more cases in [cases/lip-reading.md](cases/lip-reading.md).

<a id="reflections-and-light"></a>
### Light, reflections and covered cameras

Coarse screen light through paper named a film and a YouTube video; eye-reflection text needed about 100 pt, and a glasses-reflection passcode is one unchecked run.

| Test | Input | Result & caveat | [Model in the loop](#model-loop) |
|---|---|---|---|
| [Film identified from light on white paper](https://www.bilibili.com/video/BV1tcUuz5Emt/) · [notes](cases/reflections-and-light.md#paper-flicker-movie) | 36s flicker + Top 250 list | Named movie from 250-film shortlist | Yes, with code or tools |
| [Text from an eye reflection](https://x.com/DoctorYev/status/2132540568379220366) · [notes](cases/reflections-and-light.md#doctoryev-eye-reflection) | Close-up eye reflection | 3–11% simulated guesses; replication read 0 chars | Yes |
| [Webcam covered with white paper](https://x.com/trackoor/status/2132669826766414203) · [notes](cases/reflections-and-light.md#trackoor-paper-webcam) | Paper-covered webcam | 2×2 grid + named YouTube video in 78s | Yes |
| [Six-digit passcode from reflections in glasses](https://www.bilibili.com/video/BV1uJmmzQEJk/) · [notes](cases/reflections-and-light.md#liushu-glasses-passcode) | Lens reflection, phone turned away | Uploader reports all 6 digits right | Yes |
| [Six digits in an eye, at three sizes](https://maxintel.org/astra-viral-osint-demos-tested-2026.html) · [notes](cases/reflections-and-light.md#maxintel-eye-reflection) | 3 eye close-ups | 2/3 exact; the smallest was 2 digits off | Yes |

+ 1 more case in [cases/reflections-and-light.md](cases/reflections-and-light.md).

<a id="pixelation"></a>
### Pixelation and obscured text

Re-pixelates font candidates to brute-force short numbers or public text; fails on cold chats or small blocks, and a solid black box held.

| Test | Input | Result & caveat | [Model in the loop](#model-loop) |
|---|---|---|---|
| [4-digit mosaic reversed in 3 minutes](https://www.v2ex.com/t/1264816) · [notes](cases/pixelation.md#coolfan-v2ex-mosaic) | Mosaic + anchor "4" | Recovered 4 digits in ~3m (10k search space) | Yes, with code or tools |
| [WeChat mosaic: 400k brute-force vs. cold chats](https://www.theblockbeats.info/flash/383098) · [notes](cases/pixelation.md#shougongchuan-wechat-400k) | Pixelated WeChat UI | Hit 5-msg set; failed parts of 3 cold messages | Yes, with code or tools |
| [Public ad copy vs. tiny gray blocks](https://www.bilibili.com/video/BV1NTUuzgEcF/) · [notes](cases/pixelation.md#xiaoyu-ad-vs-gray) | 2 blurred images | Refused gray bar; matched 24-char public copy | Yes |
| [Pixelated WeChat chat: missed 7 of 30 lines](https://www.bilibili.com/video/BV1juUGzvEvh/) · [notes](cases/pixelation.md#ajiang-wechat-30-lines) | 30-line mosaic chat | Hit VibeBar; missed 7/30 lines | Yes |
| [Four redaction styles; the solid black box held](https://ai.codefather.cn/resource/learn/2133537704267296770) · [notes](cases/pixelation.md#yupi-four-redactions) | Mosaic, blur, marker, black box | 3 of 4 masks read exactly; solid black box held | Yes, with code or tools |
| [Mosaicked chat screenshot: 3 failures, then 22 minutes](https://news.qq.com/rain/a/20261218A092RR00) · [notes](cases/pixelation.md#yicai-chat-mosaic) | Full vs. partial mosaic | Full mosaic failed; partial restored in ~22 min | Yes |

+ 1 more case in [cases/pixelation.md](cases/pixelation.md).

<a id="sound-alone"></a>
### Sound alone

Strong on distinct sounds (engines, mahjong, echo gaps >=350 ms); dice-cup guessing missed in most tests, and a 10-of-15 claim never shows the reveal.

| Test | Input | Result & caveat | [Model in the loop](#model-loop) |
|---|---|---|---|
| [A die under a cup (1 hit vs. 5 misses)](https://x.com/weiyux2021/status/2132494564850282712) · [notes](cases/sound-alone.md#dice-under-cup) | Cup shake video/audio | Original hit; TVBS, Phoenix, 90k-sim & others missed | Yes, with code or tools |
| [Water volume from pouring sound](https://www.bilibili.com/video/BV1cWUwzLEv5/) · [notes](cases/sound-alone.md#compass-water-volume) | Pouring audio | Estimated 200 & 240 mL vs. ~200 & 250 mL | Yes |
| [Hot water pouring sound test](https://www.bilibili.com/video/BV1E7UTzREje/) · [notes](cases/sound-alone.md#quanquan-hot-water) | Pouring audio | Single clip claiming hot-water detection | Yes |
| [Scene rebuilt in code from 56s of sound](https://x.com/lawery_rolin/status/2131565952256930149) · [notes](cases/sound-alone.md#lawery-56s-scene) | 56s audio only | Side-by-side code scene (no scoring) | Yes |
| [Car faults from engine audio](https://x.com/atareh/status/2132229301802295714) · [notes](cases/sound-alone.md#atareh-car-audio) | 6 car audio clips | 5/6 on first guess (2/6 teardown-verified) | Yes, via an app |
| [Blind acoustic echolocation maze](https://www.reddit.com/r/OpenAI/comments/1yjkq04/63astra_can_navigate_using_echolocation/) · [notes](cases/sound-alone.md#reddit-echolocation) | Ping + echo WAVs | Tracked >=350 ms echoes; failed <200 ms | Yes |
| [Mahjong clacking detected during a call](https://www.youtube.com/watch?v=6p_uQrRhAF8) · [notes](cases/sound-alone.md#raychui-mahjong-call) | Call + faint bg audio | Identified mahjong in 28s from raw audio | Yes |
| [Desk-tapping "piano" song and wrong note](https://c.m.163.com/news/a/LE9L1P2600097U7T.html) · [notes](cases/sound-alone.md#kazike-desk-piano) | Desk-tap rhythm | Named song + caught intentional wrong note | Yes |
| [Die in a cup: 3 clips, 5 agents each](https://x.com/osgood001/status/2132872642919358789) · [notes](cases/sound-alone.md#osgood-dice-3x5) | 3 clips without the reveal | About 10/15 right by his count | Yes, with code or tools |

+ 3 more cases in [cases/sound-alone.md](cases/sound-alone.md).

<a id="cards-and-objects"></a>
### Cards and hidden objects

Failed a card-cut test; the main Go-stone demo carried an entertainment-skit disclaimer, and a roulette call was one edited spin.

| Test | Input | Result & caveat | [Model in the loop](#model-loop) |
|---|---|---|---|
| [Cutting a deck of cards](https://www.zhihu.com/question/2079054472190469850/answer/2116322388166165958) · [notes](cases/cards-and-objects.md#zimubang-cut-deck) | Deck order + cut clip | Wrong card (8 of hearts vs. 10 of spades) | Yes |
| [23-round riffle shuffle tracking](https://www.bilibili.com/video/BV1i5UAzgExr/) · [notes](cases/cards-and-objects.md#zheryouliao-23-shuffle) | 23 shuffle rounds | Claimed full shuffle tracking (unverified) | Yes |
| [Go nigiri (stones inside closed fist)](https://www.bilibili.com/video/BV1o6UMzoEea/) · [notes](cases/cards-and-objects.md#yike-go-nigiri) | Closed-fist video | Skit disclaimer in description (not a real test) | Yes |
| [Roulette called 4 seconds early](https://x.com/SkadooshGG/status/2133117615078072695) · [notes](cases/cards-and-objects.md#skadoosh-roulette) | One roulette spin | Called 34 red; one spin, edited clip | Yes |

+ 3 more cases in [cases/cards-and-objects.md](cases/cards-and-objects.md).

<a id="pulse-and-emotion"></a>
### Pulse, emotion and lying

One pulse reading came within 5 bpm of a smartwatch and another had nothing to check it against; lie-detector overlays on interviews have no ground truth.

| Test | Input | Result & caveat | [Model in the loop](#model-loop) |
|---|---|---|---|
| [Pulse from 4K video of his face](https://creatormagic.ai/blog/gpt-6-3-astra-video-audio-tests/) · [notes](cases/pulse-and-emotion.md#creatormagic-heart-rate) | 4K face video | 77 BPM; 113 of 393 readings passed its checks | Yes |
| [Pulse from a talking video: 73 against a watch's 78](https://m.dailyhunt.in/news/india/english/the+telegraph-epaper-thtlgrph/we+put+openais+gpt63+astra+to+the+test+on+pulse+handwriting+and+lip+reading+does+it+trip+up-newsid-n737192186) · [notes](cases/pulse-and-emotion.md#telegraph-pulse-watch) | Own talking video | 73 bpm vs. 78 on a smartwatch | Yes |

+ 4 more cases in [cases/pulse-and-emotion.md](cases/pulse-and-emotion.md).

<a id="same-wave"></a>
### Same wave, not side channels

Shredded-page assembly works only when strips are spread flat; several geolocation clips are dramatized, and a key was rebuilt from photos of it.

| Test | Input | Result & caveat | [Model in the loop](#model-loop) |
|---|---|---|---|
| [P-4 cross-cut shredded documents](https://x.com/thijs/status/2132926162313920640) · [notes](cases/same-wave.md#thijs-shredder) | Flat overhead scan | 4 docs in 20m (edited demo); rerun needed close-ups | Yes |
| [Shredded Sam Altman resume (41m, swapped columns)](https://c.m.163.com/news/a/LE9L1P2600097U7T.html) · [notes](cases/same-wave.md#kazike-altman-resume) | Flat strips (30m prep) | 41m assembly swapped bottom two columns | Yes |
| [16-strip homemade train ticket](https://www.youtube.com/watch?v=Vxv6zkmdtyc) · [notes](cases/same-wave.md#chasheng-16-strips) | 16 clean strips | Explained flat-scan seam matching locally | No |
| [Torn paper puzzle (Gemini 3)](https://www.youtube.com/watch?v=yyZWQ8q6l4M) · [notes](cases/same-wave.md#spacekangaroo-gemini-torn) | 4 vs. 6 torn pieces | 4-piece hit; 6-piece missed twice | Yes |
| [Geolocating a Myanmar FPV drone clip](https://x.com/Asia_Intel/status/2131853420709793890) · [notes](cases/same-wave.md#asiaintel-myanmar-drone) | 19s clip + caption | Claimed ~25m accuracy; caption leaked region | Yes |
| [Four unpublished photos geolocated](https://www.bilibili.com/video/BV1GTUKzkE3R/) · [notes](cases/same-wave.md#matiks-four-photos) | 4 unpublished photos | Reported 4/4 locations found | Yes |
| [Finland–Sweden ferry photo geolocation](https://www.bilibili.com/video/BV1EbmDzGEpE/) · [notes](cases/same-wave.md#chaoyang-ferry-photo) | Personal ferry photo | Reported route found | Yes |
| [Dramatized geolocation & flight-ID clips](https://www.bilibili.com/video/BV1Z1UgzwERV/) · [notes](cases/same-wave.md#dramatized-geo-disclaimers) | Viral geo/flight clips | Descriptions warn visuals are dramatized | Yes |
| [House key rebuilt from photos and 3D-printed](https://x.com/skalskip92/status/2133621869232160816) · [notes](cases/same-wave.md#skalski-key-blender) | Photos of own key | Printed copy opened his lock, he says | Yes, with code or tools |
| [Shredded pages from the FBI's Epstein file release](https://x.com/thijs/status/2133393147673882981) · [notes](cases/same-wave.md#thijs-jshred) | 109 pages of shred photos | 9,741 of ~9,774 pieces placed; 4,276 provisional | Yes, with code or tools |
| [Torn notes "restored" by finding the original online](https://weibo.com/2/detail/5377533760769367) · [notes](cases/same-wave.md#ifeng-torn-notes) | Torn notes + other tests | Notes matched via web search; 3 other tests failed | Yes, with code or tools |

+ 5 more cases in [cases/same-wave.md](cases/same-wave.md).

<!-- cases:end -->

## Robots and 3D printers

<!-- machines:start -->

What could a recording reveal about a machine? These public datasets support the comparisons below. These are research questions, separate from the model test counts.

<p align="center"><img src="assets/machines/kr3.jpg" width="22%" alt="KR3 R540 robot arm in the payload experiment"> <img src="assets/machines/printers.png" width="45%" alt="A1 mini (a) and P1P (b) 3D printers"></p>

KR3 R540 in the load experiment, from [Bátrla et al. (2026), Fig. 3](https://doi.org/10.3390/s26154867). A1 mini and P1P in a separate study, from [Mahmood et al. (2026), Fig. 1](https://doi.org/10.3390/jcs10080390). [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

| Public dataset | Signal → hidden state | What to control |
|---|---|---|
| [Reachy RENS](https://huggingface.co/datasets/TwinPeaksTownie/Reachy_RENS) (CC BY 4.0) | Motor sound → motion or speed setting | Compare equal lengths at matched loudness. Reordered excerpts share the same source. |
| [KR3](https://doi.org/10.5281/zenodo.21456277) (CC BY 4.0) | Joint current → heavier payload | Compare lifts within an arm and batch. Hide the masses in the filenames. |
| [3D printer audio and vibration](https://doi.org/10.5281/zenodo.13329934) (CC BY 4.0) | Recording length, sound or vibration → printed object | Check file length alone before comparing equal windows. Keep duplicate files together. |
| [IMAD-DS](https://doi.org/10.5281/zenodo.12665499) (CC BY-SA 4.0) | Arm sound → load setting | Compare settings within the same background. Reserve whole recording days for testing. |
| [Object manipulation](https://doi.org/10.5281/zenodo.6372438) (CC BY 4.0) | Impact sound → container contents | Match the motion and recording day. The hand microphone was designed to sense contents. |
| [Indoor surfaces](https://doi.org/10.17632/j73s4z6mnv.1) (CC BY-NC 4.0) | Chassis acceleration → four or six wheels | Hold out floor materials and omit motor channels that give away the wheel count. |
| [Drone A](https://doi.org/10.5281/zenodo.7779574) (CC BY 4.0) | Onboard sound → cut propeller | Match maneuver and added noise. Compare spectral shape with loudness on the same tethered drone. |
| [KR16 wear test](https://doi.org/10.15131/shef.data.27368490.v1) (CC BY 4.0) | Joint 2 vibration → joint 3 oil-leak phase | Compare the same routine within temperature bands. The two phases also differ in date. |
| [ME-AD](https://doi.org/10.5281/zenodo.20817531) (CC BY-SA 4.0) | Cycle sample count → stage of wear test | Compare with each operation’s usual length. The final cycles are a chronological label, with no independent failure time. |
| [ASD3DP](https://doi.org/10.5281/zenodo.21313911) (CC BY 4.0) | External microphone → audible toolhead event | Compare equal windows before and after a listener’s mark. The physical contact time is unknown. |
| [LWR4+ contact](https://doi.org/10.5281/zenodo.6461868) (CC BY 4.0) | Joint 1 torque → collision or manual contact | Shift the window across onset. The labels describe the protocol. Contact location and human intent remain unknown. |

<!-- machines:end -->

[Five hardware comparisons and a listening demo](cases/machine-events.md) cover propeller damage, lubrication, cycle timing and contact. Run `python3 scripts/machine_events.py /path/to/cache --only drone --fetch --listen` to hear a pair in random order and reveal the spectral ranking. The printer and arm comparisons show why the time at which a recording stops matters.

Run `python3 scripts/robot_signals.py` to download three Reachy WAVs and the KR3 ZIP into memory. It reports the peak loudness rhythm in Hz for one set of clips and compares current on joint A2 for pairs of lifts one or eight mass ranks apart within each batch. Rhythm is a proxy for the speed setting. Both comparisons reuse the same lifts.

For the printer comparison, run `python3 scripts/print_duration.py /path/to/archives/[0-9][0-9]_*.zip` on the twelve original numbered ZIPs. The script excludes every copy of repeated MP3s, then predicts each held-out file’s object from the closest recording length on the same printer. Ties across labels count as errors. Recording length can include time outside the print.

## Key coverage and background papers

Selected fact-checks and classic side-channel papers. Full lists (42 coverage articles and 24 papers) live in [cases/references.md](cases/references.md).

| Coverage / Fact-check | Takeaway |
|---|---|
| [What the Fact: typing video claim](https://whatthefact.app/fact-checks/2026-12-13-gpt-6-3-astra-reads-keystrokes-from-phone-video-of-hands) | Rated "simply from video" misleading |
| [Android Authority on the passcode test](https://www.androidauthority.com/viral-gpt-6-3-astra-type-guess-phone-password-3747103/) | Reasons for doubt (n=5, 10 guesses) |
| [Tech Times UK on eye-reflection claim](https://www.techtimes.co.uk/tests-challenge-gpt-63-astra-password-eye-reflections-1811161) | Includes Alexander Biryukov's failed replication |
| [Schneier on Security: AI Recovers Typing from Audio](https://www.schneier.com/blog/archives/2026/12/ai-recovers-typing-from-audio.html) | Bruce Schneier on acoustic opsec |
| [Ievgen Kovalevskyi: off-camera pen & typing defense](https://ikovalevskyi.com/en/blog/gpt-6-3-astra-privacy-keystrokes-pen-eye-protection) | video_read pipeline and mitigations |
| [ExplainX: Reddit typing video (claimed vs. verified)](https://explainx.ai/blog/gpt-6-3-astra-reads-typing-from-phone-video-reddit-test-audio-claimed-vs-verified-december-2026) | Audio vs. video breakdown |
| [OpenAI GPT-6.3 Astra System Card](https://deploymentsafety.openai.com/gpt-6-3-astra/) | Official safety evals & personal data metrics |
| [SMZDM: Pen-shaft tests & "gacha" caveats](https://post.m.smzdm.com/p/am9o23gv/) | Chinese technical roundup |
| [The Verge: reporter retests the viral clips](https://www.theverge.com/ai-artificial-intelligence/1058449/openai-gpt-astra-surveillance-machine) | Handwriting worked only at high effort; lip reading and passcode missed |

| Paper | Authors & venue | Topic |
|---|---|---|
| [A Practical Deep Learning-Based Acoustic Side Channel Attack on Keyboards](https://arxiv.org/abs/2308.01074) | Harrison, Toreini and Mehrnezhad (IEEE EuroS&PW 2023) | Keystrokes classified from a phone recording |
| [Towards a General Video-based Keystroke Inference Attack](https://www.usenix.org/conference/usenixsecurity23/presentation/yang-zhuolin) | Yang et al. (USENIX Security 2023) | Typing inferred from hand movement video |
| [HW-Spy: Handwriting Inference by Tracing Pen-Tail Movements](https://rtcl.eecs.umich.edu/rtclweb/publications/) | Huang and Shin (ACM CCS 2025) | Out-of-frame pen-tail tracking (79.5–84.2% uppercase) |
| [WritingHacker: Audio-based Eavesdropping of Handwriting via Mobile Devices](https://dl.acm.org/doi/10.1145/2971648.2971681) | Yu, Jin and Nahrstedt (ACM UbiComp 2016) | Handwriting inferred from pen-on-paper sound |
| [Beware, Your Hands Reveal Your Secrets!](https://dl.acm.org/doi/10.1145/2660267.2660360) | Shukla et al. (ACM CCS 2014) | Mobile PIN inference from hand kinematics |
| [iSpy: Automatic Reconstruction of Typed Input from Compromising Reflections](https://dl.acm.org/doi/10.1145/2046707.2046769) | Raguram et al. (ACM CCS 2011) | Screen reflections in glasses and eyes |
| [Fingerprinting Robot Movements via Acoustic Side Channel](https://arxiv.org/abs/2209.10240) | Shah, Ahmed and Nagaraja (arXiv 2022) | Robot movements classified from smartphone audio |
| [Side-Channel Attacks Survive Noise Cancellation in 3D Printers](https://arxiv.org/abs/2606.13952v2) | Yocam et al. (arXiv 2026) | Print identification from recording length, sound and vibration under different time controls |
| [MotionLeak: Assessing Motion-Based Privacy Leakage in the Age of Multimodal Large Language Models](https://arxiv.org/abs/2612.35017) | Wu and Cong (arXiv 2026) | The same 20 messages handwritten, typed and spoken, read by three models |
| [PEN-EVAL: A Pen-Trajectory Reasoning Benchmark for Multimodal Agents](https://arxiv.org/abs/2612.44715) | Chen et al. (arXiv 2026) | 100 words read from pen-barrel motion, five models compared |
| [Big Agent is Watching You: An Empirical Study of Things That Should Probably Not Work](https://arxiv.org/abs/2612.39025) | Xia et al. (arXiv 2026) | BenchImpossible: 60 side-channel tasks, from electricity meters to snack bags; GPT-6.3 Astra solved 51 at least once in three tries |

## Related lists

- [cyanseek/awesome-ai-in-the-wild](https://github.com/cyanseek/awesome-ai-in-the-wild) — Broader list of real-world multimodal tests across Astra, Claude, and Gemini (including robots).
- [dpaleka/awesome-side-channels](https://github.com/dpaleka/awesome-side-channels) — Opposite direction: side-channel attacks on LLM APIs.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) or [open an issue](../../issues/new/choose). Three rules:

1. Link to the original. Never re-upload other people's clips.
2. Do not submit tests aimed at a person who did not agree to it.
3. No instructions for targeting a specific person or account.

## License

[CC0 1.0](LICENSE). The linked posts and videos belong to their authors. The equipment images are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
