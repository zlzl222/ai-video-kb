---
title: 闪灵_FilmAnnotation镜头表
date: 2026-12-02
category: 数据集
tags:
  - 数据集
  - FilmAnnotation
  - 逐镜表
  - 闪灵
source: https://github.com/husky-helen/FilmAnnotation ｜ https://www.youtube.com/watch?v=Cpf-IMqxjVI
license: CeCILL-Libre（README 明示）；仅学术研究
---

# 《闪灵》FilmAnnotation 逐镜表

> [!abstract] 这一篇是什么
> 《闪灵》（The Shining（1980））片段在 FilmAnnotation 里的完整拆解：元信息 + **5 个镜头**的起止帧/时长/运镜/所属场景 + 场景划分 + 角色登场统计。数据来自 `_原始数据/FilmAnnotation/shining.xml`，时长按该片 fps=25 换算。

## 一、影片元信息

| 项目 | 值 |
| :--- | :--- |
| 中文名 | 闪灵 |
| 英文名（参考） | The Shining（1980） |
| XML 文件 | `shining.xml` |
| 源视频 | [YouTube](https://www.youtube.com/watch?v=Cpf-IMqxjVI) |
| fps | 25.0 |
| 画幅 | 16/9 |
| 片段位置（帧） | 1–4726 |
| 片段时长 | 189.04 秒 |
| 镜头数 / 场景数 | 5 / 2 |
| 关键帧总数（被镜头引用） | 9（7） |
| 角色/物体声明数 | 2 |
| 平均镜长 | 37.81 秒（最短 7.60s / 最长 107.04s） |
| 运镜分布 | 固定（Static） 4 / 跟拍（Track） 1 |

## 二、场景划分

| 场景 | 覆盖镜号 | 镜数 | 帧范围 | 时长(s) |
| :--- | :--- | :--- | :--- | :--- |
| S1 | 1–4 | 4 | 1–4536 | 181.4 |
| S2 | 5–5 | 1 | 4537–4726 | 7.6 |

## 三、镜头表（5 镜）

| 镜号 | 起止帧 | 时长(s) | 运镜 | 所属场景 | 关键帧 id |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 1–473 | 18.92 | 固定（Static） | S1 | 2 |
| 2 | 474–3149 | 107.04 | 跟拍（Track） | S1 | 3、4、5 |
| 3 | 3150–3672 | 20.92 | 固定（Static） | S1 | 6 |
| 4 | 3673–4536 | 34.56 | 固定（Static） | S1 | 7 |
| 5 | 4537–4726 | 7.60 | 固定（Static） | S2 | 8 |

## 四、角色/物体登场统计

| id | 角色/物体（XML actor） | 身体部位数 | 出现的关键帧数 |
| :--- | :--- | :--- | :--- |
| 0 | Jack | 8 | 7 |
| 1 | Grady | 8 | 6 |

## 五、本篇读法

- **时长** =（endFrame − startFrame + 1）÷ fps，含首尾帧；镜号即 XML `shot@id`。
- **运镜** 是镜头级标签（XML `Properties/movement`）；「未标注」表示该镜头没有 movement 属性。
- **所属场景**：S1/S2… 来自 `scenes/Scene` 的 `<shot refId>`；本片分了 2 场。
- **关键帧 id** 指向 `frames/frame@id`（不是帧号；对应源视频帧号写在 frame 的 `timeId`，本库未逐帧展开）。
- 想横向比 22 部片的节奏/运镜分布，见 [[07_FilmAnnotation_22部影片统计]]；XML 字段全解见 [[06_FilmAnnotation_标注体系]]。

---

> [!nav] 关联导航
> 上级：[[07_FilmAnnotation_22部影片统计]] ｜ 同级：上一篇：[[肖申克的救赎（片段2）_FilmAnnotation镜头表|《肖申克的救赎（片段2）》]] ｜ 下一篇：[[相助（片段1）_FilmAnnotation镜头表|《相助（片段1）》]]
> 原始数据：`_原始数据/FilmAnnotation/shining.xml`
