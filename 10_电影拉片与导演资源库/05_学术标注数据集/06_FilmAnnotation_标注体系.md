---
title: 06_FilmAnnotation_标注体系
date: 2026-12-02
category: 数据集
tags:
  - 数据集
  - FilmAnnotation
  - XML
  - 逐镜标注
  - 拉片
source: https://github.com/husky-helen/FilmAnnotation ｜ 论文 DOI 10.1145/3241057 ｜ 10.2312/wiced.20171068
license: CeCILL-Libre（README 明示）；仅学术研究
---

# 🎞️ FilmAnnotation 标注体系：一个 XML 里装下一段戏的逐镜拆解

> [!abstract] 这一页是什么
> FilmAnnotation 是 INRIA 团队为「虚拟摄影/电影剪辑模式」研究做的**真实影片片段标注库**：22 个 XML，每个 XML = 1 个影片片段，里面用 `frames`（关键帧的角色位置/朝向/画内部位）＋ `shots`（镜头的起止帧与运镜）＋ `scenes`（镜头顺序组成场景）三层结构，把「一段戏怎么拍」拆成可计算的数据。本页讲**字段含义、值域、fps、数据性质**；每片统计与逐镜表见 [[07_FilmAnnotation_22部影片统计]] 与 `03_FilmAnnotation分镜头表/`。

## 一、来源与版本

| 项目 | 内容 |
| :--- | :--- |
| 仓库 | [github.com/husky-helen/FilmAnnotation](https://github.com/husky-helen/FilmAnnotation) |
| 本地归档版本 | 2020-08-04 快照（22 个 XML + README，约 1.1 MB）；Lead 的抓取清单记为 commit `bd839fcbba` |
| 论文（引用要求） | Wu, Palù, Ranon, Christie. *Thinking Like a Director: Film Editing Patterns for Virtual Cinematographic Storytelling*. ACM TOMM 14(4), 2018. [DOI 10.1145/3241057](https://doi.org/10.1145/3241057)；另见 WICED 2017 *Analyzing Elements of Style in Annotated Film Clips*（DOI 10.2312/wiced.20171068） |
| 许可 | README 明示 **CeCILL-Libre**；同时写明「strictly for academic research purposes」，影片/片段版权归原制作方 |
| 单位 | 片段标注（不是整片）；每个 XML 用 `startFrame`/`endFrame` 标出片段在源视频中的范围 |

> ⚠️ 许可说明：本库抓取清单早期把 FilmAnnotation 记为「未标注」，核对 README 原文后应为 **CeCILL-Libre**（法国自由软件许可证，允许研究使用/修改/再分发，需保留署名与许可）。笔记以仓库 README 为准。

## 二、XML 结构（以 `forrest.xml` 为例）

```xml
<root>
  <version>0.1</version>
  <project path=""><icons path="Icons"/><video id="1" path="https://www.youtube.com/watch?v=..."/></project>
  <header>
    <actor icon="Actors\Forrest.png" id="0" name="Forrest" type="person">
      <part pt-name="Head" pt-type="Head"/> ... <part pt-name="LFoot" pt-type="LFoot"/>
    </actor>
    <source>Manual Annotation from Movies !</source>
    <video fps="23.976023976023978" framing="16/9" id="1"><file>https://www.youtube.com/...</file></video>
  </header>
  <frames>
    <frame id="2" refVideo="1" timeId="157">
      <actor refId="0">
        <onScreenPart part="Head">
          <position x="0.48216295" y="0.28223568"/>
          <orientation azimuth="180.0" elevation="0.0"/>
          <scale relHeight="0.25837594"/>
        </onScreenPart>
        ...
      </actor>
      <Properties>
        <property name="distance" type="string" value="MS">MS</property>
        <property name="angle" type="string" value="Eye">Eye</property>
      </Properties>
    </frame>
    ...
  </frames>
  <shots>
    <shot endFrame="282" id="1" startFrame="1">
      <frame id="2"/>
      <Properties><property name="movement" type="string" value="Zoom">Zoom</property></Properties>
    </shot>
    ...
  </shots>
  <scenes>
    <Scene id="1"><shot order="0" refId="1"/><shot order="1" refId="2"/> ...</Scene>
  </scenes>
</root>
```

三层结构各管一件事：

| 层级 | 元素 | 管什么 |
| :--- | :--- | :--- |
| 元信息 | `root/version`、`root/project/video@path`、`root/header` | 数据版本、源视频链接、演员表、fps/画幅 |
| 帧层 | `frames/frame` | **关键帧**上的角色站位：谁在画内、身体哪个部位、画面坐标、朝向、占比、景别/角度 |
| 镜头层 | `shots/shot` | 镜头的时间区间 `startFrame`–`endFrame`、运镜 `movement`、引用的关键帧 |
| 场景层 | `scenes/Scene` | 用 `<shot order=".." refId=".."/>` 把镜头按顺序组织成「场」 |

## 三、字段含义与值域

### 3.1 字段表

| XML 路径 | 含义 | 取值/示例 |
| :--- | :--- | :--- |
| `header/video/@fps` | 源视频帧率（决定「帧→秒」换算） | 22 部从 23.976 到 30.0 不等，见 3.3 |
| `header/video/@framing` | 画幅 | 全部 `16/9` |
| `header/actor/@name`、`@type` | 角色/物体名与类型 | `person`（也有一批道具被登记为 actor，如 `Ring`/`Gun`/`Bible`） |
| `header/actor/part/@pt-name` | 该 actor 可被标注的身体部位/属性 | Head、LeftEye、RightEye、Gaze、LHand、RHand、LFoot、RFoot（多数 actor 8 个；道具 1 个） |
| `frames/frame/@id`、`@timeId` | 关键帧内部 id；`timeId` = **源视频帧号** | 例：`forrest.xml` 的 `timeId="157"` = 第 157 帧 |
| `frame/actor/@refId` | 该帧出现的 actor（指向 header 的 id） | `0` = Forrest |
| `frame/actor/onScreenPart/@part` | 画内可见的身体部位 | `Head`、`LeftEye`… |
| `position/@x`、`@y` | 该部位在画面内的归一化坐标（0–1） | `x="0.482" y="0.282"` |
| `orientation/@azimuth`、`@elevation` | 朝向：方位角（度）、仰角（度） | `azimuth="180.0" elevation="0.0"`（180°≈面向镜头） |
| `scale/@relHeight` | 该部位/角色在画面中的相对高度（占比） | `0.258` = 占画面高度约 26%，可反推景别 |
| `frame/Properties/property[@name]` | 帧级属性：`distance`（景别）、`angle`（角度），个别帧有 `shot-type`/`action` | `distance="MS"`、`angle="Eye"` |
| `shots/shot/@startFrame`、`@endFrame` | 镜头在源视频中的**起止帧号**（含端点） | `startFrame="1" endFrame="282"` |
| `shot/Properties/property[@name="movement"]` | 该镜头的运镜 | `Static`/`Track`/`Zoom`/`Pan`/`Tilt`/`Dolly`/`Hand`/`Pedestal` |
| `scenes/Scene/shot/@refId`、`@order` | 场景内第 order 个镜头 = 镜头 id | `<shot order="0" refId="1"/>` |

### 3.2 运镜/景别/角度值域（全库复算）

| movement 取值 | 中文 | 镜头数 | 占 1,022 镜 |
| :--- | :--- | :--- | :--- |
| Static | 固定（Static） | 608 | 59.5% |
| Track | 跟拍（Track） | 213 | 20.8% |
| Zoom | 变焦（Zoom） | 61 | 6.0% |
| Pan | 摇镜（Pan） | 46 | 4.5% |
| Tilt | 俯仰（Tilt） | 41 | 4.0% |
| Dolly | 推拉（Dolly） | 26 | 2.5% |
| <未标注> | 未标注 | 20 | 2.0% |
| Hand | 手持（Hand） | 5 | 0.5% |
| Pedestal | 升降（Pedestal） | 2 | 0.2% |

- **注意**：20 个镜头没有 `movement` 属性（XML 里缺 `Properties`），统计时要单列「未标注」，不要当作 Static。
- `movement` 只有 8 个取值（比 CineTechBench 的 15 个粗），是 2018 年研究用的简化体系：Static 占 59.5%，Track 20.8%、Zoom 6.0%。

**帧级景别 distance（1,149 个标注帧）**

| distance（景别）取值 | 关键帧数 | 占比 |
| :--- | :--- | :--- |
| MCU | 324 | 28.2% |
| CU | 239 | 20.8% |
| MS | 163 | 14.2% |
| BCU | 143 | 12.4% |
| LS | 97 | 8.4% |
| MLS | 86 | 7.5% |
| VLS | 52 | 4.5% |
| XCU | 27 | 2.3% |
| EST | 18 | 1.6% |

**帧级角度 angle（1,147 个标注帧）**

| angle（角度）取值 | 关键帧数 | 占比 |
| :--- | :--- | :--- |
| Eye | 882 | 76.9% |
| Low | 130 | 11.3% |
| High | 84 | 7.3% |
| Bird | 23 | 2.0% |
| Top | 15 | 1.3% |
| Worm | 13 | 1.1% |

### 3.3 帧率与属性规模

| 影片 | XML 文件 | fps（原始精度） | 画幅 |
| :--- | :--- | :--- | :--- |
| 美国X档案 | `americanx.xml` | 30.0 | 16/9 |
| 绝世天劫 | `armageddon.xml` | 29.97002997002997 | 16/9 |
| 本杰明·巴顿奇事 | `benjamin.xml` | 23.976023976023978 | 16/9 |
| 大鱼 | `bigfish.xml` | 23.976023976023978 | 16/9 |
| 康斯坦丁 | `constant.xml` | 29.97002997002997 | 16/9 |
| 入殓师 | `departures.xml` | 29.0 | 16/9 |
| 阿甘正传 | `forrest.xml` | 23.976023976023978 | 16/9 |
| 千钧一发（片段1） | `gattaca1.xml` | 23.976023976023978 | 16/9 |
| 千钧一发（片段2） | `gattaca2.xml` | 23.976023976023978 | 16/9 |
| 教父 | `godfather.xml` | 23.976023976023978 | 16/9 |
| 黄金三镖客 | `goodbadugly.xml` | 24.0 | 16/9 |
| 相助（片段2） | `help2.xml` | 23.976023976023978 | 16/9 |
| 饥饿游戏（片段2） | `hunger_games2.xml` | 29.97002997002997 | 16/9 |
| 饥饿游戏（片段1） | `hungergames1.xml` | 29.97002997002997 | 16/9 |
| 无间道 | `infernal.xml` | 23.976023976023978 | 16/9 |
| 成事在人 | `invictus.xml` | 23.976023976023978 | 16/9 |
| 指环王 | `lotr.xml` | 29.97002997002997 | 16/9 |
| 低俗小说 | `pulpficiton.xml` | 23.976023976023978 | 16/9 |
| 肖申克的救赎（片段1） | `shawshank_escape1.xml` | 30.0 | 16/9 |
| 肖申克的救赎（片段2） | `shawshank_escape2.xml` | 25.0 | 16/9 |
| 闪灵 | `shining.xml` | 25.0 | 16/9 |
| 相助（片段1） | `thehelp1.xml` | 29.97002997002997 | 16/9 |

### 3.4 其他属性出现规模

| 属性名（XML property name） | 值域 | 出现规模 |
| :--- | :--- | :--- |
| `movement`（shot 级） | Static/Track/Zoom/Pan/Tilt/Dolly/Hand/Pedestal + 未标注 | 1,022 个镜头中 1,002 个有值 |
| `action`（shot 级） | 自由文本 | 1 个镜头出现 |
| `distance`（frame 级） | XCU/BCU/CU/MCU/MS/MLS/LS/VLS/EST | 1,149 个关键帧出现 |
| `angle`（frame 级） | Eye/Low/High/Bird/Top/Worm | 1,147 个关键帧出现 |
| `shot-type`（frame 级） | 出现 OTS、Cowboy、2Shot、Reaction | 35 个关键帧出现 |

> 解释：`distance`/`angle` 在**帧级**（每个关键帧标一次，反映该帧的景别/角度）；`movement` 在**镜头级**（整个镜头一个运镜标签）。所以一个镜头可能引用 1–3 个关键帧，帧级标签可以不一致（例如镜头内景别有变化）。

## 四、数据性质与使用边界

1. **是片段标注，不是整片**：22 个 XML 对应 22 个片段，`startFrame` 全部从 1 开始（片段内部编号），`timeId` 是片段内的帧号；若要回原片定位，需要 YouTube 链接 + 片段起点。
2. **关键帧不是逐帧**：全库 1,232 个 `frames/frame`，其中被镜头引用的 1,187 个、带角色/属性标注的 1,185 个（有少量空帧/未引用帧，如 id=0 的占位帧）。不要把它当逐帧追踪数据。
3. **角色/物体混标**：134 个 actor 声明（107 个 8 部位人物、27 个单部位道具/物体），统计「角色数」时要注明含道具。
4. **4 个 XML 的视频链接缺失或降级**：`constant.xml`、`infernal.xml` 的 `project/video@path` 与 `header/video/file` 都是空/`missing`（无 YouTube 链接）；`departures.xml`、`shawshank_escape1.xml` 的 `path` 为 `missing`，但 `header/video/file` 里有可用 YouTube 链接（笔记里已采用后者）。
5. **片段本身也不在本地**：仓库只放标注 XML，视频要按 YouTube 链接自行获取；本库未下载视频，仅归档 XML。

## 五、怎么用它拉片 / 写提示词

- **算节奏**：`(endFrame - startFrame + 1) / fps` = 镜头秒数，逐片平均镜长见 [[07_FilmAnnotation_22部影片统计]]；同一部片的镜头密度可直接跟自己拍的素材对比。
- **看运镜习惯**：某个片段 Static/Track/Zoom 各占多少 → 该片段的「镜头运动密度」；对照 CineTechBench 的 15 类标签可以翻译成更细的提示词。
- **看角色调度**：`position`/`scale`/`orientation` 能回答「这个镜头里主角在画面什么位置、占多大、朝哪」，是构图/走位的可计算依据（`scale.relHeight` 与景别强相关）。
- **不要外推**：22 部片全部是欧美/日韩/华语名片中的**精选片段**，不是随机样本，不能当「电影平均运镜比例」用。

## 六、复算口径

- 22 个 XML 用 Python ElementTree 解析；镜头数 = `shots/shot`、场景数 = `scenes/Scene`、关键帧数 = `frames/frame`、角色数 = `header/actor`。
- 秒数换算全部用各 XML 自己的 `fps`，不统一按 24/25 帧。
- 帧级 `distance`/`angle` 只统计**出现在关键帧 `Properties` 里**的值；`movement` 按镜头计，缺属性记「未标注」。
- 逐片数字与镜头表在 [[07_FilmAnnotation_22部影片统计]]（每片一篇）。

---

> [!nav] 关联导航
> 上级：[[00_数据集总览]] ｜ 同级：[[07_FilmAnnotation_22部影片统计]] ｜ [[01_CineTechBench_七维标注体系]]
> 原始数据：`_原始数据/FilmAnnotation/ ｜ 22 个 XML 原文件`
