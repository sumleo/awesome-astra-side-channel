# Coverage, Fact-Checks, and Background Papers

[← README](../README.md) · [中文](../README.zh-CN.md) · [JSON](../data/cases.json)

All media roundups, independent fact-checks, and related security papers referenced in this archive.

## Coverage and fact-checks

| Article | Note |
|---|---|
| [What the Fact: typing video claim](https://whatthefact.app/fact-checks/2026-12-13-gpt-6-3-astra-reads-keystrokes-from-phone-video-of-hands) | Rated "simply from video" misleading |
| [Android Authority on the passcode test](https://www.androidauthority.com/viral-gpt-6-3-astra-type-guess-phone-password-3747103/) | Reasons for doubt (n=5, 10 guesses) |
| [Tech Times UK on eye-reflection claim](https://www.techtimes.co.uk/tests-challenge-gpt-63-astra-password-eye-reflections-1811161) | Includes Alexander Biryukov's failed replication |
| [Schneier on Security: AI Recovers Typing from Audio](https://www.schneier.com/blog/archives/2026/12/ai-recovers-typing-from-audio.html) | Bruce Schneier on acoustic opsec |
| [Ievgen Kovalevskyi: off-camera pen & typing defense](https://ikovalevskyi.com/en/blog/gpt-6-3-astra-privacy-keystrokes-pen-eye-protection) | video_read pipeline and mitigations |
| [ExplainX: Reddit typing video (claimed vs. verified)](https://explainx.ai/blog/gpt-6-3-astra-reads-typing-from-phone-video-reddit-test-audio-claimed-vs-verified-december-2026) | Audio vs. video breakdown |
| [OpenAI GPT-6.3 Astra System Card](https://deploymentsafety.openai.com/gpt-6-3-astra/) | Official safety evals & personal data metrics |
| [SMZDM: Pen-shaft tests & "gacha" caveats](https://post.m.smzdm.com/p/am9o23gv/) | Chinese technical roundup |
| [SMZDM: Where acoustic inference fails](https://post.m.smzdm.com/p/arzlk3dz/) | Saad audio ablation & guardrail notes |
| [SMZDM: Pen-shaft mechanism breakdown](https://post.m.smzdm.com/p/a4q68x77/) | Frame tracking + STFT + language priors |
| [SMZDM: Handwriting verification](https://post.m.smzdm.com/p/ae6o6053/) | Cites 木妈 & NFS360 blind protocol |
| [ITavisen (Norsk): PINs, typing & LeBron caveats](https://itavisen.no/2026/12/16/ai-avslorer-pin-koder-passord-personvern/) | Checks blind lip-reading contamination |
| [Chetan Pujari: What Astra picks up from video](https://chetanpujari.substack.com/p/what-gpt-63-astra-can-pick-up-from) | Roundup of shredder & webcam tests |
| [Clash Report: Passcodes, typing, lip reading](https://clashreport.com/world/articles/viral-tests-claim-openai-s-gpt-6-3-astra-can-guess-phone-pins-from-video-oydr88nkjd) | Media roundup |
| [KOCPC (EN): Pen, dice, pupil reflections](https://en.kocpc.com.tw/archives/29371) | Early overview |
| [癫の仁 video audit of viral claims](https://www.bilibili.com/video/BV14Fm2z1E83/) | Audits 3D, dice, and eye reflection claims |
| [Wisely Chen (繁體中文): Enterprise OPSEC](https://ai-coding.wiselychen.com/gpt-6-3-astra-multimodal-side-channel-enterprise-opsec/) | Office security implications |
| [BlockTempo (繁體中文): Eye-reflection risk](https://www.blocktempo.com/gpt-astra-eye-reflection-password-risk-crypto/) | Crypto wallet password discussion |
| [ETtoday (繁體中文): Shredded documents](https://ai.ettoday.net/news/3289903) | Coverage of @thijs demo |
| [Sina: OS/conferencing acoustic defenses](https://k.sina.cn/article_7879848900_1d5acf3c406803e1an.html) | Audio masking discussion |
| [gori.me (日本語): Lip-reading roundup](https://gori.me/it/173913) | Japanese roundup |
| [Qiita (日本語): Benchmark & System Card notes](https://qiita.com/akira_papa_AI/items/8b3e3e0161342c0ac272) | Japanese technical notes |
| [note.com (日本語): 17 X cases](https://note.com/renkon40/n/n1e171208e27c) | Includes JP examples |
| [Pasquale Pillitteri: Pen handwriting tests & limits](https://pasqualepillitteri.it/en/news/43025/gpt-6-3-astra-reads-pen-handwriting-video-tests) | Analysis of early pen-motion demos |
| [36Kr (EN): On the pen-motion trend](https://eu.36kr.com/en/p/4112906624321026) | Overview of Chinese and global pen tests |
| [Wikitree (한국어): Car-audio test](https://www.wikitree.co.kr/articles/1183513) | Korean coverage of @atareh |
| [ExplainX: Phone passcode test (claimed vs. verified)](https://explainx.ai/blog/gpt-6-3-astra-guess-phone-passcode-video-intelligence-test-claimed-vs-verified-december-2026) | Breakdown of n=5 PIN test & lockout limits |
| [Dot the AIs: Acoustic-visual keystroke inference](https://dottheais.com/news/gpt-6-3-astra-acoustic-visual-keystroke-inference-security) | Spacebar segmentation + 2D finger kinematics |
| [Economic Digest (繁體中文): 80% passcode test coverage](https://www.edigest.hk/news/ai-gpt-6-3-astra-cracks-phone-passcodes-via-finger-movements-with-80-percent-accuracy-%E5%8D%B3%E6%99%82%E8%B2%A1%E7%B6%93-2055974/) | Traditional Chinese coverage of the 4/5 PIN demo |
| [China.com (中文): Astra side-channel roundup](https://news.china.com/socialgd/10000169/20261216/50049736.html) | Discusses probability limits and random-input misses |
| [OrcaRouter: Lip-reading vs. attenuated PCM audio](https://www.orcarouter.ai/blog/gpt-6-3-astra-lip-reading-claim) | Argues attenuated audio + priors drive viral lip-reading hits |
| [Computerworld: OpenAI Skydive desktop-stream privacy](https://www.computerworld.com/article/4261810/chatgpts-new-skydive-computer-control-agent-raises-cost-and-privacy-concerns.html) | Ambient screen/mic capture & safety-flag retention exceptions |
| [Reddit (r/ChatGPT): Skydive login & YubiKey restrictions](https://www.reddit.com/r/ChatGPT/comments/1ymnlxp/skydive_restrictions_for_performing_logins/) | User report on Skydive refusing automated logins / YubiKeys |
| [Hacker News: OpenAI Skydive launch & privacy thread](https://news.ycombinator.com/item?id=50895017) | 1,476 comments debating continuous screen/audio streaming |
| [GitHub (ds-kimi/keytremor): MacBook IMU keystroke side-channel](https://github.com/ds-kimi/keytremor) | Non-Astra same-wave 1D CNN accelerometer/gyroscope test |
| [GitHub (OpenBotDetection/ai-privacy-atlas): AI Privacy Atlas](https://github.com/OpenBotDetection/ai-privacy-atlas) | Bilingual 78-record catalog including 25 Astra cases |
| [GitHub (TKasperczyk/jarvis-arc): Skydive WebRTC media-stream analysis](https://github.com/TKasperczyk/jarvis-arc) | Independent Skydive protocol analysis and WebRTC testing; continuous screen/audio transport, not a side-channel accuracy evaluation. |
| [YouTube (@Mark_Kashef): Skydive 18-task macOS sandbox evaluation](https://www.youtube.com/watch?v=PHURcA-M8a8) | 18 sandbox tasks testing Skydive approvals and visible-screen access; includes an uncontrolled approval discrepancy. |
| [Hacker News: Opensky (turn-based alternative to Skydive)](https://news.ycombinator.com/item?id=50920909) | Discussion comparing local/screenshot-based alternatives with Skydive's continuous cloud-streaming architecture; no exploit test. |
| [The Verge: reporter retests the viral clips](https://www.theverge.com/ai-artificial-intelligence/1058449/openai-gpt-astra-surveillance-machine) | Handwriting worked only at high effort; lip reading and passcode missed |
| [Decrypt: from reading lips to guessing PINs](https://decrypt.co/385260/reading-lips-guessing-pins-gpt-6-3-astra-getting-creepy) | Roundup of viral claims, noting which are unverified |
| [21st Century Business Herald: experts on staged demos](https://m.21jingji.com/article/20261218/herald/b2201e702e96b695e0d77ee7fae18713.html) | Dice guessing may be staged; masking strength decides what can be recovered |

## Background papers

| Paper | Authors | Venue | Year | What it shows |
|---|---|---|---|---|
| [A Practical Deep Learning-Based Acoustic Side Channel Attack on Keyboards](https://arxiv.org/abs/2308.01074) | Harrison, Toreini and Mehrnezhad | IEEE EuroS&PW | 2023 | Keystrokes classified from a phone recording |
| [Towards a General Video-based Keystroke Inference Attack](https://www.usenix.org/conference/usenixsecurity23/presentation/yang-zhuolin) | Yang et al. | USENIX Security | 2023 | Typing inferred from hand movement video |
| [HW-Spy: Handwriting Inference by Tracing Pen-Tail Movements](https://rtcl.eecs.umich.edu/rtclweb/publications/) | Huang and Shin | ACM CCS | 2025 | Out-of-frame pen-tail tracking (79.5–84.2% uppercase) |
| [WritingHacker: Audio-based Eavesdropping of Handwriting via Mobile Devices](https://dl.acm.org/doi/10.1145/2971648.2971681) | Yu, Jin and Nahrstedt | ACM UbiComp | 2016 | Handwriting inferred from pen-on-paper sound |
| [Beware, Your Hands Reveal Your Secrets!](https://dl.acm.org/doi/10.1145/2660267.2660360) | Shukla et al. | ACM CCS | 2014 | Mobile PIN inference from hand kinematics |
| [iSpy: Automatic Reconstruction of Typed Input from Compromising Reflections](https://dl.acm.org/doi/10.1145/2046707.2046769) | Raguram et al. | ACM CCS | 2011 | Screen reflections in glasses and eyes |
| [Tempest in a Teapot: Compromising Reflections Revisited](https://doi.org/10.1109/SP.2009.20) | Backes et al. | IEEE S&P | 2009 | Text from reflections on everyday objects |
| [Side Eye](https://arxiv.org/abs/2301.10056) | Long et al. | IEEE S&P | 2023 | Sound recovered from smartphone camera image stream |
| [The Visual Microphone](https://people.csail.mit.edu/mrub/VisualMic/) | Davis et al. | ACM SIGGRAPH | 2014 | Passive sound recovery from high-speed video vibrations |
| [EyeQ: Exploring Corneal Reflection for Mobile Context Sensing](https://arxiv.org/abs/2611.13640) | University of Washington & MSR | arXiv | 2026 | Context inferred from corneal reflections via VLMs |
| [LipNet: End-to-End Sentence-level Lipreading](https://arxiv.org/abs/1611.01599) | Assael et al. | arXiv | 2016 | End-to-end visual speech recognition |
| [VisiSploit: An Optical Covert-Channel to Leak Data through an Air-Gap](https://arxiv.org/abs/1607.03946) | Guri, Zadov and Elovici | arXiv | 2016 | Optical data exfiltration from displays |
| [Listen to Your Key: Towards Acoustics-based Physical Key Inference (SpiKey)](https://dl.acm.org/doi/10.1145/3376897.3377853) | Ramesh, Ramprasad and Han | ACM HotMobile | 2020 | Physical key bitting inferred from insertion acoustics |
| [My Smartphone Knows What You Print](https://dl.acm.org/doi/10.1145/2976749.2978300) | Song et al. | ACM CCS | 2016 | 3D-printed geometry recovered from acoustic/sensor leaks |
| [Fingerprinting Robot Movements via Acoustic Side Channel](https://arxiv.org/abs/2209.10240) | Shah, Ahmed and Nagaraja | arXiv | 2022 | Robot movements classified from smartphone audio |
| [Side-Channel Attacks Survive Noise Cancellation in 3D Printers](https://arxiv.org/abs/2606.13952v2) | Yocam et al. | arXiv | 2026 | Print identification from recording length, sound and vibration under different time controls |
| [Making Sense of Audio Vibration for Liquid Height Estimation in Robotic Pouring](https://arxiv.org/abs/1903.00650) | Liang et al. | arXiv | 2019 | A robot uses sound to control liquid height during pouring, an example of intentional sensing |
| [Introducing GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) | OpenAI | Launch post | 2026 | OpenAI's model launch post |
| [Watch and Crack: Password Inference from Smart-Glasses Video](https://arxiv.org/abs/2609.06539) | Orenbach and Wool | ACM CCS | 2026 | Passwords inferred from smart-glasses video of typing on a phone |
| [Off the Record: Demystifying Multimodal Side-Channel Inference by Frontier Models](https://arxiv.org/abs/2612.29847) | Liu et al. | arXiv | 2026 | A study of 90 publicly reported cases from this list |
| [MotionLeak: Assessing Motion-Based Privacy Leakage in the Age of Multimodal Large Language Models](https://arxiv.org/abs/2612.35017) | Wu and Cong | arXiv | 2026 | The same 20 messages handwritten, typed and spoken, read by three models |
| [PEN-EVAL: A Pen-Trajectory Reasoning Benchmark for Multimodal Agents](https://arxiv.org/abs/2612.44715) | Chen et al. | arXiv | 2026 | 100 words read from pen-barrel motion, five models compared |
| [Big Agent is Watching You: An Empirical Study of Things That Should Probably Not Work](https://arxiv.org/abs/2612.39025) | Xia et al. | arXiv | 2026 | BenchImpossible: 60 side-channel tasks, from electricity meters to snack bags; GPT-6.3 Astra solved 51 at least once in three tries |
| [The Unwritten Benchmark: A New Challenge for Multimodal Machine Learning in Abstract Perceptual Reasoning](https://riri-y.github.io/unwritten-benchmark/) | Yadav, Yilmaz and Yang | CVPR Findings | 2026 | Words from pen sound and hand motion with no ink; people reached 81% letter accuracy on muted video, earlier models about 10% |
