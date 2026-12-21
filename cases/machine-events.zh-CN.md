# 从记录中能看出设备状态吗?

[English](machine-events.md) · [Español](machine-events.es.md) · [返回目录](../README.zh-CN.md#机器人与-3d-打印机)

下面的五项比较均使用真实设备的公开记录。程序根据发布者提供的标签分组和计分, 无需连接机器人或调用模型。配对会重复用到同一片段, 相邻周期也可能来自同一次运行。结果只描述这些记录。

## 本地运行

使用 Python 3.9 或更高版本。程序只用 Python 标准库。音频分析还需要 FFmpeg, 试听需要 ffplay。把缓存放在仓库外。全部下载约 830 MB, 解码打印机音频还需要约 600 MB 临时空间。

    CACHE="$HOME/.cache/robot-events"
    python3 scripts/machine_events.py "$CACHE" --only vibration --fetch
    python3 scripts/machine_events.py "$CACHE" --only drone --fetch --listen
    python3 scripts/machine_events.py "$CACHE" --fetch > results.json
    python3 scripts/machine_events.py "$CACHE" > repeated.json

第一条命令下载不到 1 MB。每个文件都要通过 SHA-256 校验。不加 `--fetch` 即可离线运行。也可单独指定 `--only timing`、`--only printer` 或 `--only contact`。输出可与[汇总结果](../data/machine_events.json)比较, 不同平台的浮点数末位可能略有差异。

## 交换顺序后，选择会改变吗？

下载全部五个数据集后，核对结果并为每项任务生成 30 对样本。每对按两种顺序展示，每项任务共 60 道题，两次展示使用相同的观测值。

    python3 scripts/machine_events.py "$CACHE" --check data/machine_events.json
    python3 scripts/machine_pairs.py "$CACHE" --blind "$CACHE/trials"

单独保存 `key.csv`。出题时只使用 `questions.jsonl` 中的任务名称和 A、B 两组数值。根据任务，询问哪一项对应受损的螺旋桨、漏油、试验末期的周期、打印机事件或碰撞。测试结束后，用 `id` 将预测与答案表关联。将结果保存为包含 `model,pair,answer,choice` 四列的 CSV 文件，正确答案和实际选择均用 A 或 B 表示。

    python3 scripts/summarize_trials.py predictions.csv

汇总结果包括 60 道题中的答对次数和选择上排的次数，以及 30 对样本中两次选中同一样本的对数和两次都答对的对数。始终选 B 会答对 30 次，但一致的样本对数为零。若用同一组题目重复测试，可添加 `--repeat second.csv` 比较两次结果。

## 哪段录音里有切损的螺旋桨?

[Yi、Choi 和 Lee, 2023](https://doi.org/10.5281/zenodo.7779574) · CC BY 4.0 · [录音方法](https://arxiv.org/abs/2304.11708)。

试听时随机播放正常和切损状态的两段录音, 峰值音量已对齐。两段均为向前飞行的半秒片段, 叠加池塘背景音, 信噪比在 12 至 13 dB 之间。按档案顺序选取首个匹配的正常和 PC1 文件。按回车查看标签和频谱排序。试听顺序不影响统计结果。

脚本只取 drone_A.tar 中 test/mic1 的连续字节 2073308672 至 2313998335, 含首尾。手动下载时保存为 `drone_A_test_mic1.tar`。文件名以 WAV 结尾, 内容实际为 FLAC。FFmpeg 读取临时数字文件名。比较 1,200 段正常和 4,800 段螺旋桨切损录音, 排除电机故障。无人机在消声室内系留飞行, 背景音后期叠加。

每段 8,000 个采样点, 去掉首尾各 32 个点, 分成 31 个互不重叠的 256 点帧。每帧减均值并加 Hann 窗, 将各帧正频率的功率按频点相加。取 128 个频点的对数功率并减去它们的均值, 消除统一增益的影响。估计正常和切损两类的平均频谱时, 排除与待测组动作相同或噪声地点相同的所有片段。按与两类平均频谱的距离平方差排序。

在相同动作、噪声地点和 1 dB 信噪比区间内, 比较每一对正常和切损片段, 平分时计半分。对 150 组等权平均, 频谱法得 83.8%, 选交流有效值更高的片段得 44.3%。这些探索性比较只用了同一架无人机测试分区内的不同条件。能否推广到其他设备和录制批次仍需验证。

## 磨损试验中哪些信号发生变化?

以下两项基于 forgottenl5 发布的[关节预警基准](https://doi.org/10.5281/zenodo.25072537)和[固定版本的特征表](https://huggingface.co/datasets/forgottenl5/robot-joint-early-warning/tree/41cd30c501c5d4db24f838ed8689f78c5872f33e/data)。该基准已指出周期时长这一线索。

- [Moore 和 Sawyer, KR16, 2025](https://doi.org/10.15131/shef.data.27368490.v1) · CC BY 4.0。选取采样率 25.6 kHz、关节 3 全速运动、温度在 64 至 66 °C 之间且不含上限的运行记录。排除 2023 年 1 月 9 至 19 日的过渡期和 2 月 3 日的传感器掉线。比较 179 条健康记录和 329 条漏油期记录, 关节 2 的振动有效值中位数从 7.37 升至 10.42 m/s², 关节 3 从 11.37 降至 9.90 m/s²。分成两个 1 °C 区间后方向一致。日期和漏油阶段仍然相关。
- [Giacomuzzo 等, ME-AD, 2026](https://doi.org/10.5281/zenodo.20817531) · CC BY-SA 4.0。利用 cycle_extra_samples 字段, 统计比同一操作的常规周期多至少两个采样点的次数。早期评估段为 18/10,334, 后期为 174/1,208, 最后阶段为 354/400。最后阶段是八个操作编号各自的最后 50 个周期。JSON 还给出了一个采样点的阈值及分操作结果。仅凭记录长度无法确定距离故障还有多久。

## 观察窗口是否包含接触瞬间?

- [Kim 等, ASD3DP, 2026](https://doi.org/10.5281/zenodo.21313911) · [CC BY 4.0](https://github.com/LUDO-Lab-Research/ASD3DP/blob/main/LICENSE_NOTICE.md)。选取无耗材运动试验 0034 的外部麦克风通道 1。事件须始于打印运动阶段, 持续至少 200 毫秒且与上一标记相隔至少两秒。用起点前 1.5 秒开始的 200 毫秒作参照。起点前最后 200 毫秒音量更大的有 174/294, 起点后首个窗口有 237/294。起点由听音标注, 缺少独立的物理接触时间。
- [Zhang, KUKA LWR4+, 2022](https://doi.org/10.5281/zenodo.6461868) · CC BY 4.0。只使用关节 1 的外部扭矩, 取每个 100 毫秒窗口内相邻采样点差值的绝对值最大值。将 6,960 条碰撞和 7,583 条人工接触记录两两比较。标记起点为 256 毫秒, 碰撞得分更高的比例在起点前一个窗口为 45.8%, 起点后的首个窗口为 81.0%, 下一窗口为 30.4%。标签只说明实验条件, 无法确定接触位置或人的意图。

这些回顾性比较无法验证预警时间、判定蓄意破坏或认证安全保护功能。原始数据由发布者按各自的许可条件提供。
