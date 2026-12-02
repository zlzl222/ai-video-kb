---
title: 饥饿游戏（片段2）_FilmAnnotation镜头表
date: 2026-12-02
category: 数据集
tags:
  - 数据集
  - FilmAnnotation
  - 逐镜表
  - 饥饿游戏（片段2）
source: https://github.com/husky-helen/FilmAnnotation ｜ https://www.youtube.com/watch?v=snKXo2S-lRg
license: CeCILL-Libre（README 明示）；仅学术研究
---

# 《饥饿游戏（片段2）》FilmAnnotation 逐镜表

> [!abstract] 这一篇是什么
> 《饥饿游戏（片段2）》（The Hunger Games（2012 起系列））片段在 FilmAnnotation 里的完整拆解：元信息 + **11 个镜头**的起止帧/时长/运镜/所属场景 + 场景划分 + 角色登场统计。数据来自 `_原始数据/FilmAnnotation/hunger_games2.xml`，时长按该片 fps=29.97 换算。

## 一、影片元信息

| 项目 | 值 |
| :--- | :--- |
| 中文名 | 饥饿游戏（片段2） |
| 英文名（参考） | The Hunger Games（2012 起系列） |
| XML 文件 | `hunger_games2.xml` |
| 源视频 | [YouTube](https://www.youtube.com/watch?v=snKXo2S-lRg) |
| fps | 29.97002997002997 |
| 画幅 | 16/9 |
| 片段位置（帧） | 1–661 |
| 片段时长 | 22.06 秒 |
| 镜头数 / 场景数 | 11 / 1 |
| 关键帧总数（被镜头引用） | 17（15） |
| 角色/物体声明数 | 4 |
| 平均镜长 | 2.01 秒（最短 1.07s / 最长 3.54s） |
| 运镜分布 | 手持（Hand） 5 / 跟拍（Track） 3 / 摇镜（Pan） 1 / 固定（Static） 1 / 俯仰（Tilt） 1 |

## 二、场景划分

| 场景 | 覆盖镜号 | 镜数 | 帧范围 | 时长(s) |
| :--- | :--- | :--- | :--- | :--- |
| S1 | 1–11 | 11 | 1–661 | 22.1 |

## 三、镜头表（11 镜）

| 镜号 | 起止帧 | 时长(s) | 运镜 | 所属场景 | 关键帧 id |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 1–62 | 2.07 | 手持（Hand） | S1 | 2 |
| 2 | 63–100 | 1.27 | 手持（Hand） | S1 | 3 |
| 3 | 101–164 | 2.14 | 跟拍（Track） | S1 | 4 |
| 4 | 165–222 | 1.94 | 摇镜（Pan） | S1 | 5、6 |
| 5 | 223–255 | 1.10 | 手持（Hand） | S1 | 7 |
| 6 | 256–287 | 1.07 | 固定（Static） | S1 | 8 |
| 7 | 288–352 | 2.17 | 俯仰（Tilt） | S1 | 9、10 |
| 8 | 353–406 | 1.80 | 手持（Hand） | S1 | 11 |
| 9 | 407–512 | 3.54 | 跟拍（Track） | S1 | 12、13、14 |
| 10 | 513–571 | 1.97 | 手持（Hand） | S1 | 15 |
| 11 | 572–661 | 3.00 | 跟拍（Track） | S1 | 16 |

## 四、角色/物体登场统计

| id | 角色/物体（XML actor） | 身体部位数 | 出现的关键帧数 |
| :--- | :--- | :--- | :--- |
| 4 | Peeta | 8 | 8 |
| 6 | Bread | 1 | 6 |
| 3 | Katniss | 8 | 4 |
| 5 | PeetaMom | 8 | 2 |

## 五、本篇读法

- **时长** =（endFrame − startFrame + 1）÷ fps，含首尾帧；镜号即 XML `shot@id`。
- **运镜** 是镜头级标签（XML `Properties/movement`）；「未标注」表示该镜头没有 movement 属性。
- **所属场景**：S1/S2… 来自 `scenes/Scene` 的 `<shot refId>`；本片只有 1 个 Scene（等于未分场）。
- **关键帧 id** 指向 `frames/frame@id`（不是帧号；对应源视频帧号写在 frame 的 `timeId`，本库未逐帧展开）。
- 想横向比 22 部片的节奏/运镜分布，见 [[07_FilmAnnotation_22部影片统计]]；XML 字段全解见 [[06_FilmAnnotation_标注体系]]。

---

> [!nav] 关联导航
> 上级：[[07_FilmAnnotation_22部影片统计]] ｜ 同级：上一篇：[[相助（片段2）_FilmAnnotation镜头表|《相助（片段2）》]] ｜ 下一篇：[[饥饿游戏（片段1）_FilmAnnotation镜头表|《饥饿游戏（片段1）》]]
> 原始数据：`_原始数据/FilmAnnotation/hunger_games2.xml`
