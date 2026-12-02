---
title: 05_ShotQA_七万问答与获取方式
date: 2026-12-02
category: 数据集
tags:
  - 数据集
  - ShotQA
  - ShotVL
  - 微调
  - HuggingFace
source: https://huggingface.co/datasets/Vchitect/ShotQA ｜ https://arxiv.org/abs/2506.21356
license: CC BY-NC-ND 4.0（HF 卡片）；HF 门禁数据集，需申请
---

# 📦 ShotQA 七万问答：文件构成、门禁与获取方式

> [!abstract] 这一页是什么
> ShotQA 是 ShotBench 同团队做的**大规模镜头语言训练集**：约 70k 四选一 QA（58,140 张图 + 1,200 个片段，来自 243 部影片），用来 SFT + GRPO 训出 ShotVL。本页说明**它有什么文件、多大、HF 门禁怎么申请、为什么本地没有下载**（只归档了 125 B 的拒绝提示与 HF 元数据，没有拉 43GB 的 `data.tar.gz`）。

## 一、规模与结构（论文 / HF 卡片口径）

| 指标 | 数值 | 来源 |
| :--- | :--- | :--- |
| QA 对总数 | **约 70k**（论文摘要/正文均写 approximately 70k） | 论文 §1/§4、HF 卡片 |
| 训练图片 | **58,140 张** | 论文 §4（ShotQA 段） |
| 训练视频片段 | **1,200 个** | 论文 §4；Table 9 的 CM 维度恰为 1,200 |
| 影片数 | **243 部** | 论文 §4、附录 C 影片清单 |
| 格式 | 全部为**四选一**（multi-choice QA），每条含 1 张图/1 个片段 + 题干 + 4 选项 + 正确项 | HF 卡片 |
| 元数据 | 每条含**影片名 + 源片段/时间戳** | 论文 §4 |
| 维度 | 8 个维度（同 ShotBench：SS/SF/CA/LS/LT/LC/SC/CM） | 论文 Table 9 |

### 1.1 分维度样本数（论文 Table 9）

| 维度（论文 Table 9） | 样本数 | 占分维合计 |
| :--- | :--- | :--- |
| Camera Angle（CA，角度） | 9,405 | 15.4% |
| Shot Composition（SC，构图） | 9,597 | 15.7% |
| Lens Size（LS，镜头尺寸） | 8,324 | 13.6% |
| Lighting Condition（LC，光照条件） | 8,778 | 14.4% |
| Lighting Type（LT，光源类型） | 6,811 | 11.2% |
| Shot Framing（SF，景框） | 8,298 | 13.6% |
| Shot Size（SS，景别） | 8,579 | 14.1% |
| Camera Movement（CM，运镜） | 1,200 | 2.0% |
| **合计（Table 9 分维相加）** | **60,992** | 100.0% |

> [!warning] 口径提醒：Table 9 八个维度相加 = **60,992**，与摘要「约 70k」不同。差异可能来自：① Table 9 是某个版本的分维统计；② 「70k」是四舍五入的宣传口径；③ 58,140 图 + 1,200 视频 = 59,340 条素材，也低于 70k。**引用时建议写「论文称约 70k，Table 9 分维合计 60,992」**，不要直接写死 70,000。

## 二、HF 文件清单与体量（tree API 实测字节数）

| HF 文件 | 字节数（HF tree API） | 换算 | 本地状态 | 内容 |
| :--- | :--- | :--- | :--- | :--- |
| `data.tar.gz` | 43,023,845,454 | 43.02 GB | ❌ 未下载（门禁 + 体量） | 图片/视频媒体包（58,140 图 + 1,200 片段），训练主体 |
| `sft_v1.1.json` | 566,590,581 | 566.6 MB | ❌ 未下载 | v1.1 版 SFT 数据（2025-09 升级，开放式问答增强） |
| `meta.jsonl` | 89,907,286 | 89.9 MB | ❌ 未下载 | 每条样本的元数据（影片名、时间戳等） |
| `sft.json` | 24,668,437 | 24.7 MB | ❌ 仅 125 B 拒绝提示 | SFT 训练数据（约 60k 样本的 QA） |
| `grpo.json` | 4,007,028 | 4.0 MB | ❌ 仅 125 B 拒绝提示 | GRPO 强化学习子集（约 8k 高质 MCQ） |
| `README.md` | 3,215 | 3.2 KB | ✅ 已归档 | HF 数据集卡片（许可 + 门禁表单） |

- HF API 的 `usedStorage` = **43,705,011,758 B ≈ 43.71 GB**，实测等于四个大文件（`data.tar.gz` + `sft_v1.1.json` + `meta.jsonl` + `sft.json`）之和；再加 `grpo.json`（4.0 MB）与 README/.gitattributes 才是完整副本体量。体量绝对主体是 43GB 的 `data.tar.gz`。
- 本地只归档了：HF 卡片 README、HF API 元数据（`hf_api_metadata.json`，含 gated 表单字段）、以及 2 个 **125 B 的访问拒绝提示**（`access_denied_sft.json` / `access_denied_grpo.json`，原样保留作为「确实被门禁挡住」的证据）。

## 三、HF 门禁（gated）与申请步骤

`Vchitect/ShotQA` 是 **gated=auto** 数据集：浏览卡片可以，下载文件必须登录并获批。HF 卡片要求填的申请表单（`cardData.extra_gated_fields`）：

| 字段 | 类型 | 选项/说明 |
| :--- | :--- | :--- |
| Full name | text | 真实姓名 |
| Affiliation / organisation | text | 学校/公司 |
| Email | text | 邮箱 |
| Intended use | select | Research / Education / Other |
| I have read and agree to the terms | checkbox | 勾选同意「仅非商业研究」 |

### 3.1 申请步骤

1. 注册/登录 [huggingface.co](https://huggingface.co)，进入数据集页 [Vchitect/ShotQA](https://huggingface.co/datasets/Vchitect/ShotQA)。
2. 点 **「Submit & request access」**，按上表填写（用途选 Research；机构/邮箱填真实信息，**不完整的申请会被拒绝**）。
3. 等待自动/人工审批（卡片写 gated=auto，通常较快；若被拒可补全信息重新提交）。
4. 在 [Settings → Access Tokens](https://huggingface.co/settings/tokens) 创建 token（read 权限即可）。
5. 本机官方域名不通，用镜像 + token 下载：

```bash
export HF_ENDPOINT=https://hf-mirror.com
huggingface-cli login          # 粘贴 HF access token
# 先只下小文件确认权限（meta/sft/grpo 都是 MB 级）
huggingface-cli download --repo-type dataset Vchitect/ShotQA \
  meta.jsonl sft.json grpo.json README.md --local-dir ./ShotQA
# 再按需下 43GB 媒体包（务必确认磁盘空间）
huggingface-cli download --repo-type dataset Vchitect/ShotQA data.tar.gz --local-dir ./ShotQA
```

> 若 `huggingface-cli` 未安装：`pip install -U "huggingface_hub[cli]"`。下载 43GB 前先 `df -h` 看磁盘；`data.tar.gz` 解压后还会更大。

## 四、为什么本地没下载（取舍说明）

1. **权限**：`gated=auto`，本会话没有 HF 账号授权，未登录/未获批时只能拿到 125 B 的 `Access to dataset Vchitect/ShotQA is restricted...` 提示（已原样归档）。
2. **体量**：`data.tar.gz` 单文件 43.02 GB，解压后更大；用户明确要求「不下 43GB 大包，只做说明」。
3. **可替代性**：ShotBench 的 3,572 道测试题已在本地且可直接读；ShotQA 的**规模/维度/文件构成**足以在笔记里说明清楚，评测主结果也已写在 [[02_ShotBench论文笔记]]。
4. 许可为 **CC BY-NC-ND 4.0** + 门禁条款「仅非商业研究」；即使拿到数据也**不能商用、不能分发演绎版本**。

## 五、ShotQA 是怎么被用的（ShotVL 训练流程）

| 阶段 | 数据 | 方法 | 结果 |
| :--- | :--- | :--- | :--- |
| Stage 1：SFT | 约 60k QA（从 ShotQA 采样） | 以 Qwen2.5-VL-3B-Instruct 为底模，看图/片段 + 题干 + 4 选项，直接预测正确项（交叉熵） | 建立「视觉特征 ↔ 电影术语」对齐 |
| Stage 2：GRPO | 约 8k 高质量四选一 QA | 规则奖励（答案正确 + `<think>/<answer>` 格式），组内归一化优势，G=12、10 epochs、lr=1e-6 | 强化推理与答案选择 |
| 评测 | ShotBench 3,572 题 | 与 24 个 VLM 对比 | ShotVL-3B 平均 **65.1%**，比 Qwen2.5-VL-3B（46.1%）**+19.0 点**，超过 GPT-4o（59.3%） |

> 训练细节（全局 batch、学习率、FlashAttention-2 等）见论文 §5.1 与 [[02_ShotBench论文笔记]]；ShotQA v1.1（2025-09）是升级版数据，对应 ShotVL-7B-v1.1 的开放式问答增强。

## 六、复算口径

- 文件字节数来自 `https://hf-mirror.com/api/datasets/Vchitect/ShotQA/tree/main`（LFS 文件给出真实 size），已存进 `_原始数据/ShotQA/hf_api_metadata.json` 可复查；`usedStorage`（43,705,011,758 B）= 四个大文件之和，逐文件 size 见上表。
- 规模数字（58,140 / 1,200 / 243 / 70k / Table 9）来自论文 PDF（`_原始数据/论文/ShotBench_arXiv2506.21356.pdf`）与 HF 卡片，**本地没有正文可复算**，已在表中标注来源。
- 本页不包含任何「本地实测」的 ShotQA 样本内容——因为确实没拿到数据。

---

> [!nav] 关联导航
> 上级：[[00_数据集总览]] ｜ 同级：[[04_ShotBench_八维题库]] ｜ [[02_ShotBench论文笔记]]
> 原始数据：`_原始数据/ShotQA/ ｜ _原始数据/论文/ShotBench_arXiv2506.21356.pdf`
