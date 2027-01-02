# Awesome Astra Side Channel

> 镜头没拍到的,模型猜到了。

[English](README.md) | 中文 | [Español](README.es.md) · [网页版](https://sumleo.github.io/awesome-astra-side-channel/) · [数据 (JSON)](data/cases.json) · [全部报道与论文](cases/references.md) · [参与贡献](CONTRIBUTING.md)

GPT-6.3 Astra 于 2026 年 12 月 11 日发布,原生支持视频和音频输入。没过几天,各种「把没拍到的东西猜出来」的测试就开始刷屏:只拍半截笔杆猜出写了什么,听键盘声猜出打了什么,只拍手机背面猜出锁屏密码。

## 直接看测试

<!-- showcase:start (written by scripts/build_showcase.py, do not edit by hand) -->

**原视频。** 点封面跳到原帖看视频。在[网页版](https://sumleo.github.io/awesome-astra-side-channel/#watch)里,141 条测试中有 56 条可以直接播放。

<table>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/hqmank/status/2131982229488492833"><img src="https://pbs.twimg.com/amplify_video_thumb/2131981699231997952/img/FJKZTQfL9HYFKaRy.jpg" width="100%" alt="原视频封面:只看半截笔杆猜出 &quot;Hello World&quot;"></a><br>
<b><a href="cases/handwriting.md#kai-hello-world">只看半截笔杆猜出 &quot;Hello World&quot;</a></b><br>
<sub>▶ <a href="https://x.com/hqmank/status/2131982229488492833">去 X 看原视频</a> · 0:08 · 猜中 &quot;Hello World&quot; 含大小写(字大且写得慢)</sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/Intelligence_ai/status/2132995321836052915"><img src="https://pbs.twimg.com/amplify_video_thumb/2132995235936628736/img/ArmXB97lpdgHe3Q1.jpg" width="100%" alt="原视频封面:五段视频,屏幕完全遮住猜手机密码"></a><br>
<b><a href="cases/passcode.md#intelligence-phone-pin">五段视频,屏幕完全遮住猜手机密码</a></b><br>
<sub>▶ <a href="https://x.com/Intelligence_ai/status/2132995321836052915">去 X 看原视频</a> · 0:30 · 十次内:Astra 4/5,Neon 1/5,Opus 0/5</sub>
</td>
<td width="33%" valign="top">
<a href="https://x.com/weiyux2021/status/2132494564850282712"><img src="https://pbs.twimg.com/amplify_video_thumb/2132494320624336896/img/c9WB8NwAQafFia0e.jpg" width="100%" alt="原视频封面:听声猜骰盅点数(1 次命中 vs. 多方翻车)"></a><br>
<b><a href="cases/sound-alone.md#dice-under-cup">听声猜骰盅点数(1 次命中 vs. 多方翻车)</a></b><br>
<sub>▶ <a href="https://x.com/weiyux2021/status/2132494564850282712">去 X 看原视频</a> · 0:50 · 原片猜中;TVBS、凰家、9 万次模拟等多方翻车</sub>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/trackoor/status/2132669826766414203"><img src="https://pbs.twimg.com/amplify_video_thumb/2132669175235809280/img/YPoo4bquBa92Vlu-.jpg" width="100%" alt="原视频封面:白纸挡住摄像头还原屏幕"></a><br>
<b><a href="cases/reflections-and-light.md#trackoor-paper-webcam">白纸挡住摄像头还原屏幕</a></b><br>
<sub>▶ <a href="https://x.com/trackoor/status/2132669826766414203">去 X 看原视频</a> · 0:15 · 还原 2×2 网格并在 78 秒认出视频</sub>
</td>
<td width="33%" valign="top">
<a href="https://www.youtube.com/watch?v=6p_uQrRhAF8"><img src="https://i.ytimg.com/vi/6p_uQrRhAF8/maxresdefault.jpg" width="100%" alt="原视频封面:通话背景音里听出打麻将"></a><br>
<b><a href="cases/sound-alone.md#raychui-mahjong-call">通话背景音里听出打麻将</a></b><br>
<sub>▶ <a href="https://www.youtube.com/watch?v=6p_uQrRhAF8">去 YouTube 看原视频</a> · 28 秒内从音频认出麻将声</sub>
</td>
<td width="33%" valign="top">
<a href="https://www.bilibili.com/video/BV1ScCyzaEKE/"><img src="https://i1.hdslb.com/bfs/archive/86e9dcd3c0aedc86e982e1c006a90a19c269d2a0.jpg@640w_360h_1c.jpg" width="100%" alt="原视频封面:A/B/C/D 四选一,三种输入条件"></a><br>
<b><a href="cases/handwriting.md#nfs360-abcd">A/B/C/D 四选一,三种输入条件</a></b><br>
<sub>▶ <a href="https://www.bilibili.com/video/BV1ScCyzaEKE/">去 B 站 看原视频</a> · 1:01 · 三路均 10/10(四选一,单人一轮)</sub>
</td>
</tr>
</table>

**没有视频的,用动画示意。** 这些测试只发了帖子或文章,没有视频。动画是按原帖写的做法和结果为本列表画的,不是实拍。

<table>
<tr>
<td width="50%" valign="top">
<a href="cases/typing.md#thereal4982-typing"><img src="assets/demos/thereal4982-typing.zh.gif" width="100%" alt="示意动画:镜头只拍到打字的手,键盘在画面外,但录到了键盘声。模型猜对了一句话,随机字母没猜对。"></a><br>
<b><a href="cases/typing.md#thereal4982-typing">手机拍打字,键盘不入镜</a></b><br>
<sub>示意动画 · <a href="https://www.reddit.com/r/OpenAI/comments/1yj4jm9/">原帖</a> · 靠声音答出单词;随机字符基本失败</sub>
</td>
<td width="50%" valign="top">
<a href="cases/lip-reading.md#volkov-podcast-lip"><img src="assets/demos/volkov-podcast-lip.zh.gif" width="100%" alt="示意动画:一段静音的说话视频,一共 184 个词。模型自己只读对 15 个(8.2%);调用 4 个读唇工具后读对 132 个(71.7%)。"></a><br>
<b><a href="cases/lip-reading.md#volkov-podcast-lip">拿自己的 52 秒播客片段做静音盲测</a></b><br>
<sub>示意动画 · <a href="https://www.tokenpost.com/news/technology/76517">原帖</a> · 纯模型 8.2% → 调 4 个开源模型后 71.7%</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="cases/pixelation.md#coolfan-v2ex-mosaic"><img src="assets/demos/coolfan-v2ex-mosaic.zh.gif" width="100%" alt="示意动画:一个被打码的 4 位数,旁边有一个同字体、没打码的数字。模型从 0000 起把每个数都打一遍码再比对,直到吻合:7392。"></a><br>
<b><a href="cases/pixelation.md#coolfan-v2ex-mosaic">3 分钟还原 4 位数字马赛克</a></b><br>
<sub>示意动画 · <a href="https://www.v2ex.com/t/1264816">原帖</a> · 约 3 分钟还原 4 位数(1 万种组合)</sub>
</td>
<td width="50%" valign="top">
<a href="cases/cards-and-objects.md#zimubang-cut-deck"><img src="assets/demos/zimubang-cut-deck.zh.gif" width="100%" alt="示意动画:一副顺序已知的牌在镜头前被切了一次。模型说最上面是红桃 8(第 16 张),实际是黑桃 10(第 11 张)。"></a><br>
<b><a href="cases/cards-and-objects.md#zimubang-cut-deck">切牌猜顶牌</a></b><br>
<sub>示意动画 · <a href="https://www.zhihu.com/question/2079054472190469850/answer/2116322388166165958">原帖</a> · 猜错(红桃 8 vs. 实际黑桃 10)</sub>
</td>
</tr>
</table>

看到这里没收录的测试?[提交上来](../../issues/new/choose)。

<!-- showcase:end -->

## 一览

![信号链路与案例分布](assets/overview.svg)

<!-- glance:start (written by scripts/build_tables.py, do not edit by hand) -->

| 类别 | 隐藏了什么 | 条目数 | 小结 | 详情页 |
|---|---|---:|---|---|
| [手写与画画](#handwriting) | 笔尖和纸面 | 39 | 慢写大字、常见短语能猜中;嘈杂环境、英文连笔或潦草字迹常翻车。两项对照测试里,Astra 看静音视频读对 93/100 个单词和 15/20 条消息;只听声音时,一项测试对了 11/20 个单词,另一项几乎还原不出。 | [handwriting.md](cases/handwriting.md) |
| [打字](#typing) | 键盘与屏幕 | 21 | 主要靠键盘声音加语言先验填空;遇到随机字符或换键盘后明显失效。有主播的可见打字被拿来训练、还原清屏后的部分。 | [typing.md](cases/typing.md) |
| [手机密码](#passcode) | 手机屏幕与锁屏密码 | 5 | 一组 5 段视频的测试十次内猜中 4 段,方法未公开;The Verge 复测先遭拒绝,之后近乎乱猜。 | [passcode.md](cases/passcode.md) |
| [读唇](#lip-reading) | 音轨(静音视频) | 22 | 纯模型约 8% 到一半;借助外部读唇工具才到 72–86%。许多热门片段没有原声可核对。 | [lip-reading.md](cases/lip-reading.md) |
| [光线、反光与遮挡的摄像头](#reflections-and-light) | 镜头外的屏幕或被遮挡的画面 | 6 | 隔着白纸靠透光认出过一部电影和一段 YouTube 视频;眼球反光读字要约 100 磅大字,镜片反光猜密码只有一次未经核对的演示。 | [reflections-and-light.md](cases/reflections-and-light.md) |
| [马赛克与遮挡文字](#pixelation) | 被打码的文字与数字 | 7 | 靠同字体重打码穷举短数字或已知文案有效;遇冷门聊天或色块过小即失效,纯黑色块挡住了。 | [pixelation.md](cases/pixelation.md) |
| [只听声音](#sound-alone) | 完整现场(纯音频或遮挡骰盅) | 12 | 对发动机异响、麻将声、>=350 毫秒回声定位表现较稳;听声猜骰子多数测试翻车,一条 15 中 10 的说法从未拍到揭盖。 | [sound-alone.md](cases/sound-alone.md) |
| [牌局与遮挡物](#cards-and-objects) | 牌面与握在手里的物体 | 7 | 切牌实测猜错;走红的围棋猜先视频在简介中自注为趣味演绎而非实测,轮盘预测只有一次且有剪辑。 | [cards-and-objects.md](cases/cards-and-objects.md) |
| [心率、情绪与说谎](#pulse-and-emotion) | 心率与内心状态 | 6 | 一次心率读数与智能手表相差 5 次/分,另一次没有对照数据;访谈测谎画面没有标准答案可核对。 | [pulse-and-emotion.md](cases/pulse-and-emotion.md) |
| [同一波热度,但不算侧信道](#same-wave) | 证据直接可见(碎纸片或照片定位) | 16 | 碎纸拼图依赖人工摊平无重叠;多条热门定位视频注明经过艺术化演绎,还有人凭照片重建了钥匙。 | [same-wave.md](cases/same-wave.md) |

<!-- glance:end -->

<a id="model-loop"></a>
## 模型要一直参与

<!-- model-loop:start (written by scripts/build_tables.py, do not edit by hand) -->

每段新的录像或录音都要交给模型吗?每条测试按来源报告的做法标注。这个标注不评价结果是否可靠。

| 标注 | 含义 | 条数 | 例子 |
|---|---|---:|---|
| 是 | 模型直接看或听这段录像/录音并给出答案,来源没有提到为得出答案而写代码或调用其他工具。 | 104 | [靠手部动作和笔尖摩擦声猜字](cases/handwriting.md#saad-pen-ablation) · [手机拍打字,键盘不入镜](cases/typing.md#thereal4982-typing) · [五段视频,屏幕完全遮住猜手机密码](cases/passcode.md#intelligence-phone-pin) |
| 是,借助代码或工具 | 得出答案时,除了模型还用了代码或其他软件(如读唇模型、模拟程序、转写服务、网页搜索);没有发布可复用的工具。 | 25 | [主播在记事本打字,后半段清屏](cases/typing.md#ttolsam-chzzk-notepad) · [拿自己的 52 秒播客片段做静音盲测](cases/lip-reading.md#volkov-podcast-lip) · [看白纸上的反光猜电影](cases/reflections-and-light.md#paper-flicker-movie) |
| 是,经由应用 | 有人把测试做成了应用或服务,但应用仍把每段录像/录音发给模型。 | 1 | [听发动机声音诊断车辆故障](cases/sound-alone.md#atareh-car-audio) |
| 否 | 已发布的代码或方法可以不经模型处理新的录像/录音;代码本身可能是借助模型写的。 | 11 | [从 Astra 蒸馏出的开源声学解码工具](cases/typing.md#rocketeee-decoder) · [16 条自制火车票碎纸拼图](cases/same-wave.md#chasheng-16-strips) · [18 段静音视频:单独词错率 66%,配合 Auto-AVSR 为 15%](cases/lip-reading.md#lipreadpro-18-clips) |

每段新的录像或录音都要交给模型的测试:130 条,共 141 条。

<!-- model-loop:end -->

## 实测案例

<!-- cases:start (written by scripts/build_tables.py, do not edit by hand) -->

<a id="handwriting"></a>
### 手写与画画

慢写大字、常见短语能猜中;嘈杂环境、英文连笔或潦草字迹常翻车。两项对照测试里,Astra 看静音视频读对 93/100 个单词和 15/20 条消息;只听声音时,一项测试对了 11/20 个单词,另一项几乎还原不出。

| 测试 | 输入 | 结果与局限 | [模型要一直参与](#model-loop) |
|---|---|---|---|
| [靠手部动作和笔尖摩擦声猜字](https://x.com/saad_im5/status/2131861614479769869) · [详情](cases/handwriting.md#saad-pen-ablation) | 笔杆 + 声音 | 有声 5/5;据报道消声后掉到 1/5 | 是 |
| [只看半截笔杆猜出 "Hello World"](https://x.com/hqmank/status/2131982229488492833) · [详情](cases/handwriting.md#kai-hello-world) | 笔杆 + 声音 | 猜中 "Hello World" 含大小写(字大且写得慢) | 是 |
| [猜出 "I'm better than Claude" 并重绘笔迹](https://x.com/techguyver/status/2131599554143510807) · [详情](cases/handwriting.md#techguyver-better-than-claude) | 笔杆 + 声音 | 还原英文短句并重绘笔迹 | 是 |
| [从手和笔动作推断字母与图画](https://x.com/skalskip92/status/2132156440534270400) · [详情](cases/handwriting.md#skalski-stick-letters) | 手部与笔杆动作 | 演示猜中字和简笔画(无准确率) | 是 |
| [用 2019 年旧视频猜梅根手写内容](https://x.com/skalskip92/status/2132499277264105716) · [详情](cases/handwriting.md#skalski-meghan-markle) | 2019 年公开旧片 | 无原件核对;未获当事人同意 | 是 |
| [铅笔涂鸦火柴人(自评 90/100)](https://x.com/UniverseIce/status/2132086979034767730) · [详情](cases/handwriting.md#ice-stick-figure) | 半截铅笔 | 还原主体五官;漏画眉毛和头发 | 是 |
| [A/B/C/D 四选一,三种输入条件](https://www.bilibili.com/video/BV1ScCyzaEKE/) · [详情](cases/handwriting.md#nfs360-abcd) | 三路各 10 题 | 三路均 10/10(四选一,单人一轮) | 是 |
| [挡住笔尖写九个汉字,对六个](https://zhuanlan.zhihu.com/p/2116216345616504767) · [详情](cases/handwriting.md#maosan-9-chars) | 34 秒视频,无提示 | 9 字对 6 字;语义补全偏题 | 是 |
| [记者实测:31 分钟猜出「第一财经」](https://www.yicai.com/news/103484142.html) · [详情](cases/handwriting.md#yicai-31min) | 10 秒视频 + 声音 | 31 分钟 4 字全对;嘈杂环境会降准 | 是 |
| [36 氪实测:唐诗猜中,英文连笔失手](https://www.kocpc.com.tw/archives/707409) · [详情](cases/handwriting.md#appso-poem-vs-cursive) | 笔杆 + 声音 | 名诗猜中;连笔英文漏掉前半句 | 是 |
| [潦草字迹极限测试:Astra 对比 Gemini 与 Qwen4](https://www.bilibili.com/video/BV1r5CyzXEH4/) · [详情](cases/handwriting.md#dycsrl-cross-model) | 潦草字迹视频 | Astra 耗时 1.5 小时;Gemini 与 Qwen4 也能接近 | 是 |
| [三次完整失手:蔡蔡TV、TVBS 与七际_Sun](https://news.tvbs.com.tw/life/4065744) · [详情](cases/handwriting.md#caicai-tvbs-qiji-misses) | 笔杆 + 声音 | 四字全错(蔡蔡TV);答非所问(TVBS);失手(七际_Sun) | 是 |
| [The Verge 实测:手写只在高推理强度下成功](https://www.theverge.com/ai-artificial-intelligence/1058449/openai-gpt-astra-surveillance-machine) · [详情](cases/handwriting.md#verge-hart-handwriting) | 手和笔,看不到本子 | 高强度逐字还原;中等强度差得远 | 是 |
| [只听笔声猜 20 个随机单词:对 11 个](https://strangemodels.com/handwriting/) · [详情](cases/handwriting.md#strangemodels-pen-sound) | 笔声 + 字母样本 | 随机单词 11/20;陌生人的句子全对 | 是,借助代码或工具 |
| [PEN-EVAL:看笔杆猜 100 个单词,五个模型对比](https://arxiv.org/abs/2612.44715) · [详情](cases/handwriting.md#pen-eval-100-words) | 100 段视频,只露笔杆 | Astra 静音 93/100,有声 84/100;其余为 0 | 是,借助代码或工具 |
| [MotionLeak:五人手写 20 条消息,看不到纸面](https://arxiv.org/abs/2612.35017) · [详情](cases/handwriting.md#motionleak-handwriting) | 20 条消息,手 + 笔杆 | 静音视频 15/20 全对;只听声音近乎为零 | 是 |

+ 另有 23 条同类测试与补充记录见 [cases/handwriting.md](cases/handwriting.md)。

<a id="typing"></a>
### 打字

主要靠键盘声音加语言先验填空;遇到随机字符或换键盘后明显失效。有主播的可见打字被拿来训练、还原清屏后的部分。

| 测试 | 输入 | 结果与局限 | [模型要一直参与](#model-loop) |
|---|---|---|---|
| [手机拍打字,键盘不入镜](https://www.reddit.com/r/OpenAI/comments/1yj4jm9/) · [详情](cases/typing.md#thereal4982-typing) | 手部视频 + 键盘声 | 靠声音答出单词;随机字符基本失败 | 是 |
| [只给打字录音猜中文内容](https://x.com/op7418/status/2132000510773432730) · [详情](cases/typing.md#op7418-typing-audio) | 纯录音 | 本人猜中;朋友同录音失败,改用同提示词后部分猜中 | 是 |
| [23 秒公开录音盲测:Astra 对比 GLM 5.4 Max](https://github.com/menzi11/my-keyboard-snitched) · [详情](cases/typing.md#menzi11-public-wav) | 23 秒公开 WAV | 猜中古诗;GLM 47 分钟未中;非古诗 Ultra 字数也错 | 是 |
| [Astra 对比 Claude 听键声猜古诗](https://linux.do/t/topic/3362295) · [详情](cases/typing.md#andsomer-astra-vs-claude) | 打字录音 | Astra 猜中,Claude 没猜中(无试次) | 是 |
| [机械键盘录音与绕过安全护栏](https://www.ithome.com/1/043/143.htm) · [详情](cases/typing.md#linan-guardrail-bypass) | 机械键盘录音 | 接近全文;沟通约 6 分钟绕过初始拒绝 | 是 |
| [48 秒手机键盘声,听出两轮退格删除](https://www.bilibili.com/video/BV1juUGzvEvh/) · [详情](cases/typing.md#ajiang-backspace-audio) | 48 秒手机录音 | 识别两轮删除;大小写与标点有误 | 是 |
| [给提示词与不给提示词的打字对比](https://www.bilibili.com/video/BV19pCQzhE14/) · [详情](cases/typing.md#qimaomao-hinted-sentences) | 录音 + 部分提示 | 作者坦白存在提示与上下文惯性 | 是 |
| [从 Astra 蒸馏出的开源声学解码工具](https://github.com/rocketeee/acoustic-keystroke-decoder) · [详情](cases/typing.md#rocketeee-decoder) | 106 键 + 76 键录音 | 106 键 Top-1 84.7%;防背诵盲测 86.1% | 否 |
| [主播在记事本打字,后半段清屏](https://www.ajunews.com/view/20261218145252090) · [详情](cases/typing.md#ttolsam-chzzk-notepad) | 按键声 + 前半段可见文字 | 自测首选命中 78.0%;清屏部分几乎全部还原 | 是,借助代码或工具 |
| [MotionLeak:近距与隔几米拍 20 条打字消息](https://arxiv.org/abs/2612.35017) · [详情](cases/typing.md#motionleak-typing) | 20 条消息,手 + 键盘声 | 2-3 米外 10/20 全对;只听声音 2/20 | 是 |
| [听真实笔记本键盘声还原 307 个字符](https://maxintel.org/astra-viral-osint-demos-tested-2026.html) · [详情](cases/typing.md#maxintel-laptop-307) | 5 分钟有标注 + 48 秒无标注录音 | 有标注练习录音,307/307 字符全对 | 否 |

+ 另有 10 条同类测试与补充记录见 [cases/typing.md](cases/typing.md)。

<a id="passcode"></a>
### 手机密码

一组 5 段视频的测试十次内猜中 4 段,方法未公开;The Verge 复测先遭拒绝,之后近乎乱猜。

| 测试 | 输入 | 结果与局限 | [模型要一直参与](#model-loop) |
|---|---|---|---|
| [五段视频,屏幕完全遮住猜手机密码](https://x.com/Intelligence_ai/status/2132995321836052915) · [详情](cases/passcode.md#intelligence-phone-pin) | 5 段拍手机背面的视频 | 十次内:Astra 4/5,Neon 1/5,Opus 0/5 | 是 |
| [The Verge 实测:先拒绝,后近乎乱猜](https://www.theverge.com/ai-artificial-intelligence/1058449/openai-gpt-astra-surveillance-machine) · [详情](cases/passcode.md#verge-hart-passcode) | 仿照走红视频的片段 | 先拒绝,后随机或置信度不超过 5% | 是 |

+ 另有 3 条同类测试与补充记录见 [cases/passcode.md](cases/passcode.md)。

<a id="lip-reading"></a>
### 读唇

纯模型约 8% 到一半;借助外部读唇工具才到 72–86%。许多热门片段没有原声可核对。

| 测试 | 输入 | 结果与局限 | [模型要一直参与](#model-loop) |
|---|---|---|---|
| [拿自己的 52 秒播客片段做静音盲测](https://www.tokenpost.com/news/technology/76517) · [详情](cases/lip-reading.md#volkov-podcast-lip) | 52 秒静音视频(184 词) | 纯模型 8.2% → 调 4 个开源模型后 71.7% | 是,借助代码或工具 |
| [90 个字猜中 40 个(调用了工具)](https://x.com/op7418/status/2132015279509328183) · [详情](cases/lip-reading.md#op7418-40-of-90) | 静音视频 + 工具 | 90 字对 40 字,调用了外部工具 | 是,借助代码或工具 |
| [步行者队场边情侣读唇](https://x.com/alexmichael/status/2132910727107080670) · [详情](cases/lip-reading.md#pacers-couple) | 热门无声片段 | 对话早已见报,无法排除记忆泄露 | 是 |
| [2024 年詹姆斯场边视频读唇](https://x.com/thekriskay/status/2132498722500083835) · [详情](cases/lip-reading.md#kriskay-lebron) | 2024 年旧热门片 | 2024 年已公开解读;盲测失效 | 是 |
| [自称无声读唇 100% 准确,后撤回](https://x.com/calebfoundry/status/2132211633027961219) · [详情](cases/lip-reading.md#caleb-retraction) | 自称静音片段 | 已澄清:实为外部语音转录服务生成 | 是,借助代码或工具 |
| [静音电影片段的中文方言读唇](https://www.bilibili.com/video/BV1zjUuzAE9D/) · [详情](cases/lip-reading.md#chinese-dialect-lip) | 静音电影名场面 | 名场面命中(存在记忆先验) | 是 |
| [The Verge 实测:读自己静音念的台词](https://www.theverge.com/ai-artificial-intelligence/1058449/openai-gpt-astra-surveillance-machine) · [详情](cases/lip-reading.md#verge-hart-lip-miss) | 自己的静音片段 | 猜成「意大利面」,置信度很低 | 是 |
| [35 秒静音自拍:借助外部模型读对 102 词中的 88 个](https://creatormagic.ai/blog/gpt-6-3-astra-video-audio-tests/) · [详情](cases/lip-reading.md#creatormagic-lip-tools) | 自己的 35 秒静音片段 | 借助外部读唇模型读对 88/102 词(86%) | 是,借助代码或工具 |
| [18 段静音视频:单独词错率 66%,配合 Auto-AVSR 为 15%](https://lipreadpro.com/blog/how-to-read-lips-with-gpt-6-3-astra) · [详情](cases/lip-reading.md#lipreadpro-18-clips) | 18 段静音视频,564 词 | 词错率:单独 66%,配合读唇模型 15% | 否 |
| [MotionLeak:20 条静音消息,一条都没还原](https://arxiv.org/abs/2612.35017) · [详情](cases/lip-reading.md#motionleak-lip-miss) | 20 条消息,静音口型 | 三个模型都是 0/20 | 是 |

+ 另有 12 条同类测试与补充记录见 [cases/lip-reading.md](cases/lip-reading.md)。

<a id="reflections-and-light"></a>
### 光线、反光与遮挡的摄像头

隔着白纸靠透光认出过一部电影和一段 YouTube 视频;眼球反光读字要约 100 磅大字,镜片反光猜密码只有一次未经核对的演示。

| 测试 | 输入 | 结果与局限 | [模型要一直参与](#model-loop) |
|---|---|---|---|
| [看白纸上的反光猜电影](https://www.bilibili.com/video/BV1tcUuz5Emt/) · [详情](cases/reflections-and-light.md#paper-flicker-movie) | 36 秒白纸光影 + 片单 | 从 250 部候选片单中猜中电影 | 是,借助代码或工具 |
| [从眼球反光读屏幕文字](https://x.com/DoctorYev/status/2132540568379220366) · [详情](cases/reflections-and-light.md#doctoryev-eye-reflection) | 近距离眼球反光 | 仅 3–11% 模拟猜测;他人复现 0 字符命中 | 是 |
| [白纸挡住摄像头还原屏幕](https://x.com/trackoor/status/2132669826766414203) · [详情](cases/reflections-and-light.md#trackoor-paper-webcam) | 白纸遮挡摄像头 | 还原 2×2 网格并在 78 秒认出视频 | 是 |
| [从眼镜片反光猜出六位密码](https://www.bilibili.com/video/BV1uJmmzQEJk/) · [详情](cases/reflections-and-light.md#liushu-glasses-passcode) | 镜片反光,手机背对镜头 | UP 主称六位全对 | 是 |
| [眼球反光里的六位数,三种大小](https://maxintel.org/astra-viral-osint-demos-tested-2026.html) · [详情](cases/reflections-and-light.md#maxintel-eye-reflection) | 3 张眼部特写 | 2/3 全对;最小的错 2 位 | 是 |

+ 另有 1 条同类测试与补充记录见 [cases/reflections-and-light.md](cases/reflections-and-light.md)。

<a id="pixelation"></a>
### 马赛克与遮挡文字

靠同字体重打码穷举短数字或已知文案有效;遇冷门聊天或色块过小即失效,纯黑色块挡住了。

| 测试 | 输入 | 结果与局限 | [模型要一直参与](#model-loop) |
|---|---|---|---|
| [3 分钟还原 4 位数字马赛克](https://www.v2ex.com/t/1264816) · [详情](cases/pixelation.md#coolfan-v2ex-mosaic) | 马赛克 + 同字体 "4" | 约 3 分钟还原 4 位数(1 万种组合) | 是,借助代码或工具 |
| [微信马赛克:穷举 40 万次 vs. 冷门消息](https://www.theblockbeats.info/flash/383098) · [详情](cases/pixelation.md#shougongchuan-wechat-400k) | 微信打码截图 | 常用对话还原成功;冷门消息多次漏猜或放弃 | 是,借助代码或工具 |
| [公开宣传文案 vs. 一小排灰格子](https://www.bilibili.com/video/BV1NTUuzgEcF/) · [详情](cases/pixelation.md#xiaoyu-ad-vs-gray) | 两张打码图 | 灰格子拒答;公开文案还原 24 字 | 是 |
| [微信打码截图:30 行漏了 7 行](https://www.bilibili.com/video/BV1juUGzvEvh/) · [详情](cases/pixelation.md#ajiang-wechat-30-lines) | 30 行打码聊天图 | 猜中 VibeBar;30 行漏 7 行 | 是 |
| [四种打码对比,纯黑色块没被破](https://ai.codefather.cn/resource/learn/2133537704267296770) · [详情](cases/pixelation.md#yupi-four-redactions) | 马赛克、模糊、马克笔、黑块 | 四种码破了三种;纯黑色块没破 | 是,借助代码或工具 |
| [打码聊天截图:三次失败后 22 分钟还原](https://news.qq.com/rain/a/20261218A092RR00) · [详情](cases/pixelation.md#yicai-chat-mosaic) | 全部打码 vs. 部分打码 | 全打码失败;部分打码约 22 分钟还原 | 是 |

+ 另有 1 条同类测试与补充记录见 [cases/pixelation.md](cases/pixelation.md)。

<a id="sound-alone"></a>
### 只听声音

对发动机异响、麻将声、>=350 毫秒回声定位表现较稳;听声猜骰子多数测试翻车,一条 15 中 10 的说法从未拍到揭盖。

| 测试 | 输入 | 结果与局限 | [模型要一直参与](#model-loop) |
|---|---|---|---|
| [听声猜骰盅点数(1 次命中 vs. 多方翻车)](https://x.com/weiyux2021/status/2132494564850282712) · [详情](cases/sound-alone.md#dice-under-cup) | 摇骰盅音视频 | 原片猜中;TVBS、凰家、9 万次模拟等多方翻车 | 是,借助代码或工具 |
| [听倒水声判断水量](https://www.bilibili.com/video/BV1cWUwzLEv5/) · [详情](cases/sound-alone.md#compass-water-volume) | 倒水录音 | 估 200 与 240 mL(实际约 200 与 250 mL) | 是 |
| [听声辨热水](https://www.bilibili.com/video/BV1E7UTzREje/) · [详情](cases/sound-alone.md#quanquan-hot-water) | 倒水录音 | 单条视频测倒水声辨冷热 | 是 |
| [用 56 秒纯声音写代码重建场景](https://x.com/lawery_rolin/status/2131565952256930149) · [详情](cases/sound-alone.md#lawery-56s-scene) | 56 秒纯声音 | 生成对比动画(未评分) | 是 |
| [听发动机声音诊断车辆故障](https://x.com/atareh/status/2132229301802295714) · [详情](cases/sound-alone.md#atareh-car-audio) | 6 段故障车音频 | 5/6 首猜命中(仅 2 例拆解确认) | 是,经由应用 |
| [纯音频回声定位走迷宫](https://www.reddit.com/r/OpenAI/comments/1yjkq04/63astra_can_navigate_using_echolocation/) · [详情](cases/sound-alone.md#reddit-echolocation) | 脉冲与回声录音 | >=350 毫秒回声可定位;<200 毫秒失效 | 是 |
| [通话背景音里听出打麻将](https://www.youtube.com/watch?v=6p_uQrRhAF8) · [详情](cases/sound-alone.md#raychui-mahjong-call) | 通话 + 微弱背景音 | 28 秒内从音频认出麻将声 | 是 |
| [敲桌面「弹琴」认曲目与错音](https://c.m.163.com/news/a/LE9L1P2600097U7T.html) · [详情](cases/sound-alone.md#kazike-desk-piano) | 敲桌面节奏 | 猜出曲目并还原末尾错音 | 是 |
| [骰盅猜点:3 段视频,5 人各用智能体预测](https://x.com/osgood001/status/2132872642919358789) · [详情](cases/sound-alone.md#osgood-dice-3x5) | 3 段不含揭盖的视频 | 自称 15 次中约 10 次正确 | 是,借助代码或工具 |

+ 另有 3 条同类测试与补充记录见 [cases/sound-alone.md](cases/sound-alone.md)。

<a id="cards-and-objects"></a>
### 牌局与遮挡物

切牌实测猜错;走红的围棋猜先视频在简介中自注为趣味演绎而非实测,轮盘预测只有一次且有剪辑。

| 测试 | 输入 | 结果与局限 | [模型要一直参与](#model-loop) |
|---|---|---|---|
| [切牌猜顶牌](https://www.zhihu.com/question/2079054472190469850/answer/2116322388166165958) · [详情](cases/cards-and-objects.md#zimubang-cut-deck) | 牌序 + 切牌视频 | 猜错(红桃 8 vs. 实际黑桃 10) | 是 |
| [洗牌 23 轮追踪牌序](https://www.bilibili.com/video/BV1i5UAzgExr/) · [详情](cases/cards-and-objects.md#zheryouliao-23-shuffle) | 23 轮洗牌视频 | 称倒推出牌序(未独立核实) | 是 |
| [围棋猜先(单双数演绎视频)](https://www.bilibili.com/video/BV1o6UMzoEea/) · [详情](cases/cards-and-objects.md#yike-go-nigiri) | 握拳视频 | 简介自注趣味演绎,非实测 | 是 |
| [轮盘提前 4 秒报出落点](https://x.com/SkadooshGG/status/2133117615078072695) · [详情](cases/cards-and-objects.md#skadoosh-roulette) | 一次轮盘旋转 | 报出红 34;只有一次,且有剪辑 | 是 |

+ 另有 3 条同类测试与补充记录见 [cases/cards-and-objects.md](cases/cards-and-objects.md)。

<a id="pulse-and-emotion"></a>
### 心率、情绪与说谎

一次心率读数与智能手表相差 5 次/分,另一次没有对照数据;访谈测谎画面没有标准答案可核对。

| 测试 | 输入 | 结果与局限 | [模型要一直参与](#model-loop) |
|---|---|---|---|
| [从 4K 面部视频读心率](https://creatormagic.ai/blog/gpt-6-3-astra-video-audio-tests/) · [详情](cases/pulse-and-emotion.md#creatormagic-heart-rate) | 4K 面部视频 | 77 次/分;393 次读数中 113 次通过自检 | 是 |
| [从说话视频读心率:73,手表显示 78](https://m.dailyhunt.in/news/india/english/the+telegraph-epaper-thtlgrph/we+put+openais+gpt63+astra+to+the+test+on+pulse+handwriting+and+lip+reading+does+it+trip+up-newsid-n737192186) · [详情](cases/pulse-and-emotion.md#telegraph-pulse-watch) | 自己说话的视频 | 73 次/分,手表为 78 | 是 |

+ 另有 4 条同类测试与补充记录见 [cases/pulse-and-emotion.md](cases/pulse-and-emotion.md)。

<a id="same-wave"></a>
### 同一波热度,但不算侧信道

碎纸拼图依赖人工摊平无重叠;多条热门定位视频注明经过艺术化演绎,还有人凭照片重建了钥匙。

| 测试 | 输入 | 结果与局限 | [模型要一直参与](#model-loop) |
|---|---|---|---|
| [P-4 级碎纸机四份文件复原](https://x.com/thijs/status/2132926162313920640) · [详情](cases/same-wave.md#thijs-shredder) | 平铺俯拍图 | 20 分钟拼回 4 份(剪辑版);他人复测需补特写 | 是 |
| [萨姆·奥尔特曼碎纸简历(41 分钟,底栏拼反)](https://c.m.163.com/news/a/LE9L1P2600097U7T.html) · [详情](cases/same-wave.md#kazike-altman-resume) | 摊平碎纸(备料 30 分钟) | 41 分钟拼出但最底两栏顺序拼反 | 是 |
| [16 条自制火车票碎纸拼图](https://www.youtube.com/watch?v=Vxv6zkmdtyc) · [详情](cases/same-wave.md#chasheng-16-strips) | 16 条干净纸条 | 本地复现解释平铺拼图原理 | 否 |
| [撕碎的纸条拼图(Gemini 3)](https://www.youtube.com/watch?v=yyZWQ8q6l4M) · [详情](cases/same-wave.md#spacekangaroo-gemini-torn) | 4 片 vs. 6 片碎纸 | 4 片猜中;6 片连错两次 | 是 |
| [缅甸无人机视频定位](https://x.com/Asia_Intel/status/2131853420709793890) · [详情](cases/same-wave.md#asiaintel-myanmar-drone) | 19 秒视频 + 配文 | 自称误差 25 米;配文缩小了范围 | 是 |
| [四张从未公开的照片定位](https://www.bilibili.com/video/BV1GTUKzkE3R/) · [详情](cases/same-wave.md#matiks-four-photos) | 4 张未公开照片 | 称 4 张全部定位成功 | 是 |
| [芬兰往返瑞典轮渡照片定位](https://www.bilibili.com/video/BV1EbmDzGEpE/) · [详情](cases/same-wave.md#chaoyang-ferry-photo) | 轮渡实拍照片 | 称定位出轮渡位置 | 是 |
| [经艺术演绎的定位与航班视频免责声明](https://www.bilibili.com/video/BV1Z1UgzwERV/) · [详情](cases/same-wave.md#dramatized-geo-disclaimers) | 热门定位与航班视频 | 简介自注画面为艺术化演绎 | 是 |
| [凭照片重建钥匙并 3D 打印](https://x.com/skalskip92/status/2133621869232160816) · [详情](cases/same-wave.md#skalski-key-blender) | 自家钥匙的照片 | 自称打印件能开锁 | 是,借助代码或工具 |
| [FBI 公开的爱泼斯坦碎纸文件](https://x.com/thijs/status/2133393147673882981) · [详情](cases/same-wave.md#thijs-jshred) | 109 页碎纸照片 | 约 9,774 片中拼入 9,741 片;4,276 片为暂定 | 是,借助代码或工具 |
| [撕碎的笔记「复原」了,其实是上网搜到了原稿](https://weibo.com/2/detail/5377533760769367) · [详情](cases/same-wave.md#ifeng-torn-notes) | 碎笔记 + 其他测试 | 笔记靠搜到原稿;另有 3 项翻车 | 是,借助代码或工具 |

+ 另有 5 条同类测试与补充记录见 [cases/same-wave.md](cases/same-wave.md)。

<!-- cases:end -->

## 机器人与 3D 打印机

<!-- machines:start -->

一段记录能透露机器的哪些信息? 以下公开数据集可用于设计对照实验。这些问题不计入模型测试总数。

<p align="center"><img src="assets/machines/kr3.jpg" width="22%" alt="负载实验中的 KR3 R540 机械臂"> <img src="assets/machines/printers.png" width="45%" alt="A1 mini (a) 和 P1P (b) 3D 打印机"></p>

负载实验中的 KR3 R540 见 [Bátrla 等 (2026), 图 3](https://doi.org/10.3390/s26154867)。另一项研究中的 A1 mini 与 P1P 打印机见 [Mahmood 等 (2026), 图 1](https://doi.org/10.3390/jcs10080390)。 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

| 公开数据集 | 信号 → 隐藏状态 | 对照条件 |
|---|---|---|
| [Reachy RENS](https://huggingface.co/datasets/TwinPeaksTownie/Reachy_RENS) (CC BY 4.0) | 电机声音 → 动作或速度档位 | 比较时长和响度相同的片段。调换顺序的片段仍来自同一录音。 |
| [KR3](https://doi.org/10.5281/zenodo.21456277) (CC BY 4.0) | 关节电流 → 哪次负载更重 | 在同一机械臂和批次内比较举升动作。隐藏文件名中的质量。 |
| [3D 打印机声音与振动](https://doi.org/10.5281/zenodo.13329934) (CC BY 4.0) | 时长、声音或振动 → 打印对象 | 先单独检查文件时长, 再比较等长片段。重复文件应分在同一组。 |
| [IMAD-DS](https://doi.org/10.5281/zenodo.12665499) (CC BY-SA 4.0) | 机械臂声音 → 负载档位 | 在相同背景噪声下比较档位。按录制日期划分测试集。 |
| [物体操作](https://doi.org/10.5281/zenodo.6372438) (CC BY 4.0) | 碰撞声 → 容器内的材料 | 匹配动作和录制日期。手部麦克风本来就用于感知内容物。 |
| [室内地面](https://doi.org/10.17632/j73s4z6mnv.1) (CC BY-NC 4.0) | 底盘加速度 → 四轮或六轮 | 留出部分地面材质用于测试, 去掉会直接暴露轮数的电机通道。 |
| [无人机 A](https://doi.org/10.5281/zenodo.7779574) (CC BY 4.0) | 机载麦克风录音 → 螺旋桨是否被切损 | 匹配飞行动作和叠加噪声, 在同一架系留无人机上比较频谱形状和音量。 |
| [KR16 磨损试验](https://doi.org/10.15131/shef.data.27368490.v1) (CC BY 4.0) | 关节 2 的振动 → 关节 3 是否处于漏油阶段 | 在相同温度区间内比较同一动作。两个阶段的录制日期也不同。 |
| [ME-AD](https://doi.org/10.5281/zenodo.20817531) (CC BY-SA 4.0) | 周期采样点数 → 磨损试验阶段 | 与每种操作的常规周期长度比较。末段周期按时间顺序划分, 没有独立的故障时间标记。 |
| [ASD3DP](https://doi.org/10.5281/zenodo.21313911) (CC BY 4.0) | 外部麦克风 → 可听见的打印头异常 | 比较听音标记前后等长的片段。实际接触时间未知。 |
| [LWR4+ 接触试验](https://doi.org/10.5281/zenodo.6461868) (CC BY 4.0) | 关节 1 的扭矩 → 碰撞或手动接触 | 在接触起点前后移动时间窗。标签仅描述实验条件, 接触部位和人的意图未知。 |

<!-- machines:end -->

[五项实机比较和试听示例](cases/machine-events.zh-CN.md)涵盖螺旋桨切损、润滑、周期时长和接触。运行 `python3 scripts/machine_events.py /path/to/cache --only drone --fetch --listen` 可按随机顺序试听两段录音, 再查看频谱排序。打印机和机械臂的比较说明了录制截止时间为何重要。

运行 `python3 scripts/robot_signals.py` 将三段 Reachy 音频和 KR3 压缩包下载到内存。脚本给出这组录音中响度变化的主频 (Hz), 并在每批次内比较负载质量排名相差一位或八位的两次举升的 A2 关节电流。响度节奏只是速度档位的间接线索。两种配对使用同一批举升记录。

要比较打印任务, 请对十二个带编号的原始 ZIP 文件运行 `python3 scripts/print_duration.py /path/to/archives/[0-9][0-9]_*.zip`。脚本先排除重复 MP3 的所有副本, 再依次留出一个文件, 用同一打印机上时长最接近的录音预测打印对象。最近的录音若对应多个标签则计为错误。录音时长可能包含打印以外的时间。

## 核心报道与背景论文

精选事实核查与经典侧信道论文。完整列表(42 篇报道与 24 篇论文)见 [cases/references.md](cases/references.md)。

| 报道 / 事实核查 | 要点 |
|---|---|
| [What the Fact:打字视频说法核查](https://whatthefact.app/fact-checks/2026-12-13-gpt-6-3-astra-reads-keystrokes-from-phone-video-of-hands) | 将「只靠视频」判定为误导 |
| [Android Authority 谈手机密码测试](https://www.androidauthority.com/viral-gpt-6-3-astra-type-guess-phone-password-3747103/) | 列出存疑理由(n=5,10 次内算中) |
| [Tech Times UK 谈眼球反光读密码](https://www.techtimes.co.uk/tests-challenge-gpt-63-astra-password-eye-reflections-1811161) | 含 Alexander Biryukov 复现失败记录 |
| [Schneier on Security:AI 从音频恢复打字](https://www.schneier.com/blog/archives/2026/12/ai-recovers-typing-from-audio.html) | Bruce Schneier 谈键盘声学安全风险 |
| [Ievgen Kovalevskyi:防备笔杆、键声与眼球追踪](https://ikovalevskyi.com/en/blog/gpt-6-3-astra-privacy-keystrokes-pen-eye-protection) | video_read 流水线与防护建议 |
| [ExplainX 核查 Reddit 打字视频](https://explainx.ai/blog/gpt-6-3-astra-reads-typing-from-phone-video-reddit-test-audio-claimed-vs-verified-december-2026) | 拆解声称与核实差异 |
| [OpenAI GPT-6.3 Astra System Card](https://deploymentsafety.openai.com/gpt-6-3-astra/) | 官方安全评估与个人数据指标 |
| [什么值得买:笔杆热潮与「抽卡」质疑](https://post.m.smzdm.com/p/am9o23gv/) | 机制拆解与抽卡幸存者偏差分析 |
| [The Verge:记者亲测走红视频](https://www.theverge.com/ai-artificial-intelligence/1058449/openai-gpt-astra-surveillance-machine) | 手写仅在高推理强度下成功;读唇与密码均未成功 |

| 论文 | 作者与出处 | 主题 |
|---|---|---|
| [A Practical Deep Learning-Based Acoustic Side Channel Attack on Keyboards](https://arxiv.org/abs/2308.01074) | Harrison, Toreini and Mehrnezhad (IEEE EuroS&PW 2023) | 用手机录音识别按键 |
| [Towards a General Video-based Keystroke Inference Attack](https://www.usenix.org/conference/usenixsecurity23/presentation/yang-zhuolin) | Yang et al. (USENIX Security 2023) | 从手部动作视频推断打字内容 |
| [HW-Spy: Handwriting Inference by Tracing Pen-Tail Movements](https://rtcl.eecs.umich.edu/rtclweb/publications/) | Huang and Shin (ACM CCS 2025) | 从镜头外笔尾轨迹推断手写(大写字母 79.5–84.2%) |
| [WritingHacker: Audio-based Eavesdropping of Handwriting via Mobile Devices](https://dl.acm.org/doi/10.1145/2971648.2971681) | Yu, Jin and Nahrstedt (ACM UbiComp 2016) | 通过纸笔摩擦声窃听手写内容 |
| [Beware, Your Hands Reveal Your Secrets!](https://dl.acm.org/doi/10.1145/2660267.2660360) | Shukla et al. (ACM CCS 2014) | 从手机输入时的手部动作推断 PIN 码 |
| [iSpy: Automatic Reconstruction of Typed Input from Compromising Reflections](https://dl.acm.org/doi/10.1145/2046707.2046769) | Raguram et al. (ACM CCS 2011) | 从眼镜与眼球反光还原输入 |
| [Fingerprinting Robot Movements via Acoustic Side Channel](https://arxiv.org/abs/2209.10240) | Shah, Ahmed and Nagaraja (arXiv 2022) | 用智能手机录音识别机器人动作 |
| [Side-Channel Attacks Survive Noise Cancellation in 3D Printers](https://arxiv.org/abs/2606.13952v2) | Yocam et al. (arXiv 2026) | 在不同时间限制下, 分别用录音时长、声音和振动识别打印对象 |
| [MotionLeak: Assessing Motion-Based Privacy Leakage in the Age of Multimodal Large Language Models](https://arxiv.org/abs/2612.35017) | Wu and Cong (arXiv 2026) | 同样 20 条消息分别手写、打字、说出,由三个模型还原 |
| [PEN-EVAL: A Pen-Trajectory Reasoning Benchmark for Multimodal Agents](https://arxiv.org/abs/2612.44715) | Chen et al. (arXiv 2026) | 从笔杆运动还原 100 个单词,对比五个模型 |
| [Big Agent is Watching You: An Empirical Study of Things That Should Probably Not Work](https://arxiv.org/abs/2612.39025) | Xia et al. (arXiv 2026) | BenchImpossible:60 个侧信道任务,从电表到零食袋;GPT-6.3 Astra 三次内至少解出一次的有 51 个 |

## 相关列表

- [cyanseek/awesome-ai-in-the-wild](https://github.com/cyanseek/awesome-ai-in-the-wild) — 覆盖 Astra、Claude、Gemini 的真实场景多模态测评列表(含机器人)。
- [dpaleka/awesome-side-channels](https://github.com/dpaleka/awesome-side-channels) — 方向相反:针对 LLM API 的侧信道攻击。

## 参与贡献

请看 [CONTRIBUTING.md](CONTRIBUTING.md) 或直接[提 issue](../../issues/new/choose)。三条规则:

1. 只放原始链接,不要转存别人的视频。
2. 不要提交针对未同意者的测试。
3. 不收针对特定个人或账号的操作教程。

## 许可

[CC0 1.0](LICENSE)。所链接的帖子和视频归原作者所有。设备图片采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 许可。
