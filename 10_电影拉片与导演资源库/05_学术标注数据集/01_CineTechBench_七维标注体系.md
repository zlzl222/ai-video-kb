---
title: 01_CineTechBench_七维标注体系
date: 2026-12-02
category: 数据集
tags:
  - 数据集
  - CineTechBench
  - 镜头语言
  - 景别
  - 运镜
  - 光线
  - 色彩
  - 构图
  - 焦距
source: https://arxiv.org/abs/2505.15145 ｜ https://github.com/PRIS-CV/CineTechBench ｜ HF: Xinran0906/CineTechBench
license: CC BY-NC-ND 4.0
---

# 🎬 CineTechBench 七维标注体系：6 个图像维度 + 1 个运镜维度

> [!abstract] 这一页是什么
> CineTechBench 的标签字典：**景别 Scale / 角度 Angle / 构图 Composition / 光线 Lighting / 色彩 Colors / 焦距 Focal Lengths** 六个静态维度（610 张图，逐图 1 个标签）+ **运镜 Movement**（128 个片段，15 个基础标签 + 组合标注）。每个标签都抄录论文/`OPTIONS.py` 的判定要点并译成中文，附**逐标签复算计数**。写提示词或拉片时，可直接把这里的英文术语当「专业锚点」。

## 一、数据集构成（从本地 JSON 复算）

| 组成部分 | 文件 | 条数 | 平均长度 / 说明 |
| :--- | :--- | :--- | :--- |
| 图像 QA（6 维） | `image_annotation.json` | **610** | 每条 = 1 图 + 1 个标签题；每题 2–7 个选项、答 1 个字母 |
| 视频 QA（运镜） | `video_annotation.json` | **128** | 每条 = 1 片段（2–10 秒）+ 4 选 1 运镜题 |
| 图像长描述 | `image_description_annotation.json` | **100** | 平均约 176 词（论文 §3.2） |
| 视频长描述 | `video_annotation.json` 内 `description` | **128** | 平均约 168 词（论文 §3.2） |
| 影片元数据 | `movie_meta.json` | **129** | 片名/年份/类型/IMDb 链接/剧情摘要 |
| 影片覆盖（去重） | 图像 + 视频 | **124 部** | 图像 84 部、视频 86 部（128 条片段中 127 条可对齐元数据表、覆盖 85 部；另 1 条《Asteroid City》不在 129 部表内）；两者交集 46 部、并集 124 部 |
| 年份跨度 | `movie_meta.json` | **1931–2024** | 128 部有年份，1 部（Capharnaüm）缺 `Year` 字段 |
| 类型（Genre） | `movie_meta.json` | **50 种** | 论文附录称 48 种，按原始字符串去重为 50 种（`SuperHero`/`Superhero` 等大小写重复） |

## 二、六个图像维度：标签表（含复算计数）

### 2.1 总览

| 维度 | 原始 Category 字段 | 标签数 | 标注条数 | 题型 | 占 610 图比例 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 景别 | Scale（Scale） | 7 个标签 | 140 条 | 7 选 1 | 23.0% |
| 角度 | Angle（Angle） | 7 个标签 | 120 条 | 3 选 1 / 4 选 1（共 2 套选项） | 19.7% |
| 构图 | Compostion（Composition） | 7 个标签 | 120 条 | 7 选 1 | 19.7% |
| 光线 | Lighting（Lighting） | 7 个标签 | 110 条 | 2 选 1 / 3 选 1（共 3 套选项） | 18.0% |
| 色彩 | Colors（Colors） | 6 个标签 | 60 条 | 6 选 1 | 9.8% |
| 焦距 | Focal Lengths（Focal Lengths） | 5 个标签 | 60 条 | 5 选 1 | 9.8% |

> 口径：`Category` 原字段把 Composition 拼成了 **Compostion**（数据里的原始拼写，本库笔记统一写 Composition 但计数按原字段）；每个图像维度只标 1 个主标签，所以各维计数之和 = 610 = 图像 QA 总数。

### 2.2 Scale 景别（140 条）

| 标签（英文，原始字段） | 中文（本库译名） | 计数 | 占比 | 一句话解释 |
| :--- | :--- | :--- | :--- | :--- |
| Long Shot | 全景 LS | 43 | 30.7% | 全身入画并带大量环境，主体占比较小 |
| Extreme Long Shot | 大远景 ELS（建立镜头） | 29 | 20.7% | 环境主导、人物极小，多用于交代地理/建立场景 |
| Medium Close-Up | 近景 MCU | 24 | 17.1% | 胸部以上，面部细节与肢体语言兼顾 |
| Close-Up | 特写 CU | 22 | 15.7% | 拍脸/头或重要物件占满画面，人物约头肩，强调表情与情绪 |
| Medium Shot | 中景 MS | 12 | 8.6% | 腰部以上，表情、动作与环境信息平衡，最常用的叙事景别 |
| Medium Long Shot | 中远景 MLS（七分身） | 6 | 4.3% | 膝盖以上，保留人物姿态同时交代更多环境 |
| A.Extreme Close-Up | 大特写 ECU（原文带 A. 前缀） | 4 | 2.9% | 极紧画框只拍眼睛/嘴/戒指等局部细节，几乎不带环境；这 4 条原始标注多写了选项前缀 A. |

> 判定要点：看「主体被切到哪」——眼睛/嘴（ECU）→ 头肩（CU）→ 胸（MCU）→ 腰（MS）→ 膝（MLS）→ 全身（LS）→ 环境吞没人（ELS）。

### 2.3 Angle 角度（120 条）

| 标签（英文，原始字段） | 中文（本库译名） | 计数 | 占比 | 一句话解释 |
| :--- | :--- | :--- | :--- | :--- |
| Low Angle Shot | 低角度/仰拍 | 35 | 29.2% | 摄影机低于主体向上拍，人显大、强、压迫 |
| High Angle Shot | 高角度/俯拍 | 29 | 24.2% | 摄影机高于主体向下拍，人显小、弱、被动 |
| Bird's Eye View | 鸟瞰/正俯视 | 23 | 19.2% | 正上方垂直俯视，强调空间布局与几何图案 |
| Back Shot | 背面/背身 | 11 | 9.2% | 从背后拍主体背/肩，含过肩镜头 |
| Profile Shot | 侧面/正侧 | 11 | 9.2% | 正侧 90° 拍，强调轮廓、剪影与手势 |
| Diagonal Angle | 斜侧角 | 9 | 7.5% | 介于正面与侧面/背面之间（约 30°–60°），立体感强 |
| Worm's Eye View | 虫视/极仰 | 2 | 1.7% | 近乎从地面垂直向上，主体极大或建筑高耸 |

> YouTube/教学材料常把角度分两套题：**竖向**（高/低/鸟瞰/虫视，4 选 1，89 条）与**水平向**（斜侧/侧面/背面，3 选 1，31 条）——这就是同一维度出现两种选项数的原因（见 [[02_CineTechBench_标注样例与统计]]）。

### 2.4 Composition 构图（120 条）

| 标签（英文，原始字段） | 中文（本库译名） | 计数 | 占比 | 一句话解释 |
| :--- | :--- | :--- | :--- | :--- |
| Rule of Thirds | 三分法 | 57 | 47.5% | 画面切九宫格，主体放在线上或交点，自然平衡 |
| Symmetrical | 对称构图 | 18 | 15.0% | 画面元素左右/上下镜像平衡，秩序与和谐 |
| Framing | 框景/框架构图 | 17 | 14.2% | 用门窗、树木等前景元素框住主体，聚焦视线 |
| Central | 中心构图 | 14 | 11.7% | 主体放在画面正中，直接、强烈、正面 |
| Diagonal | 对角线构图 | 9 | 7.5% | 用斜线引导视线，制造动感、纵深与不安（含荷兰角） |
| Curved Line | 曲线构图 | 4 | 3.3% | 用弯曲的线（路、身体姿态）引导视线、制造流动感 |
| Horizontal | 水平线构图 | 1 | 0.8% | 元素沿水平轴排列，强调宽度与稳定 |

> 判定要点：看「视线/线条/主体位置」——左右对称（Symmetrical）、正中（Central）、斜线（Diagonal）、九宫格交点（Rule of Thirds）、前景框（Framing）、曲线（Curved Line）、水平轴（Horizontal）。

### 2.5 Lighting 光线（110 条）

| 标签（英文，原始字段） | 中文（本库译名） | 计数 | 占比 | 一句话解释 |
| :--- | :--- | :--- | :--- | :--- |
| Hard Light | 硬光 | 26 | 23.6% | 小面积直射光源，阴影边缘锐利、对比高 |
| Soft Light | 柔光 | 20 | 18.2% | 大面积/散射光源，明暗过渡柔和 |
| Side Light | 侧光 | 18 | 16.4% | 90° 侧向打光，一侧亮一侧暗，塑造体积/善恶感 |
| Low Key | 低调光 | 16 | 14.5% | 强反差、深阴影，主光为主几乎不补光，戏剧/黑色电影感 |
| High Key | 高调光 | 16 | 14.5% | 明亮均匀、阴影很少，靠多灯/大面积柔光降低反差 |
| Top Light | 顶光 | 8 | 7.3% | 光源在正上方，阴影向下，强调面部上轮廓/眼窝 |
| Back Light | 逆光 | 6 | 5.5% | 光源在主体后方，形成轮廓光/光环，分离前后景 |

> 光线维度实际拆成 3 个子问题：**强度**（High Key / Low Key，2 选 1）、**质感**（Hard / Soft，2 选 1）、**方向**（Back / Side / Top，3 选 1）。论文 §E 指出「方向」是全场最难子类。

### 2.6 Colors 色彩（60 条）

| 标签（英文，原始字段） | 中文（本库译名） | 计数 | 占比 | 一句话解释 |
| :--- | :--- | :--- | :--- | :--- |
| Yellow | 黄色 | 23 | 38.3% | 明亮温暖，可表快乐/能量，也可表警觉/焦虑/欺骗 |
| Blue | 蓝色 | 12 | 20.0% | 冷而平静，常表宁静/忧郁/疏离/内省 |
| Red | 红色 | 11 | 18.3% | 暖而强烈，常用于危险/激情/愤怒/紧迫，把注意力钉在画面上 |
| Green | 绿色 | 7 | 11.7% | 自然/生长/和谐；特定语境可表嫉妒、腐败或毒性 |
| Black and White | 黑白 | 5 | 8.3% | 去掉色相，靠明暗对比强调质感/构图/光影，常显经典、戏剧或怀旧 |
| Purple | 紫色 | 2 | 3.3% | 传统上关联王室/奢华/神秘/灵性，可显精致也可显奇幻 |

> 一律 6 选 1（红/黄/蓝/绿/紫/黑白），判定「主导色/整体色板」，不是找画面里任意一个彩色物体。

### 2.7 Focal Lengths 焦距（60 条）

| 标签（英文，原始字段） | 中文（本库译名） | 计数 | 占比 | 一句话解释 |
| :--- | :--- | :--- | :--- | :--- |
| Standard Lens | 标准镜头 | 21 | 35.0% | 35–50mm，接近人眼视野，无明显畸变，最通用 |
| Medium Focal Lens | 中焦镜头（标注字段写法） | 13 | 21.7% | 50–85mm，适度压缩空间；标注 JSON 写作 Medium Focal Lens |
| Macro Lens | 微距镜头 | 10 | 16.7% | 高放大倍率（1:1 或更高）、极近对焦，拍微小细节 |
| Telephoto Lens | 长焦镜头 | 8 | 13.3% | >85mm，视角窄、背景压缩强，远物拉近 |
| Fisheye Lens | 鱼眼镜头 | 8 | 13.3% | 8–16mm 超广（约 180°），画面弯曲畸变 |

> 注意：**标注字段用的是 `Medium Focal Lens` / `Macro Lens`，而论文 Table 7 与 `OPTIONS.py` 写作 `Medium Focal Length` / `Macro Lens`**（`OPTIONS.py` 里还把 Macro 拼成 `Macro Lengs`）。本库计数按标注字段原字符串。

## 三、第七维：运镜 Movement（128 个片段）

CineTechBench 的运镜维度跟着 CameraBench 分为 5 类：**Translation**（dolly/truck）、**Rotation**（pan/tilt/roll）、**Zoom**、**Static**、**Combination**；落到标注上是 15 个基础标签 + 组合描述。完整统计、组合拆解与 10 条样例行见 [[03_CineTechBench_视频运镜标注]]，这里只给标签清单：

| 基础运镜（英文） | 中文 | 片段数（Single） | 归属 |
| :--- | :--- | :--- | :--- |
| Fixed Shot | 固定镜头 | 11 | Static |
| Dolly In Shot | 推镜 | 14 | Translation |
| Dolly Out Shot | 拉镜 | 10 | Translation |
| Trucking Left Shot | 左移镜 | 3 | Translation |
| Trucking Right Shot | 右移镜 | 4 | Translation |
| Crane Shot | 摇臂镜头 | 15 | 升降/弧线（单独列） |
| Tracking Shot | 跟拍 | 8 | 跟拍（单独列） |
| Pan Left Shot | 左摇 | 6 | Rotation |
| Pan Right Shot | 右摇 | 9 | Rotation |
| Tilt Up Shot | 上摇 | 7 | Rotation |
| Tilt Down Shot | 下摇 | 5 | Rotation |
| Rolling Clockwise Shot | 顺时针滚转 | 2 | Rotation |
| Rolling Counterclockwise Shot | 逆时针滚转 | 2 | Rotation |
| Zoom In Shot | 变焦推 | 5 | Zoom |
| Zoom Out Shot | 变焦拉 | 2 | Zoom |
| （组合）Combinational | 组合运镜 | 25 | Combination |

## 四、标注 QA 模板（从 JSON 原样抄，可直接复用）

CineTechBench 的题面固定为「**角色设定 + 观察要点 + 选项列表 + 只答字母**」，答案在 `QA.Answer`。三种模板：

**模板 1：单维 7 选 1（Scale / Composition 用，Colors 6 选 1、Focal 5 选 1 同理）**

```text
You are a film director skilled at cinematography. Evaluate this image with attention to the
「维度提示」. Consider 「观察要点」. Select the most accurate option of the 「维度名称」:
A.[标签1]
B.[标签2]
...
Respond with only the letter corresponding to your choice (A-G). Do not include any explanation.
```

**模板 2：角度维度分两组题（竖向 4 选 1 / 水平向 3 选 1）**

```text
... Evaluate this image with attention to the camera angle. Consider the camera's position
relative to the subject. Think about the emotional implication of the angle—does it suggest
power, vulnerability, neutrality, or disorientation? Select the most accurate option of the
camera angle:
A.High Angle Shot  B.Low Angle Shot  C.Bird's Eye View  D.Worm's Eye View
（或 A.Diagonal Angle  B.Profile Shot  C.Back Shot）
```

**模板 3：运镜维度 4 选 1（视频）**

```text
You are an experienced cinematographer and camera movement expert ... Carefully analyze this
film clip ... Focus on identifying the primary type of physical movement the camera itself
undergoes ... Select the option that most accurately describes the core camera movement
technique in this clip from the following choices:
A. ...  B. ...  C. ...  D. ...
Respond only with the letter corresponding to your chosen option (A-D).
```

> 注意：题面里**不写维度中文名**，只给英文术语；`Type` 字段是标签编号（A–G），不是答案字母——原因与逐行验证见 [[02_CineTechBench_标注样例与统计]]。

## 五、许可与出处

- **许可**：Creative Commons **CC BY-NC-ND 4.0**（HF 数据集卡片 `license: cc-by-nc-nd-4.0` + README「License and Data Usage Policy」）。要点：① 必须署名并引用论文；② **禁止商业使用**；③ **禁止演绎再分发**（只能原样分发标注）。
- **论文**：Xinran Wang 等，*CineTechBench: A Benchmark for Cinematographic Technique Understanding and Generation*，[arXiv:2505.15145](https://arxiv.org/abs/2505.15145)，NeurIPS 2025 poster。中文笔记见 [[01_CineTechBench论文笔记]]。
- **代码/数据**：[github.com/PRIS-CV/CineTechBench](https://github.com/PRIS-CV/CineTechBench) ｜ HF [Xinran0906/CineTechBench](https://huggingface.co/datasets/Xinran0906/CineTechBench)。
- **影像版权**：数据集不托管图片/视频，只提供 IMDb / YouTube 链接；原片版权归片方，需要时按链接自行获取（本库未批量下载）。

## 六、复算口径

- 各维计数 = `image_annotation.json` 中该 `Category` 且该 `Annotation` 的行数，**按原始字符串精确匹配**（含 `A.Extreme Close-Up` 这种带前缀的 4 条，见下篇数据质量节）。
- 选项数 = 该行 `QA.Prompt` 里 `A.`–`H.` 行号数量。
- 影片数 = 图像按 `URL` 的 IMDb id 对齐 `movie_meta.link`；视频按 `movie_id` 对齐（补零/不补零两种写法都尝试）。
- 论文引用数字（610/128/100/128/129、176/168 词）与 JSON 复算数字一致；论文未给逐标签分布，本表分布为本库复算。

---

> [!nav] 关联导航
> 上级：[[00_数据集总览]] ｜ 同级：[[02_CineTechBench_标注样例与统计]] ｜ [[03_CineTechBench_视频运镜标注]] ｜ [[01_CineTechBench论文笔记]]
> 原始数据：`_原始数据/CineTechBench/annotations/ ｜ _原始数据/CineTechBench/eval/OPTIONS.py`
