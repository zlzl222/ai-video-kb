---
title: 00_CineTechBench_数据说明
date: 2026-12-02
category: 数据集
tags:
  - 数据集
  - 原始数据
  - CineTechBench
  - 归档
source: https://arxiv.org/abs/2505.15145 ｜ https://github.com/PRIS-CV/CineTechBench ｜ HF: Xinran0906/CineTechBench
license: CC BY-NC-ND 4.0
---

# 🗂️ CineTechBench 原始数据说明

> [!abstract] 本目录是什么
> CineTechBench 的**标注 JSON 与关键代码**原样归档（2026-12-02 抓取）。目录内所有文件均来自官方 HF 仓库 / GitHub 仓库，未做内容修改；文件名加了 `00_` 前缀以避开 Obsidian 重名（如 README）。正文笔记见 [[01_CineTechBench_七维标注体系]]、[[02_CineTechBench_标注样例与统计]]、[[03_CineTechBench_视频运镜标注]]，论文笔记见 [[01_CineTechBench论文笔记]]。

## 一、来源与版本

| 项目 | 内容 |
| :--- | :--- |
| 抓取日期 | **2026-12-02**（Asia/Shanghai） |
| 数据集主页 | [HF `Xinran0906/CineTechBench`](https://huggingface.co/datasets/Xinran0906/CineTechBench)（本次经 `hf-mirror.com` 镜像下载） |
| 代码仓库 | [github.com/PRIS-CV/CineTechBench](https://github.com/PRIS-CV/CineTechBench)，本地快照 2025-09-19（Lead 抓取清单记 commit `86ac87a1fd`） |
| 论文 | [arXiv:2505.15145](https://arxiv.org/abs/2505.15145)，PDF 在 `_原始数据/论文/CineTechBench_arXiv2505.15145.pdf` |
| 许可 | **CC BY-NC-ND 4.0**（HF 卡片 `license: cc-by-nc-nd-4.0`） |
| 版权 | 数据集**不托管图片/视频**，只给 IMDb/YouTube 链接；原片版权归片方 |

## 二、文件清单

| 文件（相对本目录） | 字节数 | 约 |
| :--- | :--- | :--- |
| `00_CineTechBench_仓库README.md` | 8,893 | 9 KB |
| `annotations/image_annotation.json` | 489,494 | 489 KB |
| `annotations/image_description_annotation.json` | 149,464 | 149 KB |
| `annotations/movie_meta.json` | 986,774 | 987 KB |
| `annotations/video_annotation.json` | 306,512 | 307 KB |
| `dataset/00_CineTechBench_ffmpeg说明.md` | 6,592 | 7 KB |
| `dataset/00_CineTechBench_数据准备说明.md` | 917 | 1 KB |
| `dataset/clip_videos.py` | 8,675 | 9 KB |
| `eval/OPTIONS.py` | 14,015 | 14 KB |
| `eval/OPTIONS_video.py` | 4,000 | 4 KB |
| `eval/prompt2.py` | 21,309 | 21 KB |

## 三、字段解释

### 3.1 `image_annotation.json`（610 条）

| 字段 | 类型 | 含义 |
| :--- | :--- | :--- |
| `Image_name` | string | 图片文件名（`<批次>-<维度>-<序号>.jpg`，前缀不是影片编号） |
| `URL` | string | 图片的 IMDb mediaviewer 链接（个别为人物页/片单页） |
| `Category` | string | 维度字段：Scale/Angle/Compostion(原拼写)/Lighting/Colors/Focal Lengths |
| `Type` | string | 标签编号 A–G（=该维度标签表序号，不是答案字母） |
| `Annotation` | string | 人工标注标签（英文术语） |
| `QA.Prompt` | string | 完整题面（角色设定 + 观察要点 + 选项 + 只答字母） |
| `QA.Answer` | string | 正确选项字母 |

### 3.2 `video_annotation.json`（128 条）

| 字段 | 类型 | 含义 |
| :--- | :--- | :--- |
| `video_name` | string | 片段文件名（`<id>_<片名>.mp4`） |
| `id` | string | 片段编号 001–128 |
| `movie_id` | string | 影片编号（补零，对应 `movie_meta.movie_id`） |
| `link` | string | YouTube 源链接（含起播时间 `&t=`） |
| `start_frame` / `end_frame` | string | **HH:MM:SS 时间码**（字段名叫 frame，实际是时间码；`end-start` 差≈`duration_seconds`×60，见正文笔记口径警告） |
| `type` | string | 运镜类型（15 基础标签之一，或组合描述字符串） |
| `classification` | string | `Single` / `Combinational` |
| `description` | string | 视频长描述（平均约 168 词） |
| `QA.prompt` / `QA.answer` | string | 4 选 1 运镜题题面 / 答案字母 |
| `fps` | float | 片段源视频帧率 |
| `duration_seconds` | float | 片段时长（秒） |

### 3.3 `movie_meta.json`（129 条）

| 字段 | 类型 | 含义 |
| :--- | :--- | :--- |
| `movie_name` | string | 英文片名 |
| `movie_id` | int | 影片编号（视频标注里的补零 id 对应它） |
| `link` | string | IMDb 影片主页链接 |
| `Genre` | string | 类型标签（原始字符串，含大小写/近义重复） |
| `Year` | string | 上映年份（1 部缺失） |
| `summary` / `synopsis` | string | 一句话简介 / 长剧情梗概 |

### 3.4 `image_description_annotation.json`（100 条）

字段同 3.1 的前 5 个（`Image_name`/`URL`/`Category`/`Type`/`Annotation`）+ `description`（图像长描述，平均约 176 词）。

## 四、完整性核验（2026-12-02）

| 检查项 | 结果 |
| :--- | :--- |
| JSON 可解析 | ✅ 4 个文件均 `json.load` 通过 |
| 条数 | image_annotation **610**、video_annotation **128**、image_description_annotation **100**、movie_meta **129** |
| 与论文数字对照 | 610 / 128 / 100 / 128 条与论文 §3.2 一致 |
| 字节数与 HF 仓库一致 | ✅（image_annotation 489,494 B、video_annotation 306,512 B、image_description_annotation 149,464 B、movie_meta 986,774 B） |
| `Category` 原拼写 | 含 `Compostion`（原始拼写错误，未修改，保持原样） |
| 缺失字段 | `movie_meta` 中 1 部（Capharnaüm）缺 `Year` |

## 五、未归档/不可得部分

- **图片与视频本体**：数据集只给 IMDb mediaviewer / YouTube 链接，需按 `URL`/`link` 自行获取；版权原因，本库未批量下载。
- **仓库其他文件**：仅归档 README、数据准备说明、`clip_videos.py`、`ffmpeg.md`、`OPTIONS.py`/`OPTIONS_video.py`、`prompt2.py` 等关键文件；eval 全套脚本与 asset 图片未归档（体积/使用频率低）。
- **`movie_meta` 与 129 部的对应**：video_annotation 中有 1 条 `movie_id=130`（Asteroid City）不在 129 部表内，属于原始数据的不一致，未修改。

## 六、使用注意

1. 引用数字时区分「论文口径」与「本库复算」；复算脚本见各笔记「口径」小节。
2. `Type` 字段不是答案字母（详见 [[02_CineTechBench_标注样例与统计]]）。
3. `start_frame`/`end_frame` 是时间码（HH:MM:SS），不是帧号。
4. 许可 **CC BY-NC-ND 4.0**：可原样分发标注（保留署名），**禁止商用、禁止分发演绎版本**。

---

> [!nav] 关联导航
> 上级：[[00_电影拉片与导演资源库_MOC]] ｜ 同级：[[01_CineTechBench_七维标注体系]] ｜ [[02_CineTechBench_标注样例与统计]] ｜ [[03_CineTechBench_视频运镜标注]]
> 原始数据：`_原始数据/CineTechBench/`
