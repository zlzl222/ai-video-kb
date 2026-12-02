---
title: 03_CineTechBench_视频运镜标注
date: 2026-12-02
category: 数据集
tags:
  - 数据集
  - CineTechBench
  - 运镜
  - 镜头语言
  - 视频标注
source: https://arxiv.org/abs/2505.15145 ｜ HF: Xinran0906/CineTechBench ｜ 片段链接来自 YouTube MOVIECLIPS
license: CC BY-NC-ND 4.0
---

# 🎥 CineTechBench 视频运镜标注：128 个片段的运镜类型与组合

> [!abstract] 这一页是什么
> CineTechBench 的**第七维：运镜（Camera Movement）**。128 个 2–10 秒的电影片段，每个标 1 个运镜类型（15 个基础标签之一）并区分 **Single / Combinational**；组合片段用「A, then adds B」「A with B」这类自然语言串描述。本页给基础类型计数、25 种组合拆解、10 条样例行（片名/时间码/类型/YouTube 链接）和中英运镜词表——写 AI 视频运镜提示词时可直接对照。

## 一、总量与构成（从 `video_annotation.json` 复算）

| 指标 | 数值 | 口径 |
| :--- | :--- | :--- |
| 片段总数 | **128** | `len(video_annotation.json)` |
| Single（单一运镜） | **103**（80.5%） | `classification == "Single"` |
| Combinational（组合运镜） | **25**（19.5%） | `classification == "Combinational"` |
| 运镜原始字符串种类 | **40** 种 | 基础 15 种 + 组合 25 种 |
| 基础标签数 | **15** | 见 `eval/OPTIONS_video.py` |
| 涉及影片 | **86 部**（127/128 条片段可对齐 `movie_meta` 的 129 部表、覆盖 85 部；另 1 部《Asteroid City》不在表内） | `movie_id` 去重 |
| 片段总时长 | **557.98 秒**（约 9.3 分钟） | `duration_seconds` 求和 |
| 平均片段时长 | **4.359 秒** | 同上；最短 1.417s、最长 10.0s、中位数 5.0s |
| 帧率分布 | 23.976 fps: 88 ｜ 29.97 fps: 9 ｜ 24.0 fps: 9 ｜ 30.0 fps: 9 ｜ 25.0 fps: 7 ｜ 60.0 fps: 3 ｜ 50.0 fps: 1 ｜ 59.94 fps: 1 ｜ 23.946 fps: 1 | `fps` 字段（片段源视频帧率） |
| QA 答案分布 | A 29 / B 25 / C 35 / D 39 | 4 选 1，答案比较均衡 |

## 二、15 个基础运镜标签：Single 与组合中的出现次数

> 「组合中出现次数」= 该标签作为组合运镜的组成部分出现的片段数（一个组合片段可贡献多个标签）。基础标签在 128 个片段中的**总出现次数 153**（103 个 Single + 25 个组合片段拆出的 50 次构成），大于 128，因为组合片段会重复计入。

| 基础运镜（英文） | 中文 | Single 片段数 | 组合片段中出现次数 | 合计 | 占 128 | 分类 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Crane Shot | 摇臂镜头 | 15 | 7 | 22 | 17.2% | Crane/Tracking（摇臂与跟拍） |
| Dolly In Shot | 推镜 Dolly In | 14 | 5 | 19 | 14.8% | Translation（平移（前后/横移/升降）） |
| Pan Right Shot | 右摇 Pan Right | 9 | 6 | 15 | 11.7% | Rotation（转动（摇/俯仰/滚转）） |
| Pan Left Shot | 左摇 Pan Left | 6 | 8 | 14 | 10.9% | Rotation（转动（摇/俯仰/滚转）） |
| Dolly Out Shot | 拉镜 Dolly Out | 10 | 2 | 12 | 9.4% | Translation（平移（前后/横移/升降）） |
| Tilt Up Shot | 上摇 Tilt Up | 7 | 5 | 12 | 9.4% | Rotation（转动（摇/俯仰/滚转）） |
| Fixed Shot | 固定镜头 | 11 | 0 | 11 | 8.6% | Static（静态） |
| Tracking Shot | 跟拍 Tracking | 8 | 3 | 11 | 8.6% | Crane/Tracking（摇臂与跟拍） |
| Tilt Down Shot | 下摇 Tilt Down | 5 | 5 | 10 | 7.8% | Rotation（转动（摇/俯仰/滚转）） |
| Zoom In Shot | 变焦推 Zoom In | 5 | 2 | 7 | 5.5% | Zoom（光学变焦） |
| Trucking Left Shot | 左移镜 Truck Left | 3 | 2 | 5 | 3.9% | Translation（平移（前后/横移/升降）） |
| Rolling Clockwise Shot | 顺时针滚转 | 2 | 2 | 4 | 3.1% | Rotation（转动（摇/俯仰/滚转）） |
| Rolling Counterclockwise Shot | 逆时针滚转 | 2 | 2 | 4 | 3.1% | Rotation（转动（摇/俯仰/滚转）） |
| Trucking Right Shot | 右移镜 Truck Right | 4 | 0 | 4 | 3.1% | Translation（平移（前后/横移/升降）） |
| Zoom Out Shot | 变焦拉 Zoom Out | 2 | 1 | 3 | 2.3% | Zoom（光学变焦） |

> 观察：**Fixed Shot 在 Single 里只有 11 条**，远少于 Static 在真实影片中的占比——数据集是「挑有明显运镜的片段」建成的（选片偏差），不能拿它估计电影里运镜的比例。Crane（15）与 Dolly In（14）是最常见的单一运镜。

## 三、25 种组合运镜拆解（原始字符串逐条）

| 组合运镜原始字符串（25 种，各 1 条） | 条数 | 拆解出的基础运镜 | 中文 |
| :--- | :--- | :--- | :--- |
| `Trucking Left Shot, then adds Pan Left Shot` | 1 | Pan Left Shot + Trucking Left Shot | 左摇 Pan Left / 左移镜 Truck Left |
| `Tilt Up Shot, then Pan Left Shot` | 1 | Pan Left Shot + Tilt Up Shot | 左摇 Pan Left / 上摇 Tilt Up |
| `Pan Left Shot, then Pan Right Shot, then Pan Left Shot` | 1 | Pan Left Shot + Pan Right Shot | 左摇 Pan Left / 右摇 Pan Right |
| `Dolly In Shot, then adds Pan Right Shot` | 1 | Dolly In Shot + Pan Right Shot | 推镜 Dolly In / 右摇 Pan Right |
| `Dolly In Shot with Pan Left Shot ` | 1 | Dolly In Shot + Pan Left Shot | 推镜 Dolly In / 左摇 Pan Left |
| `Tilt Down Shot, then Crane Shot` | 1 | Crane Shot + Tilt Down Shot | 摇臂镜头 / 下摇 Tilt Down |
| `Tilt Down Shot, then Tilt Up Shot` | 1 | Tilt Down Shot + Tilt Up Shot | 下摇 Tilt Down / 上摇 Tilt Up |
| `Trucking Left Shot, then adds Zoom In Shot and Zoom Out Shot` | 1 | Trucking Left Shot + Zoom In Shot + Zoom Out Shot | 左移镜 Truck Left / 变焦推 Zoom In / 变焦拉 Zoom Out |
| `Tracking Shot, then adds Pan Right Shot` | 1 | Pan Right Shot + Tracking Shot | 右摇 Pan Right / 跟拍 Tracking |
| `Tilt Up Shot, then Tilt Down Shot` | 1 | Tilt Down Shot + Tilt Up Shot | 下摇 Tilt Down / 上摇 Tilt Up |
| `Tilt Down Shot, then Pan Right Shot` | 1 | Pan Right Shot + Tilt Down Shot | 右摇 Pan Right / 下摇 Tilt Down |
| `Tracking Shot, then Tilt Up Shot` | 1 | Tilt Up Shot + Tracking Shot | 上摇 Tilt Up / 跟拍 Tracking |
| `Pan Left Shot, then Crane Shot` | 1 | Crane Shot + Pan Left Shot | 摇臂镜头 / 左摇 Pan Left |
| `Pan Right Shot with Dolly In Shot` | 1 | Dolly In Shot + Pan Right Shot | 推镜 Dolly In / 右摇 Pan Right |
| `Crane Shot with Pan Left Shot` | 1 | Crane Shot + Pan Left Shot | 摇臂镜头 / 左摇 Pan Left |
| `Pan Right Shot with Tilt up Shot` | 1 | Pan Right Shot | 右摇 Pan Right |
| `Dolly Out Shot with Zoom In Shot` | 1 | Dolly Out Shot + Zoom In Shot | 拉镜 Dolly Out / 变焦推 Zoom In |
| `Tracking Shot, then Pan Left Shot` | 1 | Pan Left Shot + Tracking Shot | 左摇 Pan Left / 跟拍 Tracking |
| `Crane Shot, then Tilt Up Shot` | 1 | Crane Shot + Tilt Up Shot | 摇臂镜头 / 上摇 Tilt Up |
| `Tilt Down Shot, then Dolly In Shot` | 1 | Dolly In Shot + Tilt Down Shot | 推镜 Dolly In / 下摇 Tilt Down |
| `Crane Shot, then Pan Left Shot` | 1 | Crane Shot + Pan Left Shot | 摇臂镜头 / 左摇 Pan Left |
| `Crane Shot with Rolling Counterclockwise Shot` | 1 | Crane Shot + Rolling Counterclockwise Shot | 摇臂镜头 / 逆时针滚转 |
| `Dolly In Shot with Rolling Counterclockwise Shot, then transitions to just Dolly In Shot` | 1 | Dolly In Shot + Rolling Counterclockwise Shot | 推镜 Dolly In / 逆时针滚转 |
| `Rolling Clockwise Shot, then adds Crane Shot` | 1 | Crane Shot + Rolling Clockwise Shot | 摇臂镜头 / 顺时针滚转 |
| `Rolling Clockwise Shot with Dolly Out Shot` | 1 | Dolly Out Shot + Rolling Clockwise Shot | 拉镜 Dolly Out / 顺时针滚转 |

> 组合描述有两种写法：`A, then adds B`（先 A 后加 B）与 `A with B`（A 同时伴随 B），另有多段链式（如 `Pan Left, then Pan Right, then Pan Left`）。**组合片段的运镜是「序列」而不是「单一标签」**，所以 CineTechBench 的运镜题选项里会出现复合项（见第五节示例）。

## 四、10 条样例行（片名 / 起止时间码 / 类型 / 分类 / YouTube）

| # | 片名（movie_meta） | video_name | 起止时间码 | fps | 时长(s) | type | classification | 链接 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | The Godfather Part II | `001_The Godfather_ Part 2.mp4` | 00:25:00–00:30:00 | 23.976 | 5 | Fixed Shot | Single | [YouTube](https://www.youtube.com/watch?v=5Weaop_aiTg&t=36s) |
| 2 | Oppenheimer | `003_Oppenheimer.mp4` | 01:19:10–01:21:10 | 23.976 | 2 | Crane Shot | Single | [YouTube](https://www.youtube.com/watch?v=H1XEwfOJshU&ab_channel=UniversalPicturesUK) |
| 3 | Inception | `004_Inception.mp4` | 00:00:00–00:04:00 | 23.976 | 4 | Tilt Up Shot | Single | [YouTube](https://www.youtube.com/watch?v=IA5YlOXJ_PQ&ab_channel=Movieclips) |
| 4 | The Matrix | `005_The Matrix.mp4` | 00:03:00–00:07:00 | 23.976 | 4 | Dolly Out Shot | Single | [YouTube](https://www.youtube.com/watch?v=O4yuhvccQog&ab_channel=Movieclips) |
| 5 | Joker | `006_Joker.mp4` | 00:00:00–00:03:00 | 23.976 | 3 | Trucking Left Shot | Single | [YouTube](https://www.youtube.com/watch?v=4M2WTfCDtyU&ab_channel=Movieclips) |
| 6 | Joker | `007_Joker.mp4` | 02:47:00–02:51:00 | 23.976 | 4 | Dolly Out Shot | Single | [YouTube](https://www.youtube.com/watch?v=VFSS1pxSZWM&ab_channel=Movieclips) |
| 7 | The Shining | `008_The Shining.mp4` | 00:16:10–00:20:10 | 23.976 | 4 | Tracking Shot | Single | [YouTube](https://www.youtube.com/watch?v=CMbI7DmLCNI&ab_channel=Movieclips) |
| 8 | Dune: Part Two | `002_Dune_ Part Two.mp4` | 03:30:00–03:35:00 | 23.976 | 5 | Trucking Left Shot, then adds Pan Left Shot | Combinational | [YouTube](https://www.youtube.com/watch?v=2HSKZhb3J_M&ab_channel=Movieclips) |
| 9 | Forrest Gump | `013_Forrest Gump.mp4` | 03:04:00–03:08:00 | 23.976 | 4 | Tilt Up Shot, then Pan Left Shot | Combinational | [YouTube](https://www.youtube.com/watch?v=vdtqSaJO-iM) |
| 10 | Whiplash | `018_Whiplash.mp4` | 04:05:10–04:10:10 | 29.97 | 5 | Pan Left Shot, then Pan Right Shot, then Pan Left Shot | Combinational | [YouTube](https://www.youtube.com/watch?v=ZZY-Ytrw2co) |

> 链接均为 YouTube（MOVIECLIPS 频道等），带 `&t=` 起播秒数；`duration_seconds` 是片段实际时长（64 条为 5.0 秒，其余 1.4–10 秒）。
>
> [!warning] 时间码口径陷阱：`start_frame`/`end_frame` 字段实际是 **HH:MM:SS 时间码**（不是帧号），而且 **`end - start` 的时间码差 ≠ `duration_seconds`**——128 条里 122 条的比值恰好是 **60**（例：`duration=5s` 的片段写成 `00:25:00–00:30:00`，时间码差 300 秒 = 5×60），其余 6 条因秒数取整落在 49–66 倍。**定位片段请用 `link` 的 `&t=` 起点 + `duration_seconds`，不要用时间码相减。**

## 五、运镜词表中英对照（写提示词直接用）

### 5.1 论文的五类运动分类

| 分类（论文 5 类） | 中文 | 包含的标注标签 |
| :--- | :--- | :--- |
| Static | 静态 | Fixed Shot |
| Translation | 平移（前后/横移/升降） | Dolly In Shot、Dolly Out Shot、Trucking Left Shot、Trucking Right Shot |
| Rotation | 转动（摇/俯仰/滚转） | Pan Left Shot、Pan Right Shot、Tilt Up Shot、Tilt Down Shot、Rolling Clockwise Shot、Rolling Counterclockwise Shot |
| Zoom | 光学变焦 | Zoom In Shot、Zoom Out Shot |
| Crane/Tracking | 摇臂与跟拍 | Crane Shot、Tracking Shot |
| Combined | 组合 | Combinational Shot |

> 论文 §3.1 按 CameraBench 把运镜分五类：**Translation**（truck 横移 / dolly 前后 / pedestal 升降）、**Rotation**（pan 水平摇 / tilt 俯仰 / roll 滚转）、**Zoom**（光学变焦）、**Static**（固定）、**Combined**（组合）。CineTechBench 的 15 个标签把 Translation 细分为 Dolly In/Out、Trucking Left/Right，把 Rotation 细分为 Pan/Tilt 左右上下 + Rolling 顺/逆时针。

### 5.2 15 个基础标签（中英 + 一句话）

| 英文 | 中文 | 一句话 |
| :--- | :--- | :--- |
| Crane Shot | 摇臂镜头 | 摄影机装在摇臂上做升降/横移/复杂弧线运动，视野宏大 |
| Dolly In Shot | 推镜 Dolly In | 机身沿轨道向主体推进，逐渐逼近、强调主体或加压 |
| Dolly Out Shot | 拉镜 Dolly Out | 机身沿轨道远离主体，视野扩大、拉开距离或揭示 |
| Fixed Shot | 固定镜头 | 机位完全不动，无摇移推拉，画面变化只来自被摄主体 |
| Pan Left Shot | 左摇 Pan Left | 机位不动，镜头水平向左转，从右往左揭示空间 |
| Pan Right Shot | 右摇 Pan Right | 机位不动，镜头水平向右转，从左往右揭示空间 |
| Rolling Clockwise Shot | 顺时针滚转 | 绕镜头光轴顺时针旋转，画面倾斜/螺旋，失重感 |
| Rolling Counterclockwise Shot | 逆时针滚转 | 绕镜头光轴逆时针旋转，反向螺旋感 |
| Tilt Down Shot | 下摇 Tilt Down | 机位不动，镜头垂直向下转，逐渐露出下部空间 |
| Tilt Up Shot | 上摇 Tilt Up | 机位不动，镜头垂直向上转，逐渐露出上部空间 |
| Tracking Shot | 跟拍 Tracking | 沿路径跟随主体运动、保持构图一致，常为手持/稳定器 |
| Trucking Left Shot | 左移镜 Truck Left | 机身横向左移，保持对主体的稳定视角，常跟横走 |
| Trucking Right Shot | 右移镜 Truck Right | 机身横向右移，保持稳定视角 |
| Zoom In Shot | 变焦推 Zoom In | 机身不动，焦距变长把主体放大，压缩空间 |
| Zoom Out Shot | 变焦拉 Zoom Out | 机身不动，焦距变短视野变广，主体变小 |

## 六、运镜 QA 模板（原题面结构）

```text
You are an experienced cinematographer and camera movement expert, deeply knowledgeable about
various camera techniques and their visual effects. Carefully analyze this film clip, paying close
attention to how the camera frame changes relative to the scene or subject. Focus on identifying the
primary type of physical movement the camera itself undergoes (e.g. moving along a track, rotating
from a fixed point, or only changing focal length), or determine if the camera remains static.
Identify the most dominant camera movement technique used throughout the entire clip. Select the
option that most accurately describes the core camera movement technique in this clip from the
following choices:
A. <运镜标签1>
B. <运镜标签2>
C. <运镜标签3>
D. <运镜标签4>
Respond only with the letter corresponding to your chosen option (A-D). Do not include any
explanation or additional text.
```

- 128 条题全部为 **4 选 1**，选项从 15 个标签（含组合标签）中抽 4 个；答案字母分布见第一节。
- 判分脚本：`eval/video_qa_*.py`，用 `QA.answer` 与模型输出比对；论文还按 Static / Translation / Rotation / Zoom / Combined 分组统计（见 [[01_CineTechBench论文笔记]] 表 2）。

## 七、复算口径与许可

- 类型计数按 `type` 原字符串；组合拆解按 15 个基础标签做子串匹配（长标签优先，避免 `Dolly In` 误吃 `Dolly Out`）。
- 时长/帧率取字段原值，未按帧数重算。
- 许可 **CC BY-NC-ND 4.0**；片段版权归原片方，数据集只给 YouTube 链接；本地未下载视频，仅归档标注 JSON。

---

> [!nav] 关联导航
> 上级：[[00_数据集总览]] ｜ 同级：[[01_CineTechBench_七维标注体系]] ｜ [[02_CineTechBench_标注样例与统计]]
> 原始数据：`_原始数据/CineTechBench/annotations/video_annotation.json ｜ _原始数据/CineTechBench/eval/OPTIONS_video.py`
