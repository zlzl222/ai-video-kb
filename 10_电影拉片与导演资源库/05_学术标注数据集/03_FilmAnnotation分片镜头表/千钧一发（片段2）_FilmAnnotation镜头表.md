---
title: 千钧一发（片段2）_FilmAnnotation镜头表
date: 2026-12-02
category: 数据集
tags:
  - 数据集
  - FilmAnnotation
  - 逐镜表
  - 千钧一发（片段2）
source: https://github.com/husky-helen/FilmAnnotation ｜ https://www.youtube.com/watch?v=UQDSN9a_Zgs
license: CeCILL-Libre（README 明示）；仅学术研究
---

# 《千钧一发（片段2）》FilmAnnotation 逐镜表

> [!abstract] 这一篇是什么
> 《千钧一发（片段2）》（Gattaca（1997））片段在 FilmAnnotation 里的完整拆解：元信息 + **19 个镜头**的起止帧/时长/运镜/所属场景 + 场景划分 + 角色登场统计。数据来自 `_原始数据/FilmAnnotation/gattaca2.xml`，时长按该片 fps=23.976 换算。

## 一、影片元信息

| 项目 | 值 |
| :--- | :--- |
| 中文名 | 千钧一发（片段2） |
| 英文名（参考） | Gattaca（1997） |
| XML 文件 | `gattaca2.xml` |
| 源视频 | [YouTube](https://www.youtube.com/watch?v=UQDSN9a_Zgs) |
| fps | 23.976023976023978 |
| 画幅 | 16/9 |
| 片段位置（帧） | 1–2847 |
| 片段时长 | 118.74 秒 |
| 镜头数 / 场景数 | 19 / 1 |
| 关键帧总数（被镜头引用） | 26（24） |
| 角色/物体声明数 | 3 |
| 平均镜长 | 6.25 秒（最短 1.04s / 最长 17.14s） |
| 运镜分布 | 固定（Static） 13 / 跟拍（Track） 5 / 俯仰（Tilt） 1 |

## 二、场景划分

| 场景 | 覆盖镜号 | 镜数 | 帧范围 | 时长(s) |
| :--- | :--- | :--- | :--- | :--- |
| S1 | 1–19 | 19 | 1–2847 | 118.7 |

## 三、镜头表（19 镜）

| 镜号 | 起止帧 | 时长(s) | 运镜 | 所属场景 | 关键帧 id |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 1–109 | 4.55 | 俯仰（Tilt） | S1 | 2 |
| 2 | 110–347 | 9.93 | 跟拍（Track） | S1 | 3、4、5 |
| 3 | 348–395 | 2.00 | 固定（Static） | S1 | 6 |
| 4 | 396–452 | 2.38 | 固定（Static） | S1 | 7 |
| 5 | 453–551 | 4.13 | 跟拍（Track） | S1 | 8 |
| 6 | 552–604 | 2.21 | 固定（Static） | S1 | 9 |
| 7 | 605–656 | 2.17 | 固定（Static） | S1 | 10 |
| 8 | 657–699 | 1.79 | 固定（Static） | S1 | 11 |
| 9 | 700–849 | 6.26 | 跟拍（Track） | S1 | 12、13 |
| 10 | 850–1166 | 13.22 | 跟拍（Track） | S1 | 14、15、16 |
| 11 | 1167–1303 | 5.71 | 跟拍（Track） | S1 | 17 |
| 12 | 1304–1605 | 12.60 | 固定（Static） | S1 | 18 |
| 13 | 1606–1828 | 9.30 | 固定（Static） | S1 | 19 |
| 14 | 1829–1929 | 4.21 | 固定（Static） | S1 | 20 |
| 15 | 1930–2013 | 3.50 | 固定（Static） | S1 | 21 |
| 16 | 2014–2211 | 8.26 | 固定（Static） | S1 | 22 |
| 17 | 2212–2411 | 8.34 | 固定（Static） | S1 | 23 |
| 18 | 2412–2822 | 17.14 | 固定（Static） | S1 | 24 |
| 19 | 2823–2847 | 1.04 | 固定（Static） | S1 | 25 |

## 四、角色/物体登场统计

| id | 角色/物体（XML actor） | 身体部位数 | 出现的关键帧数 |
| :--- | :--- | :--- | :--- |
| 0 | Irene | 8 | 16 |
| 1 | Vincent | 8 | 13 |
| 2 | Jerome | 8 | 6 |

## 五、本篇读法

- **时长** =（endFrame − startFrame + 1）÷ fps，含首尾帧；镜号即 XML `shot@id`。
- **运镜** 是镜头级标签（XML `Properties/movement`）；「未标注」表示该镜头没有 movement 属性。
- **所属场景**：S1/S2… 来自 `scenes/Scene` 的 `<shot refId>`；本片只有 1 个 Scene（等于未分场）。
- **关键帧 id** 指向 `frames/frame@id`（不是帧号；对应源视频帧号写在 frame 的 `timeId`，本库未逐帧展开）。
- 想横向比 22 部片的节奏/运镜分布，见 [[07_FilmAnnotation_22部影片统计]]；XML 字段全解见 [[06_FilmAnnotation_标注体系]]。

---

> [!nav] 关联导航
> 上级：[[07_FilmAnnotation_22部影片统计]] ｜ 同级：上一篇：[[千钧一发（片段1）_FilmAnnotation镜头表|《千钧一发（片段1）》]] ｜ 下一篇：[[教父_FilmAnnotation镜头表|《教父》]]
> 原始数据：`_原始数据/FilmAnnotation/gattaca2.xml`
