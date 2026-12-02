---
title: 阿甘正传_FilmAnnotation镜头表
date: 2026-12-02
category: 数据集
tags:
  - 数据集
  - FilmAnnotation
  - 逐镜表
  - 阿甘正传
source: https://github.com/husky-helen/FilmAnnotation ｜ https://www.youtube.com/watch?v=tvKzyYy6qvY
license: CeCILL-Libre（README 明示）；仅学术研究
---

# 《阿甘正传》FilmAnnotation 逐镜表

> [!abstract] 这一篇是什么
> 《阿甘正传》（Forrest Gump（1994））片段在 FilmAnnotation 里的完整拆解：元信息 + **17 个镜头**的起止帧/时长/运镜/所属场景 + 场景划分 + 角色登场统计。数据来自 `_原始数据/FilmAnnotation/forrest.xml`，时长按该片 fps=23.976 换算。

## 一、影片元信息

| 项目 | 值 |
| :--- | :--- |
| 中文名 | 阿甘正传 |
| 英文名（参考） | Forrest Gump（1994） |
| XML 文件 | `forrest.xml` |
| 源视频 | [YouTube](https://www.youtube.com/watch?v=tvKzyYy6qvY) |
| fps | 23.976023976023978 |
| 画幅 | 16/9 |
| 片段位置（帧） | 1–2635 |
| 片段时长 | 109.90 秒 |
| 镜头数 / 场景数 | 17 / 2 |
| 关键帧总数（被镜头引用） | 28（26） |
| 角色/物体声明数 | 2 |
| 平均镜长 | 6.46 秒（最短 1.79s / 最长 16.56s） |
| 运镜分布 | 固定（Static） 9 / 俯仰（Tilt） 4 / 升降（Pedestal） 2 / 变焦（Zoom） 1 / 推拉（Dolly） 1 |

## 二、场景划分

| 场景 | 覆盖镜号 | 镜数 | 帧范围 | 时长(s) |
| :--- | :--- | :--- | :--- | :--- |
| S1 | 1–11 | 11 | 1–1689 | 70.4 |
| S2 | 12–17 | 6 | 1690–2635 | 39.5 |

## 三、镜头表（17 镜）

| 镜号 | 起止帧 | 时长(s) | 运镜 | 所属场景 | 关键帧 id |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 1–282 | 11.76 | 变焦（Zoom） | S1 | 2 |
| 2 | 283–495 | 8.88 | 俯仰（Tilt） | S1 | 3、4 |
| 3 | 496–550 | 2.29 | 固定（Static） | S1 | 5 |
| 4 | 551–663 | 4.71 | 固定（Static） | S1 | 6 |
| 5 | 664–706 | 1.79 | 固定（Static） | S1 | 7 |
| 6 | 707–842 | 5.67 | 固定（Static） | S1 | 8 |
| 7 | 843–1239 | 16.56 | 固定（Static） | S1 | 9 |
| 8 | 1240–1343 | 4.34 | 固定（Static） | S1 | 10 |
| 9 | 1344–1430 | 3.63 | 固定（Static） | S1 | 11 |
| 10 | 1431–1503 | 3.04 | 固定（Static） | S1 | 12 |
| 11 | 1504–1689 | 7.76 | 俯仰（Tilt） | S1 | 13、14 |
| 12 | 1690–1809 | 5.00 | 固定（Static） | S2 | 15、16 |
| 13 | 1810–1936 | 5.30 | 推拉（Dolly） | S2 | 17、18 |
| 14 | 1937–2035 | 4.13 | 升降（Pedestal） | S2 | 19、20 |
| 15 | 2036–2136 | 4.21 | 俯仰（Tilt） | S2 | 21、22、23 |
| 16 | 2137–2314 | 7.42 | 俯仰（Tilt） | S2 | 24、25 |
| 17 | 2315–2635 | 13.39 | 升降（Pedestal） | S2 | 26、27 |

## 四、角色/物体登场统计

| id | 角色/物体（XML actor） | 身体部位数 | 出现的关键帧数 |
| :--- | :--- | :--- | :--- |
| 1 | Jenny | 8 | 21 |
| 0 | Forrest | 8 | 20 |

## 五、本篇读法

- **时长** =（endFrame − startFrame + 1）÷ fps，含首尾帧；镜号即 XML `shot@id`。
- **运镜** 是镜头级标签（XML `Properties/movement`）；「未标注」表示该镜头没有 movement 属性。
- **所属场景**：S1/S2… 来自 `scenes/Scene` 的 `<shot refId>`；本片分了 2 场。
- **关键帧 id** 指向 `frames/frame@id`（不是帧号；对应源视频帧号写在 frame 的 `timeId`，本库未逐帧展开）。
- 想横向比 22 部片的节奏/运镜分布，见 [[07_FilmAnnotation_22部影片统计]]；XML 字段全解见 [[06_FilmAnnotation_标注体系]]。

---

> [!nav] 关联导航
> 上级：[[07_FilmAnnotation_22部影片统计]] ｜ 同级：上一篇：[[入殓师_FilmAnnotation镜头表|《入殓师》]] ｜ 下一篇：[[千钧一发（片段1）_FilmAnnotation镜头表|《千钧一发（片段1）》]]
> 原始数据：`_原始数据/FilmAnnotation/forrest.xml`
