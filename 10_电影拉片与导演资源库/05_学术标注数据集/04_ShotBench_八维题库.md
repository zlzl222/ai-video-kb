---
title: 04_ShotBench_八维题库
date: 2026-12-02
category: 数据集
tags:
  - 数据集
  - ShotBench
  - VLM评测
  - 镜头语言
  - 题库
source: https://arxiv.org/abs/2506.21356 ｜ https://github.com/Vchitect/ShotBench ｜ HF: Vchitect/ShotBench
license: HF 数据集卡片 license: apache-2.0；影像素材版权归原片方
---

# 📝 ShotBench 八维题库：3,572 道专家四选一（8 维 / 图 3,108 + 视频 464）

> [!abstract] 这一页是什么
> ShotBench 是「考 VLM 懂不懂镜头语言」的基准题库：**3,572 道四选一**，来自 200+ 部（主要为奥斯卡最佳摄影提名）影片的 **3,049 张图 + 464 个视频片段**，覆盖 8 个维度。本页给**逐维题量/答案分布/缩写表/每类 2–3 道样题**，并说明媒体包（2.17GB 图 + 1.17GB 视频）为什么没下、怎么自己下。要读「24 个模型考得怎么样」，去 [[02_ShotBench论文笔记]]。

## 一、规模与结构（从 `test.tsv` 复算）

| 指标 | 数值 | 口径 |
| :--- | :--- | :--- |
| 题目总数 | **3,572** | `test.tsv` 数据行数（3573 行含表头） |
| 图题 | **3,108**（87.0%） | `type` 列 = `["image"]` |
| 视频题 | **464**（13.0%） | `type` 列 = `["video"]`；全部属 `camera movement` 维度 |
| 图片文件（去重） | **3,049** | `path` 列去重 |
| 视频文件（去重） | **464** | `path` 列去重 |
| 选项 | 全部 **4 选 1**（A–D） | `options` 列 JSON 恰好 4 个键（3,572 行无例外） |
| 答案 | A 858 / B 865 / C 907 / D 942 | 答案分布较均衡，多数类基线约 26.4% |
| 维度 | **8 个** | 见缩写表 |
| 影片数 | 论文称 **200+ 部**；本地 TSV 不含片名，无法复算 | 论文 §3/§5 |
| index | 1–3,572 连续 | 校验通过 |

## 二、8 维缩写表（论文 Table 2 口径）

| category（TSV 原字段） | 缩写 | 中文 | 题量 | 占比 | 图题 / 视频题 | 统一题干 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| shot size | SS | 景别 | 485 | 13.6% | 485 / 0 | `What's the shot size of this shot?` |
| shot framing | SF | 景框/人物组合 | 445 | 12.5% | 445 / 0 | `What's the shot framing of this shot?` |
| camera angle | CA | 摄影角度 | 455 | 12.7% | 455 / 0 | `What's the camera angle of this shot?` |
| lens size | LS | 镜头尺寸（焦段） | 489 | 13.7% | 489 / 0 | `What's the lens size of this shot?` |
| lighting type | LT | 光源类型 | 405 | 11.3% | 405 / 0 | `What's the lighting type of this shot?` |
| lighting | LC | 光照条件 | 350 | 9.8% | 350 / 0 | `What's the lighting of this shot?` |
| composition | SC | 构图 | 479 | 13.4% | 479 / 0 | `What's the composition of this shot?` |
| camera movement | CM | 运镜 | 464 | 13.0% | 0 / 464 | `What's the camera movement in this movie shot?` |

> 注意两个易混维度：**`lighting type`（LT，光源类型：日光/月光/荧光灯…）** 与 **`lighting`（LC，光照条件：侧光/逆光/剪影/硬光/柔光…）**；`lens size`（LS，焦段：广角/标准/长焦/超广鱼眼）不要和 `shot size`（SS，景别）混。8 个维度全部按英文 category 字段统计，共 3,572 题。

## 三、答案分布

### 3.1 总分布

| 答案 | 题数 | 占比 |
| :--- | :--- | :--- |
| A | 858 | 24.0% |
| B | 865 | 24.2% |
| C | 907 | 25.4% |
| D | 942 | 26.4% |

### 3.2 分维度答案分布

| 维度 | 题数 | A | B | C | D |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 景别（SS） | 485 | 108（22.3%） | 112（23.1%） | 133（27.4%） | 132（27.2%） |
| 景框/人物组合（SF） | 445 | 119（26.7%） | 95（21.3%） | 96（21.6%） | 135（30.3%） |
| 摄影角度（CA） | 455 | 110（24.2%） | 109（24.0%） | 108（23.7%） | 128（28.1%） |
| 镜头尺寸（焦段）（LS） | 489 | 119（24.3%） | 115（23.5%） | 136（27.8%） | 119（24.3%） |
| 光源类型（LT） | 405 | 103（25.4%） | 110（27.2%） | 99（24.4%） | 93（23.0%） |
| 光照条件（LC） | 350 | 81（23.1%） | 84（24.0%） | 94（26.9%） | 91（26.0%） |
| 构图（SC） | 479 | 113（23.6%） | 125（26.1%） | 117（24.4%） | 124（25.9%） |
| 运镜（CM） | 464 | 105（22.6%） | 115（24.8%） | 124（26.7%） | 120（25.9%） |

> 用途：计算「多数类基线」和「随机基线（25%）」。运镜维度答案略偏 C（124/464），教程里引用模型准确率时应同时给出基线。

## 四、每维 2–3 道样题（题干 / 选项 / 答案）

> 样题按「答案字母互不相同」抽 3 道/维，均为 `test.tsv` 原文；✅ 标正确项。媒体路径对应 `images.tar`/`videos.tar` 解压后的相对路径。

### 景别（SS，`shot size`）

**样题（index 1，image，媒体 `image/YWE9AAUK.jpg`）**

> 题干：What's the shot size of this shot?
>
> - A. Extreme Close Up
> - B. Medium Close Up
> - C. Close Up
> - D. Medium Wide ✅
> 答案：**D**

**样题（index 2，image，媒体 `image/5SH7T7UD.jpg`）**

> 题干：What's the shot size of this shot?
>
> - A. Extreme Wide
> - B. Medium Close Up
> - C. Wide ✅
> - D. Medium Wide
> 答案：**C**

**样题（index 3，image，媒体 `image/YQX0432O.jpg`）**

> 题干：What's the shot size of this shot?
>
> - A. Extreme Close Up
> - B. Close Up ✅
> - C. Extreme Wide
> - D. Medium Close Up
> 答案：**B**

### 景框/人物组合（SF，`shot framing`）

**样题（index 486，image，媒体 `image/GBNT54G6.jpg`）**

> 题干：What's the shot framing of this shot?
>
> - A. Insert, Single
> - B. Group shot, Over the shoulder ✅
> - C. 2 shot, Insert
> - D. Establishing shot, Insert
> 答案：**B**

**样题（index 488，image，媒体 `image/OATP6J2J.png`）**

> 题干：What's the shot framing of this shot?
>
> - A. Group shot ✅
> - B. 2 shot
> - C. Establishing shot
> - D. Over the shoulder
> 答案：**A**

**样题（index 490，image，媒体 `image/SQ2C4A8Z.jpg`）**

> 题干：What's the shot framing of this shot?
>
> - A. 2 shot, Insert
> - B. Establishing shot, Group shot
> - C. 2 shot, 3 shot
> - D. 2 shot, Over the shoulder ✅
> 答案：**D**

### 摄影角度（CA，`camera angle`）

**样题（index 931，image，媒体 `image/RLWTMT7B.jpg`）**

> 题干：What's the camera angle of this shot?
>
> - A. High angle, Low angle
> - B. High angle, Overhead
> - C. Aerial, Overhead
> - D. Aerial, High angle ✅
> 答案：**D**

**样题（index 932，image，媒体 `image/ZPRLV7K6.jpg`）**

> 题干：What's the camera angle of this shot?
>
> - A. Dutch angle
> - B. High angle ✅
> - C. Aerial
> - D. Overhead
> 答案：**B**

**样题（index 933，image，媒体 `image/ZI3BISHF.jpg`）**

> 题干：What's the camera angle of this shot?
>
> - A. Aerial
> - B. Low angle
> - C. High angle ✅
> - D. Overhead
> 答案：**C**

### 镜头尺寸（焦段）（LS，`lens size`）

**样题（index 1386，image，媒体 `image/5ZZAZSA3.jpg`）**

> 题干：What's the lens size of this shot?
>
> - A. Medium ✅
> - B. Ultra Wide / Fisheye
> - C. Long Lens
> - D. Wide
> 答案：**A**

**样题（index 1388，image，媒体 `image/5IZ9LTXH.jpg`）**

> 题干：What's the lens size of this shot?
>
> - A. Long Lens
> - B. Wide ✅
> - C. Ultra Wide / Fisheye
> - D. Medium
> 答案：**B**

**样题（index 1389，image，媒体 `image/4KTWFAOQ.jpg`）**

> 题干：What's the lens size of this shot?
>
> - A. Long Lens
> - B. Wide
> - C. Medium ✅
> - D. Ultra Wide / Fisheye
> 答案：**C**

### 光源类型（LT，`lighting type`）

**样题（index 1875，image，媒体 `image/XHDRBTDB.jpg`）**

> 题干：What's the lighting type of this shot?
>
> - A. Fluorescent
> - B. Overcast
> - C. Daylight ✅
> - D. Firelight
> 答案：**C**

**样题（index 1876，image，媒体 `image/FZXK830Z.jpg`）**

> 题干：What's the lighting type of this shot?
>
> - A. Daylight, Mixed light, Practical light
> - B. Artificial light, Firelight, Practical light ✅
> - C. Artificial light, Firelight, LED
> - D. Artificial light, Fluorescent, LED
> 答案：**B**

**样题（index 1877，image，媒体 `image/FL9P2SFK.jpg`）**

> 题干：What's the lighting type of this shot?
>
> - A. Artificial light, Daylight ✅
> - B. Artificial light, Tungsten
> - C. Daylight, HMI
> - D. Firelight, Mixed light
> 答案：**A**

### 光照条件（LC，`lighting`）

**样题（index 2280，image，媒体 `image/9XOPC6JK.jpg`）**

> 题干：What's the lighting of this shot?
>
> - A. Low contrast, Soft light, Top light ✅
> - B. Backlight, Edge light, Soft light
> - C. High contrast, Silhouette, Soft light
> - D. Edge light, Low contrast, Soft light
> 答案：**A**

**样题（index 2282，image，媒体 `image/XM75NHBI.jpg`）**

> 题干：What's the lighting of this shot?
>
> - A. Hard light
> - B. Top light ✅
> - C. High contrast
> - D. Underlight
> 答案：**B**

**样题（index 2283，image，媒体 `image/65HBX6UL.jpg`）**

> 题干：What's the lighting of this shot?
>
> - A. Hard light, Silhouette, Underlight
> - B. Hard light, Soft light, Underlight
> - C. Backlight, Hard light, Low contrast
> - D. Edge light, Hard light, Top light ✅
> 答案：**D**

### 构图（SC，`composition`）

**样题（index 2630，image，媒体 `image/YH7UTRCX.jpg`）**

> 题干：What's the composition of this shot?
>
> - A. Balanced ✅
> - B. Right heavy
> - C. Left heavy
> - D. Center
> 答案：**A**

**样题（index 2632，image，媒体 `image/UV3CUGRR.jpg`）**

> 题干：What's the composition of this shot?
>
> - A. Symmetrical
> - B. Left heavy
> - C. Balanced ✅
> - D. Short side
> 答案：**C**

**样题（index 2637，image，媒体 `image/LXOUDPXD.jpg`）**

> 题干：What's the composition of this shot?
>
> - A. Short side
> - B. Symmetrical
> - C. Center
> - D. Balanced ✅
> 答案：**D**

### 运镜（CM，`camera movement`）

**样题（index 3109，video，媒体 `video/L85T-a6JUUw.mp4_48.mp4`）**

> 题干：What's the camera movement in this movie shot?
>
> - A. Zoom in
> - B. Arc
> - C. Pan left
> - D. Pull out ✅
> 答案：**D**

**样题（index 3110，video，媒体 `video/u111KCzMYNg.webm_22.mp4`）**

> 题干：What's the camera movement in this movie shot?
>
> - A. Pan left, then tilt down.
> - B. Pan right, then tilt up. ✅
> - C. Push in, then tilt up.
> - D. Push in, then tilt down.
> 答案：**B**

**样题（index 3114，video，媒体 `video/L-L23XzHX9w.webm_156.mp4`）**

> 题干：What's the camera movement in this movie shot?
>
> - A. Push in
> - B. Static shot
> - C. Tilt up ✅
> - D. Camera roll
> 答案：**C**


## 五、选项术语表（8 维各出现过哪些标签）

| 维度 | 选项术语（出现次数前若干） |
| :--- | :--- |
| 景别（SS） | Wide（304） ｜ Close Up（300） ｜ Extreme Wide（298） ｜ Medium Close Up（289） ｜ Medium Wide（275） ｜ Medium（269） ｜ Extreme Close Up（265） |
| 景框/人物组合（SF） | Single（308） ｜ Insert（295） ｜ 2 shot（290） ｜ Group shot（284） ｜ Establishing shot（283） ｜ Over the shoulder（271） ｜ 3 shot（269） |
| 摄影角度（CA） | Aerial（413） ｜ Overhead（401） ｜ Low angle（396） ｜ High angle（394） ｜ Dutch angle（394） |
| 镜头尺寸（焦段）（LS） | Long Lens（509） ｜ Wide（504） ｜ Ultra Wide / Fisheye（494） ｜ Medium（493） |
| 光源类型（LT） | Daylight（253） ｜ Artificial light（238） ｜ Mixed light（209） ｜ Firelight（198） ｜ Overcast（188） ｜ Practical light（188） ｜ Sunny（186） ｜ Moonlight（176） ｜ Fluorescent（171） ｜ HMI（154） ｜ Tungsten（24） ｜ LED（15） |
| 光照条件（LC） | Side light（216） ｜ Backlight（213） ｜ High contrast（205） ｜ Silhouette（203） ｜ Edge light（202） ｜ Underlight（201） ｜ Top light（200） ｜ Hard light（200） ｜ Soft light（196） ｜ Low contrast（164） |
| 构图（SC） | Center（348） ｜ Balanced（342） ｜ Symmetrical（333） ｜ Right heavy（327） ｜ Left heavy（326） ｜ Short side（324） |
| 运镜（CM） | Push in（163） ｜ Pull out（144） ｜ Static shot（126） ｜ Zoom in（124） ｜ Boom up（124） ｜ Tilt down（105） ｜ Pan right（103） ｜ Pan left（101） ｜ Move to the right（100） ｜ Tilt up（99） ｜ Zoom out（91） ｜ Boom down（89） ｜ Move to the left（80） ｜ Arc（77） ｜ Camera roll（74） ｜ Static（12） ｜ Dolly zoom（11） ｜ then Pan right.（8） ｜ Trucking right（7） ｜ Boom up and Pan right（7） ｜ Boom up and Tilt down（7） ｜ Boom down and Tilt down（7） ｜ Boom down and Pan left（7） ｜ Pull out and Pan right（6） ｜ Boom down and Pan right（6） ｜ then Tilt down.（6） ｜ Push in and Pan right（6） ｜ Trucking left（5） ｜ Push in and Tilt up（5） ｜ Push in and Tilt down（5） |

> 选项术语是**复合标签**：同一题四个选项可能是「A. Medium Wide」「B. Close Up」这种单标签，也可能是「A. Artificial light, Firelight, Practical light」这种多标签组合（尤其 lighting 维度）。做自建题库时，建议先固定每维的术语全集再抽选项。

## 六、媒体包未下载说明（本地只有题库）

ShotBench 的题库（`test.tsv`，695,645 B）在本地，**图片/视频媒体包没有下载**：

| HF 文件 | 字节数 | 换算 | 本地状态 |
| :--- | :--- | :--- | :--- |
| `images.tar` | 2,169,733,120 | 2.17 GB | ❌ 未下载（按用户要求只做样本与说明） |
| `videos.tar` | 1,174,415,360 | 1.17 GB | ❌ 未下载 |
| `test.tsv` | 695,645 | 0.70 MB | ✅ 已归档为 `_原始数据/ShotBench/test.tsv`（与 HF 仓库同名文件字节数一致） |
| 仓库总计（usedStorage） | 3,344,277,802 | 3.34 GB | — |

**自己补下载（镜像 + 只下需要的文件）**：

```bash
export HF_ENDPOINT=https://hf-mirror.com
mkdir -p ShotBench && cd ShotBench
# 只下题库
huggingface-cli download --repo-type dataset Vchitect/ShotBench test.tsv --local-dir .
# 需要图/视频评测时再下媒体包（共约 3.34 GB）
huggingface-cli download --repo-type dataset Vchitect/ShotBench images.tar videos.tar --local-dir .
tar -xvf images.tar && tar -xvf videos.tar
```

> 解压后目录结构：`image/<id>.jpg|png`、`video/<YouTubeID>.webm|mp4_<片段号>.mp4`；`test.tsv` 的 `path` 列即相对路径（如 `['image/YWE9AAUK.jpg']`、`['video/L85T-a6JUUw.mp4_48.mp4']`）。媒体来自影片，版权归原片方，仅研究用途。

## 七、ShotBench 和 CineTechBench 怎么配合用

| 想做的事 | 用哪个 | 原因 |
| :--- | :--- | :--- |
| 查「术语的完整定义/判定要点」 | [[01_CineTechBench_七维标注体系]] | CineTechBench 的 `OPTIONS.py` 每条标签都有完整英文定义 |
| 拿题测模型 / 建自己的 eval set | 本页 3,572 题 | 四选一、答案均衡、有官方 24 模型基线 |
| 看运镜的细分类与组合 | [[03_CineTechBench_视频运镜标注]] | CineTechBench 把运镜拆成 15 标签 + Single/Combinational；ShotBench 运镜题只有 464 道 |
| 训练镜头语言 VLM | [[05_ShotQA_七万问答与获取方式]] | ShotQA 是 ShotBench 同团队的 ~70k 训练集 |

## 八、复算口径与许可

- 所有计数从 `_原始数据/ShotBench/test.tsv` 复算：按 `category`/`type`/`answer` 列分组；媒体数按 `path` 列（Python 列表字面量）去重。
- `type` 列是字符串 `["image"]`/`["video"]`，不是真正的 JSON 数组，本库解析时按字符串分组。
- HF 卡片 `license: apache-2.0`（数据集元数据层面）；图片/视频来自影片，版权归原片方，论文与仓库均声明仅研究/非商业用途。
- 官方评测：VLMEvalKit 统一评测 24 个 VLM，GPT-4o 平均 59.3%（详见 [[02_ShotBench论文笔记]]）。

---

> [!nav] 关联导航
> 上级：[[00_数据集总览]] ｜ 同级：[[05_ShotQA_七万问答与获取方式]] ｜ [[02_ShotBench论文笔记]]
> 原始数据：`_原始数据/ShotBench/test.tsv ｜ _原始数据/ShotBench/eval/`
