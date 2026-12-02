---
title: 02_ShotBench论文笔记
date: 2026-12-02
category: 论文
tags:
  - 论文
  - ShotBench
  - ShotQA
  - ShotVL
  - VLM评测
source: https://arxiv.org/abs/2506.21356 ｜ https://github.com/Vchitect/ShotBench
license: 论文版权归原作者；本笔记为学习整理，数字按论文表格标注
---

# 📄 ShotBench 论文笔记：3,572 题、8 维、24 个 VLM 都不到 60%

> [!abstract] 一句话
> ShotBench 用 8 个摄影维度、3,572 道专家四选一题考了 **24 个 VLM**：**最好的 GPT-4o 平均只有 59.3%**，约一半模型不到 50%，运镜维度接近随机（25%）。团队随后造了 **ShotQA（约 70k QA）**，用 SFT + GRPO 训出 **ShotVL-3B（65.1%）**，反超所有开源与 GPT-4o。

## 一、摘要（中文要点）

- 摄影是电影的视觉语言，但 VLM 对「单个镜头里的电影语法」理解几何，缺少严格评测。
- ShotBench：**3.5k+ 专家标注 QA**，来自 **200+ 部**（主要为奥斯卡最佳摄影提名）影片的图像与片段，覆盖 **8 个维度**：shot size、shot framing、camera angle、lens size、lighting type、lighting condition、composition、camera movement。
- 评 24 个 VLM：**最强 GPT-4o 平均 <60%**；模型常把视觉细节映射到错误专业术语（如 MS vs MCU），空间推理（机位/角度）弱，运镜维度尤其差。
- 为提升：构建 **ShotQA（约 70k 四选一 QA）**，基于 Qwen2.5-VL-3B 做 **SFT + GRPO** 得 **ShotVL**，在 ShotBench 上全面超过开源与商业模型，成为新 SOTA。

## 二、贡献（3 条）

1. **ShotBench**：3.5k+ 专家 QA，8 维，200+ 部奥斯卡系影片 → 细粒度电影语言理解基准。
2. **系统评测 24 个 VLM**（开源 + 商业），量化「GPT-4o < 60%」的能力缺口，并分析维度弱点。
3. **ShotQA + ShotVL**：~70k 训练集 + SFT/GRPO 训练配方，验证「专用数据 + RL」能显著超过通用大模型。

## 三、与已有基准的差异（论文 Table 1）

| 维度 | MovieShots | MovieNet | CineScale2 | CameraBench | CineTechBench | **ShotBench** |
| :--- | :-: | :-: | :-: | :-: | :-: | :-: |
| Shot size 景别 | ✔ | ✔ | ✗ | ✗ | ✔ | ✔ |
| Shot framing 景框 | ✗ | ✗ | ✗ | ✗ | ✗ | ✔ |
| Camera angle 角度 | ✗ | ✗ | ✔ | ✗ | ✔ | ✔ |
| Lens size 镜头尺寸 | ✗ | ✗ | ✗ | ✗ | ✔ | ✔ |
| Lighting type 光源类型 | ✗ | ✗ | ✗ | ✗ | ✗ | ✔ |
| Lighting condition 光况 | ✗ | ✗ | ✗ | ✗ | ✔ | ✔ |
| Composition 构图 | ✗ | ✗ | ✗ | ✗ | ✔ | ✔ |
| Camera movement 运镜 | ✔ | ✔ | ✗ | ✔ | ✔ | ✔ |

> 论文把 CineTechBench 作为最近邻对比，并强调 ShotBench 是**唯一 8 维全覆盖**的基准（多了 shot framing / lighting type 两项）。

## 四、数据构建（论文 §3.1 + Figure 2）

1. **选片/预处理**：以奥斯卡最佳摄影获奖/提名片为主；LAION 美学分过滤、NSFW 检测、FFmpeg 裁黑边；视频用 TransNetV2 切镜头。
2. **标注员培训**：studiobinder 等公开教程 + 多轮试点标注 + 专家审核/每日讨论。
3. **QA 标注**：题干模板化（如 "What's the shot size of this shot?"）；图像标签先取 **Shotdeck** 专业标注再由标注员按 ShotBench 指南校对；视频由标注员标记运镜起止时间并分类。
4. **质检**：多轮专家审核，抽检准确率 >90%，重标不达标批次。

**最终规模**（论文 §3.1 + HF 卡片）：**3,049 张图 + 464 个视频片段 → 3,572 道 QA**；8 维；ShotBench 数据来自 200+ 部影片；ShotQA 覆盖 243 部影片。

## 五、评测设置（论文 §3.2/附录 B）

- 24 个模型：Qwen2.5-VL（3B/7B/32B/72B）、LLaVA-NeXT-Video、LLaVA-Video、LLaVA-OneVision、InternVL2.5（8B/38B）、InternVL3（2B/8B/14B/38B/78B）、InternLM-XComposer-2.5、Ovis2、VILA1.5（3B/8B/13B）、InstructBLIP（7B/13B）、Gemini-2.0-flash、Gemini-2.5-flash、GPT-4o。
- 统一用 **VLMEvalKit** 跑；指标 = Accuracy；开源模型视频 12fps 抽帧、最长边 360×640；答案抽取模板匹配失败时用 GPT-4o 兜底；推理 greedy / temperature 0。

## 六、主要结果（论文 Table 2）

### 6.1 24 个模型总表（节选，8 维 + Avg）

| 模型 | SS | SF | CA | LS | LT | LC | SC | CM | Avg |
| :--- | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| **GPT-4o（商业最强）** | 69.3 | 83.1 | 58.2 | 48.9 | 63.2 | 48.0 | 55.2 | 48.3 | **59.3** |
| Gemini-2.5-flash | 57.7 | 82.9 | 51.4 | 43.8 | 65.2 | 45.7 | 45.9 | 43.5 | 54.5 |
| Gemini-2.0-flash | 48.9 | 75.5 | 44.6 | 31.9 | 62.2 | 48.9 | 52.4 | 47.4 | 51.5 |
| Qwen2.5-VL-72B（开源最强） | 75.1 | 82.9 | 56.7 | 46.8 | 59.0 | 49.4 | 54.1 | 48.9 | 59.1 |
| Qwen2.5-VL-32B | 62.3 | 76.6 | 51.0 | 48.3 | 61.7 | 44.0 | 52.2 | 43.8 | 55.0 |
| Qwen2.5-VL-7B | 69.1 | 73.5 | 53.2 | 47.0 | 60.5 | 47.4 | 49.9 | 30.2 | 53.8 |
| Qwen2.5-VL-3B | 54.6 | 56.6 | 43.1 | 36.6 | 59.3 | 45.1 | 41.5 | 31.9 | 46.1 |
| InternVL3-78B | 69.7 | 80.0 | 54.5 | 44.0 | 65.5 | 47.4 | 51.8 | 44.4 | 57.2 |
| InternVL3-38B | 68.0 | 84.0 | 51.9 | 43.6 | 64.4 | 46.9 | 54.7 | 44.6 | 57.3 |
| InternVL3-8B | 62.1 | 65.8 | 46.8 | 42.9 | 58.0 | 44.3 | 46.8 | 44.2 | 51.4 |
| LLaVA-OneVision-7B | 58.4 | 71.0 | 52.3 | 38.7 | 59.5 | 44.9 | 50.9 | 39.7 | 51.9 |
| LLaVA-NeXT-Video-7B | 35.9 | 37.1 | 32.5 | 27.8 | 50.9 | 31.7 | 28.0 | 31.3 | 34.4 |
| InstructBLIP-vicuna-7B | 27.0 | 27.9 | 34.5 | 29.4 | 44.4 | 29.7 | 27.1 | 25.0 | 30.6 |
| InstructBLIP-vicuna-13B | 26.8 | 29.2 | 27.9 | 28.0 | 39.0 | 24.0 | 27.1 | 22.0 | 28.0 |
| VILA1.5-13B | 36.7 | 54.6 | 40.7 | 34.8 | 52.8 | 35.4 | 34.2 | 31.3 | 40.1 |

> 8 维缩写：SS=Shot Size、SF=Shot Framing、CA=Camera Angle、LS=Lens Size、LT=Lighting Type、LC=Lighting Condition、SC=Shot Composition、CM=Camera Movement。

### 6.2 四个关键发现（论文 §3.2 Results）

1. **约一半模型 <50%**；GPT-4o 59.3% 也没到 60%。
2. **开源 vs 商业差距很小**：Qwen2.5-VL-72B（59.1%）≈ GPT-4o（59.3%）。
3. **运镜（CM）是集体弱项**：多数模型 22%–48%，接近四选一随机基线 25%；LLaVA-NeXT-Video 只有 31.3%。
4. **模型越大越好**：InternVL3 / Qwen2.5-VL / VILA 三个系列内，参数越大平均越高（Figure 3）。

### 6.3 错误分析（论文 §3.3 + Figure 5）

- **细粒度术语对齐**：GPT-4o 把 MS 误判为 MCU 的比例 36.2%、MS→MWS 10.1%；镜头尺寸上 Medium 常被误判为 Wide/Long。
- **空间推理**：机位高低、俯仰角度常错（如 High angle vs Overhead/Aerial）。
- **视觉推理**：构图里的「短边/重心」需要推断视线方向与画面位置关系，模型难以稳定做到。

## 七、ShotQA 与 ShotVL（论文 §4/§5）

### 7.1 ShotQA

- **约 70k** 四选一 QA（58,140 图 + 1,200 视频片段；243 部影片；每条带影片名 + 时间戳）。
- 分维样本数（论文 Table 9）：CA 9,405 / SC 9,597 / LS 8,324 / LC 8,778 / LT 6,811 / SF 8,298 / SS 8,579 / CM 1,200（相加 60,992，与「~70k」口径不同，详见 [[05_ShotQA_七万问答与获取方式]]）。
- HF 仓库 `Vchitect/ShotQA`，gated（需申请），总 43.7GB（data.tar.gz 43.02GB）。

### 7.2 ShotVL 训练

| 阶段 | 配置 |
| :--- | :--- |
| 基座 | Qwen2.5-VL-3B-Instruct |
| Stage 1 SFT | 约 60k QA；1 epoch；lr=1e-5；global batch=4；FlashAttention-2；bfloat16 |
| Stage 2 GRPO | 约 8k 高质 QA；G=12；global batch=24；ε=0.2；10 epochs；lr=1e-6；奖励 = 答案正确 + `<think>/<answer>` 格式 |
| 框架 | ms-swift |

### 7.3 ShotVL 结果（论文 Table 3）

| 模型 | SS | SF | CA | LS | LT | LC | SC | CM | Avg |
| :--- | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| Qwen2.5-VL-3B-Instruct（基座） | 54.6 | 56.6 | 43.1 | 36.6 | 59.3 | 45.1 | 41.5 | 31.9 | 46.1 |
| **ShotVL（3B）** | **77.9** | **85.6** | **68.8** | **59.3** | **65.7** | **53.1** | **57.4** | **51.7** | **65.1** |
| GPT-4o | 69.3 | 83.1 | 58.2 | 48.9 | 63.2 | 48.0 | 55.2 | 48.3 | 59.3 |
| Qwen2.5-VL-72B | 75.1 | 82.9 | 56.7 | 46.8 | 59.0 | 49.4 | 54.1 | 48.9 | 59.1 |

> **+19.0 点**（46.1→65.1）来自 ShotQA + SFT/GRPO；3B 模型在 8 个维度全部超过 GPT-4o 与 72B 开源模型。README 后续还发布了 **ShotVL-7B**（Avg 70.1）与 v1.1（2025-09，开放式问答增强）。

### 7.4 消融（论文 Table 4）

| 训练策略 | Avg | 备注 |
| :--- | --: | :--- |
| Baseline（Qwen2.5-VL-3B） | 45.3 | 不训练 |
| SFT | 54.3 | +9.0 |
| CoT-SFT | 45.4 | 反而降（Gemini-2.0-flash 生成的推理链质量不够） |
| GRPO | 53.5 | 与 SFT 接近 |
| CoT-SFT → GRPO | 53.8 | 次优 |
| **SFT → GRPO** | **55.5** | 最优 |

> 有趣发现：只用**静态图**做推理增强训练，也能提升**运镜维度**（+0.4–4.6 点）——推理链可能间接增强了动态识别。

## 八、结论与局限

**结论**（论文 §6）：VLM 的电影语言理解仍远未达标；ShotBench 提供了可复现的评测，ShotQA/ShotVL 证明「专用数据 + 两阶段训练」能显著提升，并开源了模型/数据/代码。

**局限**（论文 §A.1 + 本库判断）：
1. 真实影片的镜头术语本身存在模糊/不规范，部分维度分布不均（如 dolly zoom 极稀有）。
2. 高质量视频标注昂贵，规模仍受限；作者提出未来可用合成数据。
3. 训练验证主要在 3B 基座上；更大基座/更多数据仍有空间。
4. ShotBench 的图片/视频来自影片，版权归原片方；ShotQA 需 HF 申请才能拿。

## 九、对本库的用法

- **评测**：[[04_ShotBench_八维题库]] 有完整题源与样题；可以直接用 8 维缩写对照论文表。
- **训练/微调**：[[05_ShotQA_七万问答与获取方式]] 有文件清单与门禁流程；ShotVL 的 SFT→GRPO 配方可直接复用。
- **写提示词**：8 维术语（尤其 shot framing、lighting type、lens size）比 CineTechBench 的 7 维更细，配合 [[01_CineTechBench_七维标注体系]] 的严格定义使用。

---

> [!nav] 关联导航
> 上级：[[00_论文索引]] ｜ 同级：[[01_CineTechBench论文笔记]] ｜ [[04_ShotBench_八维题库]]
> 原始数据：`_原始数据/论文/ShotBench_arXiv2506.21356.pdf`
