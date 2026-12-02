---
title: 00_FilmAnnotation_数据说明
date: 2026-12-02
category: 数据集
tags:
  - 数据集
  - 原始数据
  - FilmAnnotation
  - XML
  - 归档
source: https://github.com/husky-helen/FilmAnnotation ｜ DOI 10.1145/3241057
license: CeCILL-Libre（README 明示）；仅学术研究
---

# 🗂️ FilmAnnotation 原始数据说明

> [!abstract] 本目录是什么
> FilmAnnotation 的 **22 个影片片段标注 XML + README** 原样归档（2026-12-02）。每个 XML 是一段戏的逐镜/逐帧标注：`frames`（关键帧角色位置/朝向）+ `shots`（镜头起止帧/运镜）+ `scenes`（场景）。正文笔记见 [[06_FilmAnnotation_标注体系]]、[[07_FilmAnnotation_22部影片统计]]，逐镜表在 `05_学术标注数据集/03_FilmAnnotation分片镜头表/`。

## 一、来源与版本

| 项目 | 内容 |
| :--- | :--- |
| 抓取日期 | **2026-12-02**（Asia/Shanghai） |
| 仓库 | [github.com/husky-helen/FilmAnnotation](https://github.com/husky-helen/FilmAnnotation)（GitHub，`codeload.github.com` 下载） |
| 本地快照 | 2020-08-04（文件 mtime；Lead 抓取清单记 commit `bd839fcbba`） |
| 论文 | Wu, Palù, Ranon, Christie. *Thinking Like a Director: Film Editing Patterns for Virtual Cinematographic Storytelling*. ACM TOMM 14(4), 2018. [DOI 10.1145/3241057](https://doi.org/10.1145/3241057)；另见 WICED 2017（DOI 10.2312/wiced.20171068） |
| 许可 | **CeCILL-Libre**（README 原文：*These annotations are released under CeCILL-Libre license*）；仅学术研究 |

## 二、文件清单

| 文件（相对本目录） | 字节数 | 约 |
| :--- | :--- | :--- |
| `00_FilmAnnotation_README.md` | 1,964 | 2 KB |
| `americanx.xml` | 51,354 | 51 KB |
| `armageddon.xml` | 89,299 | 89 KB |
| `benjamin.xml` | 78,036 | 78 KB |
| `bigfish.xml` | 54,936 | 55 KB |
| `constant.xml` | 53,291 | 53 KB |
| `departures.xml` | 62,600 | 63 KB |
| `forrest.xml` | 22,425 | 22 KB |
| `gattaca1.xml` | 20,644 | 21 KB |
| `gattaca2.xml` | 22,766 | 23 KB |
| `godfather.xml` | 31,234 | 31 KB |
| `goodbadugly.xml` | 91,687 | 92 KB |
| `help2.xml` | 59,169 | 59 KB |
| `hunger_games2.xml` | 12,736 | 13 KB |
| `hungergames1.xml` | 96,822 | 97 KB |
| `infernal.xml` | 53,534 | 54 KB |
| `invictus.xml` | 27,172 | 27 KB |
| `lotr.xml` | 69,568 | 70 KB |
| `pulpficiton.xml` | 26,166 | 26 KB |
| `shawshank_escape1.xml` | 54,465 | 54 KB |
| `shawshank_escape2.xml` | 33,529 | 34 KB |
| `shining.xml` | 7,343 | 7 KB |
| `thehelp1.xml` | 28,848 | 29 KB |

## 三、XML 结构与字段（概要）

| 层级 | 元素 | 含义 |
| :--- | :--- | :--- |
| 元信息 | `root/version`、`root/project/video@path`、`root/header` | 版本、源视频链接、演员表、fps/画幅 |
| 帧层 | `frames/frame@id`、`@timeId` | 标注关键帧；`timeId` = 源视频帧号 |
| 帧层 | `frame/actor@refId`、`onScreenPart@part` | 该帧出现的 actor 与画内身体部位 |
| 帧层 | `position@x,@y`、`orientation@azimuth,@elevation`、`scale@relHeight` | 画面归一化坐标、朝向（度）、相对高度（占比） |
| 帧层 | `frame/Properties/property` | `distance`（景别）、`angle`（角度）；个别 `shot-type`/`action` |
| 镜头层 | `shots/shot@startFrame,@endFrame` | 镜头起止帧（含端点） |
| 镜头层 | `shot/Properties/property[@name="movement"]` | 镜头级运镜（Static/Track/Zoom/Pan/Tilt/Dolly/Hand/Pedestal，部分缺） |
| 场景层 | `scenes/Scene/shot@order,@refId` | 场景内镜头顺序 |

> 完整字段与值域统计（distance 9 值、angle 6 值、movement 8 值 + 未标注）见 [[06_FilmAnnotation_标注体系]]。

## 四、完整性核验（2026-12-02）

| 检查项 | 结果 |
| :--- | :--- |
| XML 可解析 | ✅ 22 个文件均被 ElementTree 解析成功 |
| 统计 | 22 个 XML → **1,022 个镜头 / 36 个场景 / 134 个 actor 声明 / 1,232 个关键帧** |
| 文件数 | 22 个（与任务给定的 22 个文件名逐一对上） |
| 片名可核 | ✅ actor 名与影片一一对应（如 Forrest/Jenny、Michael/Clemenza、Red/Andy 等） |
| 视频链接 | 20 个 XML 有 YouTube 链接；`constant.xml`/`infernal.xml` 无链接；`departures.xml`/`shawshank_escape1.xml` 的 `project/video@path` 为 missing 但 `header/video/file` 有链接 |

## 五、未下载部分

- **原始视频片段**：仓库不含视频，只给 YouTube 链接；本库未下载（版权归原片方）。
- 仓库的 Icons/Actors 图标资源未归档（对标注解析无用）。

## 六、使用注意

1. 这是**片段标注**：`startFrame` 全部从 1 开始（片段内部编号），不是整片帧号。
2. `frames/frame` 是**关键帧**不是逐帧；`timeId` 才是源视频帧号。
3. `movement` 只有 8 个取值（比 CineTechBench 的 15 类粗），有 20 个镜头缺属性。
4. 22 个 XML 含 4 组「同一部片的两个片段」（千钧一发/肖申克的救赎/饥饿游戏/相助），去重后 18 部影片。
5. 许可 **CeCILL-Libre**，引用时按 README 要求引用 ACM TOMM 2018 论文；仅学术研究。

---

> [!nav] 关联导航
> 上级：[[00_电影拉片与导演资源库_MOC]] ｜ 同级：[[06_FilmAnnotation_标注体系]] ｜ [[07_FilmAnnotation_22部影片统计]]
> 原始数据：`_原始数据/FilmAnnotation/`
