---
title: 00_ShotQA_数据说明
date: 2026-12-02
category: 数据集
tags:
  - 数据集
  - 原始数据
  - ShotQA
  - 归档
  - HuggingFace
source: https://huggingface.co/datasets/Vchitect/ShotQA ｜ https://arxiv.org/abs/2506.21356
license: CC BY-NC-ND 4.0；HF 门禁（gated），仅非商业研究
---

# 🗂️ ShotQA 原始数据说明（未下载正文，仅门禁证据与元数据）

> [!abstract] 本目录是什么
> ShotQA 是 **HF 门禁数据集（gated=auto）**，本地**没有下载 43GB 的正文**。本目录归档的是「访问被拒的原始证据」+「HF 元数据」+「HF 卡片 README」，用于说明它的规模、文件构成、许可与申请方式。正文笔记见 [[05_ShotQA_七万问答与获取方式]]，论文笔记见 [[02_ShotBench论文笔记]]。

## 一、来源与版本

| 项目 | 内容 |
| :--- | :--- |
| 抓取日期 | **2026-12-02**（Asia/Shanghai） |
| 数据集主页 | [HF `Vchitect/ShotQA`](https://huggingface.co/datasets/Vchitect/ShotQA)（经 `hf-mirror.com` 镜像访问元数据） |
| 门禁状态 | **gated = auto**（需登录 + 填表申请） |
| 许可 | **CC BY-NC-ND 4.0**（HF 卡片 `license: cc-by-nc-nd-4.0`） |
| 论文 | [arXiv:2506.21356](https://arxiv.org/abs/2506.21356) |
| 最后修改 | 2025-09-12（HF API `lastModified`） |
| commit | `5043db350ec3804ae6208aa18bde93eb35841509`（HF API `sha`） |

## 二、文件清单

| 文件（相对本目录） | 字节数 | 约 |
| :--- | :--- | :--- |
| `00_ShotQA_HF数据集卡片README.md` | 3,215 | 3 KB |
| `access_denied_grpo.json` | 125 | 0 KB |
| `access_denied_sft.json` | 125 | 0 KB |
| `hf_api_metadata.json` | 2,117 | 2 KB |

| 文件 | 说明 |
| :--- | :--- |
| `00_ShotQA_HF数据集卡片README.md` | HF 仓库 README 原文（含 license 与 gated 表单定义） |
| `hf_api_metadata.json` | HF API 响应原文（含 `gated`、`usedStorage=43705011758`、文件列表、表单字段） |
| `access_denied_sft.json` | 请求 `sft.json` 时返回的 **125 B** 拒绝信息原文 |
| `access_denied_grpo.json` | 请求 `grpo.json` 时返回的 **125 B** 拒绝信息原文 |

拒绝信息原文（两个文件内容相同）：

```text
Access to dataset Vchitect/ShotQA is restricted. You must have access to it and be authenticated to access it. Please log in.
```

## 三、正文文件清单与体量（HF tree API 实测，未下载）

| HF 文件 | 字节数 | 换算 | 内容 |
| :--- | :--- | :--- | :--- |
| `data.tar.gz` | 43,023,845,454 | 43.02 GB | 图片/视频媒体包（58,140 图 + 1,200 片段） |
| `sft_v1.1.json` | 566,590,581 | 566.6 MB | v1.1 版 SFT 数据（2025-09） |
| `meta.jsonl` | 89,907,286 | 89.9 MB | 样本元数据（影片名、时间戳等） |
| `sft.json` | 24,668,437 | 24.7 MB | SFT QA（约 60k） |
| `grpo.json` | 4,007,028 | 4.0 MB | GRPO 子集（约 8k） |
| `README.md` | 3,215 | 3.2 KB | 数据集卡片 |
| **四个大文件合计 = HF usedStorage** | **43,705,011,758** | **43.71 GB** | data.tar.gz + sft_v1.1 + meta + sft；另加 grpo.json(4.0MB) 与 README |

## 四、未下载原因

1. **权限**：gated 数据集，本会话无 HF 授权，只能拿到 125 B 拒绝提示。
2. **体量**：`data.tar.gz` 单文件 43.02 GB，用户明确要求不下大包。
3. **可替代**：题库（ShotBench 3,572 题）已覆盖评测；ShotQA 只需要说明规模/文件构成/门禁流程。

## 五、如何自行获取

见 [[05_ShotQA_七万问答与获取方式]] 第三节：登录 HF → 数据集页提交访问申请（Full name / Affiliation / Email / Intended use / 同意条款）→ 创建 token → `HF_ENDPOINT=https://hf-mirror.com huggingface-cli download --repo-type dataset Vchitect/ShotQA ...`。

## 六、使用注意

- 门禁条款明示「for non-commercial research only」；许可 CC BY-NC-ND 4.0。
- 43GB 媒体包解压后更大，下载前先确认磁盘。
- 本目录的 125 B 文件是**证据文件**，不是数据内容，请勿当作数据集样本使用。

---

> [!nav] 关联导航
> 上级：[[00_电影拉片与导演资源库_MOC]] ｜ 同级：[[05_ShotQA_七万问答与获取方式]] ｜ [[02_ShotBench论文笔记]]
> 原始数据：`_原始数据/ShotQA/`
