---
title: 千钧一发（片段1）_FilmAnnotation镜头表
date: 2026-12-02
category: 数据集
tags:
  - 数据集
  - FilmAnnotation
  - 逐镜表
  - 千钧一发（片段1）
source: https://github.com/husky-helen/FilmAnnotation ｜ https://www.youtube.com/watch?v=1Z-MzwPzpBk
license: CeCILL-Libre（README 明示）；仅学术研究
---

# 《千钧一发（片段1）》FilmAnnotation 逐镜表

> [!abstract] 这一篇是什么
> 《千钧一发（片段1）》（Gattaca（1997））片段在 FilmAnnotation 里的完整拆解：元信息 + **19 个镜头**的起止帧/时长/运镜/所属场景 + 场景划分 + 角色登场统计。数据来自 `_原始数据/FilmAnnotation/gattaca1.xml`，时长按该片 fps=23.976 换算。

## 一、影片元信息

| 项目 | 值 |
| :--- | :--- |
| 中文名 | 千钧一发（片段1） |
| 英文名（参考） | Gattaca（1997） |
| XML 文件 | `gattaca1.xml` |
| 源视频 | [YouTube](https://www.youtube.com/watch?v=1Z-MzwPzpBk) |
| fps | 23.976023976023978 |
| 画幅 | 16/9 |
| 片段位置（帧） | 1–2698 |
| 片段时长 | 112.53 秒 |
| 镜头数 / 场景数 | 19 / 1 |
| 关键帧总数（被镜头引用） | 24（22） |
| 角色/物体声明数 | 2 |
| 平均镜长 | 5.92 秒（最短 1.25s / 最长 14.51s） |
| 运镜分布 | 固定（Static） 14 / 跟拍（Track） 4 / 俯仰（Tilt） 1 |

## 二、场景划分

| 场景 | 覆盖镜号 | 镜数 | 帧范围 | 时长(s) |
| :--- | :--- | :--- | :--- | :--- |
| S1 | 1–19 | 19 | 1–2698 | 112.5 |

## 三、镜头表（19 镜）

| 镜号 | 起止帧 | 时长(s) | 运镜 | 所属场景 | 关键帧 id |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 1–185 | 7.72 | 固定（Static） | S1 | 2 |
| 2 | 186–272 | 3.63 | 固定（Static） | S1 | 3 |
| 3 | 273–340 | 2.84 | 固定（Static） | S1 | 4 |
| 4 | 341–527 | 7.80 | 固定（Static） | S1 | 5 |
| 5 | 528–612 | 3.55 | 固定（Static） | S1 | 6 |
| 6 | 613–731 | 4.96 | 固定（Static） | S1 | 7 |
| 7 | 732–876 | 6.05 | 固定（Static） | S1 | 8 |
| 8 | 877–989 | 4.71 | 跟拍（Track） | S1 | 9 |
| 9 | 990–1200 | 8.80 | 俯仰（Tilt） | S1 | 10 |
| 10 | 1201–1230 | 1.25 | 固定（Static） | S1 | 11 |
| 11 | 1231–1578 | 14.51 | 跟拍（Track） | S1 | 12、13、14、15 |
| 12 | 1579–1740 | 6.76 | 跟拍（Track） | S1 | 16 |
| 13 | 1741–1838 | 4.09 | 固定（Static） | S1 | 17 |
| 14 | 1839–2127 | 12.05 | 跟拍（Track） | S1 | 18 |
| 15 | 2128–2182 | 2.29 | 固定（Static） | S1 | 19 |
| 16 | 2183–2281 | 4.13 | 固定（Static） | S1 | 20 |
| 17 | 2282–2325 | 1.84 | 固定（Static） | S1 | 21 |
| 18 | 2326–2509 | 7.67 | 固定（Static） | S1 | 22 |
| 19 | 2510–2698 | 7.88 | 固定（Static） | S1 | 23 |

## 四、角色/物体登场统计

| id | 角色/物体（XML actor） | 身体部位数 | 出现的关键帧数 |
| :--- | :--- | :--- | :--- |
| 0 | Jerome | 8 | 14 |
| 1 | Vincent | 8 | 14 |

## 五、本篇读法

- **时长** =（endFrame − startFrame + 1）÷ fps，含首尾帧；镜号即 XML `shot@id`。
- **运镜** 是镜头级标签（XML `Properties/movement`）；「未标注」表示该镜头没有 movement 属性。
- **所属场景**：S1/S2… 来自 `scenes/Scene` 的 `<shot refId>`；本片只有 1 个 Scene（等于未分场）。
- **关键帧 id** 指向 `frames/frame@id`（不是帧号；对应源视频帧号写在 frame 的 `timeId`，本库未逐帧展开）。
- 想横向比 22 部片的节奏/运镜分布，见 [[07_FilmAnnotation_22部影片统计]]；XML 字段全解见 [[06_FilmAnnotation_标注体系]]。

---

> [!nav] 关联导航
> 上级：[[07_FilmAnnotation_22部影片统计]] ｜ 同级：上一篇：[[阿甘正传_FilmAnnotation镜头表|《阿甘正传》]] ｜ 下一篇：[[千钧一发（片段2）_FilmAnnotation镜头表|《千钧一发（片段2）》]]
> 原始数据：`_原始数据/FilmAnnotation/gattaca1.xml`
