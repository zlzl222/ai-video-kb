---
title: 教父_FilmAnnotation镜头表
date: 2026-12-02
category: 数据集
tags:
  - 数据集
  - FilmAnnotation
  - 逐镜表
  - 教父
source: https://github.com/husky-helen/FilmAnnotation ｜ https://www.youtube.com/watch?v=1CDlBLvc3YE
license: CeCILL-Libre（README 明示）；仅学术研究
---

# 《教父》FilmAnnotation 逐镜表

> [!abstract] 这一篇是什么
> 《教父》（The Godfather（1972））片段在 FilmAnnotation 里的完整拆解：元信息 + **30 个镜头**的起止帧/时长/运镜/所属场景 + 场景划分 + 角色登场统计。数据来自 `_原始数据/FilmAnnotation/godfather.xml`，时长按该片 fps=23.976 换算。

## 一、影片元信息

| 项目 | 值 |
| :--- | :--- |
| 中文名 | 教父 |
| 英文名（参考） | The Godfather（1972） |
| XML 文件 | `godfather.xml` |
| 源视频 | [YouTube](https://www.youtube.com/watch?v=1CDlBLvc3YE) |
| fps | 23.976023976023978 |
| 画幅 | 16/9 |
| 片段位置（帧） | 1–1900 |
| 片段时长 | 79.25 秒 |
| 镜头数 / 场景数 | 30 / 1 |
| 关键帧总数（被镜头引用） | 32（30） |
| 角色/物体声明数 | 11 |
| 平均镜长 | 2.64 秒（最短 0.50s / 最长 6.84s） |
| 运镜分布 | 固定（Static） 25 / 跟拍（Track） 3 / 俯仰（Tilt） 1 / 变焦（Zoom） 1 |

## 二、场景划分

| 场景 | 覆盖镜号 | 镜数 | 帧范围 | 时长(s) |
| :--- | :--- | :--- | :--- | :--- |
| S1 | 1–30 | 30 | 1–1900 | 79.2 |

## 三、镜头表（30 镜）

| 镜号 | 起止帧 | 时长(s) | 运镜 | 所属场景 | 关键帧 id |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 1–57 | 2.38 | 固定（Static） | S1 | 2 |
| 2 | 58–117 | 2.50 | 固定（Static） | S1 | 3 |
| 3 | 118–201 | 3.50 | 固定（Static） | S1 | 4 |
| 4 | 202–239 | 1.58 | 固定（Static） | S1 | 5 |
| 5 | 240–319 | 3.34 | 固定（Static） | S1 | 6 |
| 6 | 320–369 | 2.09 | 固定（Static） | S1 | 7 |
| 7 | 370–467 | 4.09 | 跟拍（Track） | S1 | 8 |
| 8 | 468–505 | 1.58 | 固定（Static） | S1 | 9 |
| 9 | 506–571 | 2.75 | 固定（Static） | S1 | 10 |
| 10 | 572–671 | 4.17 | 固定（Static） | S1 | 11 |
| 11 | 672–693 | 0.92 | 固定（Static） | S1 | 12 |
| 12 | 694–705 | 0.50 | 固定（Static） | S1 | 13 |
| 13 | 706–777 | 3.00 | 固定（Static） | S1 | 14 |
| 14 | 778–820 | 1.79 | 固定（Static） | S1 | 15 |
| 15 | 821–862 | 1.75 | 固定（Static） | S1 | 16 |
| 16 | 863–932 | 2.92 | 固定（Static） | S1 | 17 |
| 17 | 933–951 | 0.79 | 固定（Static） | S1 | 18 |
| 18 | 952–997 | 1.92 | 固定（Static） | S1 | 19 |
| 19 | 998–1094 | 4.05 | 固定（Static） | S1 | 20 |
| 20 | 1095–1148 | 2.25 | 固定（Static） | S1 | 21 |
| 21 | 1149–1190 | 1.75 | 固定（Static） | S1 | 22 |
| 22 | 1191–1227 | 1.54 | 俯仰（Tilt） | S1 | 23 |
| 23 | 1228–1297 | 2.92 | 固定（Static） | S1 | 24 |
| 24 | 1298–1461 | 6.84 | 跟拍（Track） | S1 | 25 |
| 25 | 1462–1600 | 5.80 | 固定（Static） | S1 | 26 |
| 26 | 1601–1642 | 1.75 | 跟拍（Track） | S1 | 27 |
| 27 | 1643–1705 | 2.63 | 固定（Static） | S1 | 28 |
| 28 | 1706–1761 | 2.34 | 固定（Static） | S1 | 29 |
| 29 | 1762–1809 | 2.00 | 固定（Static） | S1 | 30 |
| 30 | 1810–1900 | 3.80 | 变焦（Zoom） | S1 | 31 |

## 四、角色/物体登场统计

| id | 角色/物体（XML actor） | 身体部位数 | 出现的关键帧数 |
| :--- | :--- | :--- | :--- |
| 0 | Michael | 8 | 7 |
| 4 | Willi Cicci | 8 | 4 |
| 5 | Don Cuneo | 8 | 4 |
| 8 | Balzini | 8 | 4 |
| 9 | AlNeri | 8 | 4 |
| 3 | Moe Green | 8 | 3 |
| 7 | Tattaglia | 8 | 3 |
| 1 | Don Stracci | 8 | 2 |
| 2 | Clemenza | 8 | 1 |
| 6 | Rocco | 8 | 1 |
| 10 | Baby | 1 | 1 |

## 五、本篇读法

- **时长** =（endFrame − startFrame + 1）÷ fps，含首尾帧；镜号即 XML `shot@id`。
- **运镜** 是镜头级标签（XML `Properties/movement`）；「未标注」表示该镜头没有 movement 属性。
- **所属场景**：S1/S2… 来自 `scenes/Scene` 的 `<shot refId>`；本片只有 1 个 Scene（等于未分场）。
- **关键帧 id** 指向 `frames/frame@id`（不是帧号；对应源视频帧号写在 frame 的 `timeId`，本库未逐帧展开）。
- 想横向比 22 部片的节奏/运镜分布，见 [[07_FilmAnnotation_22部影片统计]]；XML 字段全解见 [[06_FilmAnnotation_标注体系]]。

---

> [!nav] 关联导航
> 上级：[[07_FilmAnnotation_22部影片统计]] ｜ 同级：上一篇：[[千钧一发（片段2）_FilmAnnotation镜头表|《千钧一发（片段2）》]] ｜ 下一篇：[[黄金三镖客_FilmAnnotation镜头表|《黄金三镖客》]]
> 原始数据：`_原始数据/FilmAnnotation/godfather.xml`
