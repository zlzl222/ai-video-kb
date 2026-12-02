---
title: 00_ShotBench_数据说明
date: 2026-12-02
category: 数据集
tags:
  - 数据集
  - 原始数据
  - ShotBench
  - 归档
source: https://arxiv.org/abs/2506.21356 ｜ https://github.com/Vchitect/ShotBench ｜ HF: Vchitect/ShotBench
license: HF 数据集卡片 license: apache-2.0；影像版权归原片方
---

# 🗂️ ShotBench 原始数据说明

> [!abstract] 本目录是什么
> ShotBench 的**官方测试题库 `test.tsv`（3,572 题）** + 仓库 README + 评测代码原样归档（2026-12-02 抓取）。图片/视频媒体包（2.17GB + 1.17GB）**未下载**，只保留题库与说明。正文笔记见 [[04_ShotBench_八维题库]]，论文笔记见 [[02_ShotBench论文笔记]]。

## 一、来源与版本

| 项目 | 内容 |
| :--- | :--- |
| 抓取日期 | **2026-12-02**（Asia/Shanghai） |
| 题库来源 | [HF `Vchitect/ShotBench`](https://huggingface.co/datasets/Vchitect/ShotBench)（本次经 `hf-mirror.com` 镜像下载 `test.tsv`） |
| 代码仓库 | [github.com/Vchitect/ShotBench](https://github.com/Vchitect/ShotBench)，本地快照 2025-09-12（Lead 抓取清单记 commit `0f337a337a`） |
| 论文 | [arXiv:2506.21356](https://arxiv.org/abs/2506.21356)，PDF 在 `_原始数据/论文/ShotBench_arXiv2506.21356.pdf` |
| 许可 | HF 卡片 `license: apache-2.0`；图片/视频素材版权归原片方，仅研究用途 |
| 规模 | 3,572 题（`test.tsv`）= 3,108 图题 + 464 视频题；3,049 图 + 464 视频 |

## 二、文件清单

| 文件（相对本目录） | 字节数 | 约 |
| :--- | :--- | :--- |
| `00_ShotBench_仓库README.md` | 12,604 | 13 KB |
| `01_ShotBench_HF数据集卡片README.md` | 2,811 | 3 KB |
| `test.tsv` | 695,645 | 696 KB |
| `eval/calculate_scores.py` | 5,838 | 6 KB |
| `eval/evaluate.py` | 5,665 | 6 KB |
| `eval/requirements.txt` | 1,403 | 1 KB |

> HF 仓库 `usedStorage` = 3,344,277,802 B ≈ 3.34 GB，其中未下载的 `images.tar`（2,169,733,120 B）与 `videos.tar`（1,174,415,360 B）占绝大部分。

## 三、字段解释（`test.tsv`，制表符分隔，UTF-8）

| 列 | 类型 | 含义 |
| :--- | :--- | :--- |
| `index` | int | 题号，1–3,572 连续 |
| `type` | string | 媒体类型，字符串 `["image"]` 或 `["video"]`（不是标准 JSON 数组，按字符串解析） |
| `path` | string | 媒体相对路径，Python 列表字面量，如 `['image/YWE9AAUK.jpg']`、`['video/L85T-a6JUUw.mp4_48.mp4']`；解压 `images.tar`/`videos.tar` 后按此路径找文件 |
| `question` | string | 题干（模板化，如 `What's the shot size of this shot?`） |
| `options` | string | 4 个选项的 JSON 字典（键 A–D） |
| `answer` | string | 正确选项字母 A–D |
| `category` | string | 8 个维度之一：`shot size`/`shot framing`/`camera angle`/`lens size`/`lighting type`/`lighting`/`composition`/`camera movement` |

## 四、完整性核验（2026-12-02）

| 检查项 | 结果 |
| :--- | :--- |
| TSV 行数 | **3,572** 数据行（不含表头） |
| 与 HF 仓库同名字节数 | ✅ 695,645 B（本地 `test.tsv` 与 HF tree API 一致） |
| 题目类型 | image **3,108** / video **464**（视频题全部是 `camera movement`） |
| 选项 | 全部 4 选 1（`options` 恰好 4 键，无例外） |
| 答案 | A 858 / B 865 / C 907 / D 942 |
| `index` | 1–3,572 连续无缺号 |
| 媒体去重 | 图片 3,049 个文件、视频 464 个文件（共 3,513 个媒体，少于题目数：3,108 图题里部分题目共用图片） |

## 五、未下载部分（按要求）

| 文件 | 字节 | 说明 |
| :--- | :--- | :--- |
| `images.tar` | 2,169,733,120（2.17 GB） | 3,049 张图的媒体包，**未下载** |
| `videos.tar` | 1,174,415,360（1.17 GB） | 464 个视频片段，**未下载** |

原因：用户要求「标注+题库+少量样本」，媒体包体积大；笔记中已保留下载命令（见 [[04_ShotBench_八维题库]] 第六节）。仓库 `assets/shotbench_demo.gif`（19.8 MB）与 demo 图也未归档。

## 六、使用注意

1. 题库可独立用于「题干/选项/答案」分析；要跑模型评测必须补下媒体包并按 `path` 解压。
2. `type` 列是字符串 `["image"]`，不要直接 `json.loads`（会失败），按字符串判断。
3. 视频题只有 `camera movement` 一个维度（464 题），其余 7 维全是图题。
4. 许可层面 HF 卡片是 apache-2.0，但素材来自影片，版权归原片方；引用时注明来源与论文。

---

> [!nav] 关联导航
> 上级：[[00_电影拉片与导演资源库_MOC]] ｜ 同级：[[04_ShotBench_八维题库]] ｜ [[02_ShotBench论文笔记]]
> 原始数据：`_原始数据/ShotBench/`
