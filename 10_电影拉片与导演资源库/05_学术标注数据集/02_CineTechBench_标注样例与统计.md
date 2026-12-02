---
title: 02_CineTechBench_标注样例与统计
date: 2026-12-02
category: 数据集
tags:
  - 数据集
  - CineTechBench
  - 标注样例
  - 标签分布
  - IMDb
source: https://arxiv.org/abs/2505.15145 ｜ HF: Xinran0906/CineTechBench ｜ 图片链接来自 IMDb mediaviewer
license: CC BY-NC-ND 4.0
---

# 🔍 CineTechBench 标注样例与统计：Type A–G 是什么、标签怎么分布

> [!abstract] 这一页是什么
> 上一页讲「标签怎么定义」，这一页讲「数据长什么样」：每个维度 9 条真实标注样例（Image_name / 标签编号 / 原始标注 / 答案 / IMDb 链接）＋ **Type A–G 字段的真实含义（从数据逐行验证，不是猜）** ＋ 标签与答案分布统计 ＋ 已知数据质量问题。用来抽查标注口径、或给自建数据集当格式参照。

## 一、先说结论：Type A–G = 维度内标签编号（不是答案字母）

**结论**：`Type` 是该条标注的标签在**本维度标签表里的序号**（A = 该维度第 1 个标签，B = 第 2 个……G = 第 7 个），**不是 QA 的正确答案字母，也不是难度等级**。论文与 `OPTIONS.py` 都没有文档化这个字段，本结论由数据逐行验证：

1. **Type 与 Annotation 严格一一对应**：6 个维度内部，每个 Type 只对应一个 Annotation，每个 Annotation 也只出现在一个 Type 上（610 行全覆盖、无例外）。
2. **同一题型的维度 Type 恰好等于答案字母**：Scale（7 选 1，选项顺序 = 标签顺序）Type=A–G 与答案 A–G 完全一致；Composition、Colors、Focal Lengths 同理。
3. **分组出题的维度会出现 Type≠Answer**：Angle 把竖向 4 标签（A–D）与水平向 3 标签（E–G）拆成两组题、Lighting 把强度（A/B）/质感（C/D）/方向（E–G）拆成三组题，选项字母在组内重新从 A 编号，因此 **610 行中有 109 行 Type≠Answer**（如 `Type=G`（Back Shot）在水平向题里正确项是 C）。
4. 官方评测脚本（`eval/image_qa_*.py`）判分用的是 `QA.Answer`，`Annotation` 只作参考标签；`Type` 未参与评测。

| 维度 | Type → Annotation 一一对应（从数据反推，610/610 行吻合） |
| :--- | :--- |
| Scale 景别 | A→A.Extreme Close-Up；B→Close-Up；C→Medium Close-Up；D→Medium Shot；E→Medium Long Shot；F→Long Shot；G→Extreme Long Shot |
| Angle 角度 | A→High Angle Shot；B→Low Angle Shot；C→Bird's Eye View；D→Worm's Eye View；E→Diagonal Angle；F→Profile Shot；G→Back Shot |
| Composition 构图 | A→Symmetrical；B→Central；C→Diagonal；D→Rule of Thirds；E→Framing；F→Curved Line；G→Horizontal |
| Lighting 光线 | A→High Key；B→Low Key；C→Hard Light；D→Soft Light；E→Back Light；F→Side Light；G→Top Light |
| Colors 色彩 | A→Red；B→Yellow；C→Blue；D→Green；E→Purple；F→Black and White |
| Focal Lengths 焦距 | A→Standard Lens；B→Medium Focal Lens；C→Telephoto Lens；D→Fisheye Lens；E→Macro Lens |

## 二、各维度标注样例（每维 9 条）

> 样例选取口径：按「标签出现次数从多到少」轮转取样，保证覆盖该维多个标签；IMDb 链接为标注 JSON 里的原始 `URL`（多为 IMDb mediaviewer 图片页，个别是人物/片单页，见第四节）。

### 2.1 Scale 景别

| # | Image_name | Type=标签编号 | Annotation（原始标注） | QA 答案 | IMDb 链接 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `001-Scale-006.jpg` | F（全景 LS） | Long Shot | F | [tt0111161](https://www.imdb.com/title/tt0111161/mediaviewer/rm219002369/?ref_=ttmi_mi_195) |
| 2 | `001-Scale-005.jpg` | G（大远景 ELS） | Extreme Long Shot | G | [tt0111161](https://www.imdb.com/title/tt0111161/mediaviewer/rm3534160896/?ref_=ttmi_mi_253) |
| 3 | `001-Scale-002.jpg` | C（近景 MCU） | Medium Close-Up | C | [tt0111161](https://www.imdb.com/title/tt0111161/mediaviewer/rm2742681089/?ref_=ttmi_mi_51) |
| 4 | `004-Scale-001.jpg` | B（特写 CU） | Close-Up | B | [tt0167260](https://www.imdb.com/title/tt0167260/mediaviewer/rm2728951808/?ref_=ttmi_mi_26) |
| 5 | `001-Scale-001.jpg` | D（中景 MS） | Medium Shot | D | [tt0111161](https://www.imdb.com/title/tt0111161/mediaviewer/rm3156049920/?ref_=ttmi_mi_5) |
| 6 | `001-Scale-004.jpg` | E（中远景 MLS） | Medium Long Shot | E | [tt0111161](https://www.imdb.com/title/tt0111161/mediaviewer/rm1796060673/?ref_=ttmi_mi_181) |
| 7 | `008-Scale-004.jpg` | A（大特写 ECU） | A.Extreme Close-Up | A | [tt1375666](https://www.imdb.com/title/tt1375666/mediaviewer/rm2205942784/?ref_=ttmi_mi_291) |
| 8 | `001-Scale-007.jpg` | F（全景 LS） | Long Shot | F | [tt0111161](https://www.imdb.com/title/tt0111161/mediaviewer/rm0266496/?ref_=ttmi_mi_277) |
| 9 | `002-Scale-002.jpg` | G（大远景 ELS） | Extreme Long Shot | G | [tt0068646](https://www.imdb.com/title/tt0068646/mediaviewer/rm2589221889/?ref_=ttmi_mi_171) |

### 2.2 Angle 角度

| # | Image_name | Type=标签编号 | Annotation（原始标注） | QA 答案 | IMDb 链接 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `005-Angle-001.jpg` | B（低角度/仰拍） | Low Angle Shot | B | [tt0108052](https://www.imdb.com/title/tt0108052/mediaviewer/rm78616577/?ref_=ttmi_mi_67) |
| 2 | `004-Angle-001.jpg` | A（高角度/俯拍） | High Angle Shot | A | [tt0167260](https://www.imdb.com/title/tt0167260/mediaviewer/rm1084784640/?ref_=ttmi_mi_7) |
| 3 | `009-Angle-001.jpg` | C（鸟瞰/正俯视） | Bird's Eye View | C | [tt0133093](https://www.imdb.com/title/tt0133093/mediaviewer/rm3229908993/?ref_=ttmi_mi_117) |
| 4 | `001-Angle-001.jpg` | G（背面/背身） | Back Shot | C | [tt0111161](https://www.imdb.com/title/tt0111161/mediaviewer/rm3339564545/?ref_=ttmi_mi_111) |
| 5 | `004-Angle-002.jpg` | F（侧面/正侧） | Profile Shot | B | [tt0167260](https://www.imdb.com/title/tt0167260/mediaviewer/rm3591085313/?ref_=ttmi_mi_425) |
| 6 | `003-Angle-001.jpg` | E（斜侧角） | Diagonal Angle | A | [tt0468569](https://www.imdb.com/title/tt0468569/mediaviewer/rm1652169985/?ref_=ttmi_mi_217) |
| 7 | `009-Angle-003.jpg` | D（虫视/极仰） | Worm's Eye View | D | [tt0133093](https://www.imdb.com/title/tt0133093/mediaviewer/rm3867443201/?ref_=ttmi_mi_135) |
| 8 | `006-Angle-002.jpg` | B（低角度/仰拍） | Low Angle Shot | B | [tt0110912](https://www.imdb.com/title/tt0110912/mediaviewer/rm2035222785/?ref_=ttmi_mi_166) |
| 9 | `006-Angle-003.jpg` | A（高角度/俯拍） | High Angle Shot | A | [tt0110912](https://www.imdb.com/title/tt0110912/mediaviewer/rm3225488129/?ref_=ttmi_mi_187) |

### 2.3 Composition 构图（原字段拼写 `Compostion`）

| # | Image_name | Type=标签编号 | Annotation（原始标注） | QA 答案 | IMDb 链接 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `002-Compostion-002.jpg` | D（三分法） | Rule of Thirds | D | [tt0068646](https://www.imdb.com/title/tt0068646/mediaviewer/rm3119940609/?ref_=ttmi_mi_287) |
| 2 | `009-Compostion-001.jpg` | A（对称构图） | Symmetrical | A | [tt0133093](https://www.imdb.com/title/tt0133093/mediaviewer/rm2395805441/?ref_=ttmi_mi_47) |
| 3 | `001-Compostion-001.jpg` | E（框景/框架构图） | Framing | E | [tt0111161](https://www.imdb.com/title/tt0111161/mediaviewer/rm968360960/?ref_=ttmi_mi_229) |
| 4 | `002-Compostion-001.jpg` | B（中心构图） | Central | B | [tt0068646](https://www.imdb.com/title/tt0068646/mediaviewer/rm645044224/?ref_=ttmi_mi_40) |
| 5 | `003-Compostion-001.jpg` | C（对角线构图） | Diagonal | C | [tt0468569](https://www.imdb.com/title/tt0468569/mediaviewer/rm3268902912/?ref_=ttmi_mi_2) |
| 6 | `029-Compostion-001.jpg` | F（曲线构图） | Curved Line | F | [tt0095765](https://www.imdb.com/title/tt0095765/mediaviewer/rm3912803841/?ref_=ttmi_mi_39) |
| 7 | `023-Compostion-001.jpg` | G（水平线构图） | Horizontal | G | [tt0120586](https://www.imdb.com/title/tt0120586/mediaviewer/rm320983809/?ref_=ttmi_mi_23) |
| 8 | `003-Compostion-004.jpg` | D（三分法） | Rule of Thirds | D | [tt0468569](https://www.imdb.com/title/tt0468569/mediaviewer/rm1124047617/?ref_=ttmi_mi_428) |
| 9 | `011-Compostion-002.jpg` | A（对称构图） | Symmetrical | A | [tt0080684](https://m.imdb.com/title/tt0080684/mediaviewer/rm1015699968/) |

### 2.4 Lighting 光线

| # | Image_name | Type=标签编号 | Annotation（原始标注） | QA 答案 | IMDb 链接 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `006-Lighting-002.jpg` | C（硬光） | Hard Light | A | [tt0110912](https://www.imdb.com/title/tt0110912/mediaviewer/rm2132719617/?ref_=ttmi_mi_341) |
| 2 | `001-Lighting-002.jpg` | D（柔光） | Soft Light | B | [tt0111161](https://www.imdb.com/title/tt0111161/mediaviewer/rm1232731649/?ref_=ttmi_mi_58) |
| 3 | `001-Lighting-001.jpg` | F（侧光） | Side Light | B | [tt0111161](https://www.imdb.com/title/tt0111161/mediaviewer/rm1460516353/?ref_=ttmi_mi_158) |
| 4 | `003-Lighting-001.jpg` | B（低调光） | Low Key | B | [tt0468569](https://www.imdb.com/title/tt0468569/mediaviewer/rm2057053185/?ref_=ttmi_mi_179) |
| 5 | `006-Lighting-001.jpg` | A（高调光） | High Key | A | [tt0110912](https://www.imdb.com/title/tt0110912/mediaviewer/rm3780561920/?ref_=ttmi_mi_3) |
| 6 | `001-Lighting-003.jpg` | G（顶光） | Top Light | C | [tt0111161](https://www.imdb.com/title/tt0111161/mediaviewer/rm750257152/?ref_=ttmi_mi_241) |
| 7 | `014-Lighting-021.jpg` | E（逆光） | Back Light | A | [tt0317248](https://www.imdb.com/title/tt0317248/mediaviewer/rm3997041664/?ref_=ttmi_mi_95) |
| 8 | `018-Lighting-001.jpg` | C（硬光） | Hard Light | A | [tt0172495](https://www.imdb.com/title/tt0172495/mediaviewer/rm2357551105/?ref_=ttmi_mi_1) |
| 9 | `004-Lighting-001.jpg` | D（柔光） | Soft Light | B | [tt0167260](https://www.imdb.com/title/tt0167260/mediaviewer/rm1498475521/?ref_=ttmi_mi_239) |

### 2.5 Colors 色彩

| # | Image_name | Type=标签编号 | Annotation（原始标注） | QA 答案 | IMDb 链接 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `001-Colors-003.jpg` | B（黄色） | Yellow | B | [tt0068646](https://www.imdb.com/title/tt0068646/mediaviewer/rm2505335809/?ref_=ttch_ph_1_1) |
| 2 | `001-Colors-005.jpg` | C（蓝色） | Blue | C | [tt0068646](https://www.imdb.com/title/tt0068646/mediaviewer/rm1513239296/) |
| 3 | `006-Colors-002.jpg` | A（红色） | Red | A | [tt0110912](https://www.imdb.com/title/tt0110912/mediaviewer/rm2703548673/?ref_=ttmi_mi_250) |
| 4 | `001-Colors-004.jpg` | D（绿色） | Green | D | [链接](https://www.imdb.com/pt/list/ls063901494/mediaviewer/rm485821952/) |
| 5 | `001-Colors-001.jpg` | F（黑白） | Black and White | F | [tt0068646](https://www.imdb.com/title/tt0068646/mediaviewer/rm2047693568/?ref_=ttmi_mi_3) |
| 6 | `059-Colors-001.jpg` | E（紫色） | Purple | E | [tt0180093](https://www.imdb.com/title/tt0180093/mediaviewer/rm2583975169/?ref_=ttmi_mi_109) |
| 7 | `006-Colors-001.jpg` | B（黄色） | Yellow | B | [tt0110912](https://www.imdb.com/title/tt0110912/mediaviewer/rm4119071489/?ref_=ttmi_mi_192) |
| 8 | `003-Colors-001.jpg` | C（蓝色） | Blue | C | [tt0468569](https://www.imdb.com/title/tt0468569/mediaviewer/rm3604447232/?ref_=ttmi_mi_14) |
| 9 | `018-Colors-001.jpg` | A（红色） | Red | A | [tt0088763](https://www.imdb.com/title/tt0088763/mediaviewer/rm154052096/?ref_=ttch_ph_2) |

### 2.6 Focal Lengths 焦距

| # | Image_name | Type=标签编号 | Annotation（原始标注） | QA 答案 | IMDb 链接 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `007-Focal Lengths-001.jpg` | A（标准镜头） | Standard Lens | A | [tt0109830](https://www.imdb.com/title/tt0109830/mediaviewer/rm60389888/?ref_=ttmi_mi_135) |
| 2 | `002-Focal Lengths-002.jpg` | B（中焦镜头） | Medium Focal Lens | B | [tt0068646](https://www.imdb.com/title/tt0068646/mediaviewer/rm1801411585/?ref_=ttmi_mi_212) |
| 3 | `020-Focal Lengths-001.jpg` | E（微距镜头） | Macro Lens | E | [tt0407887](https://www.imdb.com/title/tt0407887/mediaviewer/rm2499815681/?ref_=ttmi_mi_102) |
| 4 | `002-Focal Lengths-001.jpg` | C（长焦镜头） | Telephoto Lens | C | [tt0068646](https://www.imdb.com/title/tt0068646/mediaviewer/rm1180001281/?ref_=ttmi_mi_144) |
| 5 | `015-Focal Lengths-002.jpg` | D（鱼眼镜头） | Fisheye Lens | D | [tt0120689](https://www.imdb.com/title/tt0120689/mediaviewer/rm1764794113/?ref_=ttmi_mi_162) |
| 6 | `011-Focal Lengths-002.jpg` | A（标准镜头） | Standard Lens | A | [tt0816692](https://www.imdb.com/title/tt0816692/mediaviewer/rm268958464/?ref_=ttmi_mi_11) |
| 7 | `003-Focal Lengths-001.jpg` | B（中焦镜头） | Medium Focal Lens | B | [tt0468569](https://www.imdb.com/title/tt0468569/mediaviewer/rm1143248896/?ref_=ttmi_mi_49) |
| 8 | `020-Focal Lengths-002.jpg` | E（微距镜头） | Macro Lens | E | [tt0407887](https://www.imdb.com/title/tt0407887/mediaviewer/rm1646668033/?ref_=ttmi_mi_126) |
| 9 | `069-Focal Lengths-001.jpg` | C（长焦镜头） | Telephoto Lens | C | [tt15398776](https://www.imdb.com/title/tt15398776/mediaviewer/rm312826369/?ref_=ttmi_mi_14) |

## 三、分布统计

### 3.1 答案字母分布（检验「选项是否均衡」）

| 维度 | 题数 | 答案字母分布（含每字母占比） |
| :--- | :--- | :--- |
| Scale | 140 | A 4（2.9%） / B 22（15.7%） / C 24（17.1%） / D 12（8.6%） / E 6（4.3%） / F 43（30.7%） / G 29（20.7%） |
| Angle | 120 | A 38（31.7%） / B 46（38.3%） / C 34（28.3%） / D 2（1.7%） |
| Composition | 120 | A 18（15.0%） / B 14（11.7%） / C 9（7.5%） / D 57（47.5%） / E 17（14.2%） / F 4（3.3%） / G 1（0.8%） |
| Lighting | 110 | A 48（43.6%） / B 54（49.1%） / C 8（7.3%） |
| Colors | 60 | A 11（18.3%） / B 23（38.3%） / C 12（20.0%） / D 7（11.7%） / E 2（3.3%） / F 5（8.3%） |
| Focal Lengths | 60 | A 21（35.0%） / B 13（21.7%） / C 8（13.3%） / D 8（13.3%） / E 10（16.7%） |

### 3.2 标签分布（每维按计数降序）

| 维度 | 标注条数 | 各标签计数（占该维比例） |
| :--- | :--- | :--- |
| Scale | 140 | Long Shot:43（30.7%） ｜ Extreme Long Shot:29（20.7%） ｜ Medium Close-Up:24（17.1%） ｜ Close-Up:22（15.7%） ｜ Medium Shot:12（8.6%） ｜ Medium Long Shot:6（4.3%） ｜ A.Extreme Close-Up:4（2.9%） |
| Angle | 120 | Low Angle Shot:35（29.2%） ｜ High Angle Shot:29（24.2%） ｜ Bird's Eye View:23（19.2%） ｜ Back Shot:11（9.2%） ｜ Profile Shot:11（9.2%） ｜ Diagonal Angle:9（7.5%） ｜ Worm's Eye View:2（1.7%） |
| Composition | 120 | Rule of Thirds:57（47.5%） ｜ Symmetrical:18（15.0%） ｜ Framing:17（14.2%） ｜ Central:14（11.7%） ｜ Diagonal:9（7.5%） ｜ Curved Line:4（3.3%） ｜ Horizontal:1（0.8%） |
| Lighting | 110 | Hard Light:26（23.6%） ｜ Soft Light:20（18.2%） ｜ Side Light:18（16.4%） ｜ Low Key:16（14.5%） ｜ High Key:16（14.5%） ｜ Top Light:8（7.3%） ｜ Back Light:6（5.5%） |
| Colors | 60 | Yellow:23（38.3%） ｜ Blue:12（20.0%） ｜ Red:11（18.3%） ｜ Green:7（11.7%） ｜ Black and White:5（8.3%） ｜ Purple:2（3.3%） |
| Focal Lengths | 60 | Standard Lens:21（35.0%） ｜ Medium Focal Lens:13（21.7%） ｜ Macro Lens:10（16.7%） ｜ Telephoto Lens:8（13.3%） ｜ Fisheye Lens:8（13.3%） |

> 观察：分布**并不均衡**——例如 Composition 的 Rule of Thirds 占 47.5%（57/120）、Scale 的 Long Shot 占 30.7%（43/140）、Colors 的 Yellow 占 38.3%（23/60），而 Angle 的 Worm's Eye View 只有 2 条。用它做评测时，**多数类基线**会显著高于 1/选项数，读模型分数时要扣掉这个偏置；ShotBench 则是四选一且答案较均衡（见 [[04_ShotBench_八维题库]]）。

## 四、已知数据质量问题（引用数字时要小心）

| 问题 | 具体表现 | 影响 / 本库处理 |
| :--- | :--- | :--- |
| Category 拼写错误 | `Compostion`（少 i）在 JSON 原字段中固定出现；`Colors`/`Focal Lengths` 正常 | 本库笔记正文写 Composition，统计按原字段匹配（120 条） |
| Annotation 带选项前缀 | 4 条 Scale 标注写成 `A.Extreme Close-Up`（Image_name: 008-Scale-004 / 015-Scale-004 / 031-Scale-004 / 034-Scale-001） | 统计时与 `Extreme Close-Up` 分开计；语义仍是 ECU |
| 标签名与论文/代码不一致 | 标注用 `Medium Focal Lens` / `Macro Lens`；论文 Table 7 与 `OPTIONS.py` 写 `Medium Focal Length` / `Macro Lens`，代码里还拼成 `Macro Lengs` | 以标注 JSON 为准，跨文档引用时注明 |
| IMDb 链接不是影片页 | 2 条是 IMDb 人物页/片单页：`001-Colors-002.jpg`（nm0553887）与 `001-Colors-004.jpg`（ls063901494） | 无法从该链接反查影片；不影响标注本身 |
| Image_name 前缀 ≠ 影片编号 | 610 行中 17 行的文件名前缀（如 `001-`）与 URL 指向的影片不一致（前缀更像批次号） | **不要用文件名前缀推断影片**；本库影片统计按 URL 内 IMDb id 对齐 |
| Type 字段无文档 | 见第一节；论文/README 未解释 | 用「Type→Annotation 一一对应」表反推，610/610 吻合 |

## 五、复算口径

- 样例中的 `Type`、`Annotation`、`QA.Answer`、`URL` 均**逐字取自 JSON**，未做改写；中文译名取自本库 [[01_CineTechBench_七维标注体系]]。
- 「Type≠Answer 109 行」= 610 行减去 Type 与 Answer 相同者；按维度：Angle 与 Lighting 贡献全部差异（Scale/Composition/Colors/Focal 为 0）。
- 占比基数：单维占比分母为该维总条数；整体分母 610。
- 标签计数按 `Annotation` 原始字符串精确匹配（所以 `A.Extreme Close-Up` 在 Scale 表中单列）。

---

> [!nav] 关联导航
> 上级：[[00_数据集总览]] ｜ 同级：[[01_CineTechBench_七维标注体系]] ｜ [[03_CineTechBench_视频运镜标注]]
> 原始数据：`_原始数据/CineTechBench/annotations/image_annotation.json`
