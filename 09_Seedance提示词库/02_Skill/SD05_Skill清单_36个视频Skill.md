---
title: SD05_Skill清单_36个视频Skill
date: 2026-12-02
category: Seedance Skill
tags:
  - Seedance
  - Skill
  - 清单
source: "https://github.com/LearnPrompt/awesome-seedance"
---

# SD05 Skill 清单（36 个视频 Skill + 创作者方法）

相关索引：[[SD00_索引_MOC]] | [[SD04_Skill_场景提示词骨架]] | [[SD02_提示词模板总表]]

> [!abstract] 这一页怎么用
> 这是仓库 data/skills.json 的结构化清单：标题 / 一句话 / 安装命令 / 稳定状态。**稳定复现** = 至少 3 条例证重跑过、八成以上达 70 分（测的是例证原提示语，不代表新内容一定稳）。

| # | Skill | 一句话 | 安装 | 状态 |
|---|---|---|---|---|
| 1 | Seedance 提示语模板库 | 本仓自带的 Skill。把这页所有分类模板和风格库装进 agent，让它在你的编辑器里直接写出结构化的 Seedance 提示语。 | `npx seedance-prompt-library install` |  |
| 2 | Seedance 视频制作工作流 | 规划参考素材与分镜，检查生成交接，再按时间点验收和修复实际成片。 | `npx skills add LearnPrompt/awesome-seedance --skill seedance-production-workflow` |  |
| 3 | 反转搞笑短片 | 所有节拍都为一个笑点服务，笑点落在看得见的东西上，荒诞设定配一本正经的镜头。 | `npx skills add LearnPrompt/awesome-seedance --skill seedance-meme-comedy` |  |
| 4 | 奇幻科幻大场面 | 巨龙、泰坦、世界观展示：每个实体单独定义，镜头按时间码切，尺度感靠低机位和参照物。 | `npx skills add LearnPrompt/awesome-seedance --skill seedance-epic-fantasy-scifi` |  |
| 5 | 早年 DV 家庭录像 | 年代感靠机器缺陷清单和一件生活小事撑起来，整条像一盘真的旧带子。 | `npx skills add LearnPrompt/awesome-seedance --skill seedance-retro-dv-home-video` |  |
| 6 | 3D 卡通角色短片 | 一个拟人小角色撑起整条片子：外形逐项写死，画风写成可测量的渲染项，时间轴一段一个动作目标。 | `npx skills add LearnPrompt/awesome-seedance --skill seedance-3d-cartoon` |  |
| 7 | 分镜网格转视频 | 分两步走：先用图像模型出一张带编号格子的单页分镜图，再把这张图当参考喂给 Seedance。顺序、构图和时长由分镜图定死，视频提示语只负责把格子连起来。 | `npx skills add LearnPrompt/awesome-seedance --skill seedance-storyboard-grid-to-video` |  |
| 8 | 电影感旅行漫游 | 一个人按场次走过一个地方，每场有自己的时间码、自己的地点和一句短台词。质感靠胶片颗粒和黄金时刻的光撑起来，手机瑕疵那套在这里用不上。 | `npx skills add LearnPrompt/awesome-seedance --skill seedance-travel-city-walk` |  |
| 9 | 宠物动物当主角 | 动物是真正的主角，镜头就交给一台手机。数量锁死成一只，动物只做动物做的事，包袱留给它一步步逼近镜头。 | `npx skills add LearnPrompt/awesome-seedance --skill seedance-pet-animal` |  |
| 10 | 汽车与载具速度片 | 机器从头到尾得是同一台机器，出力的是镜头。先把车按部件锁住，再用编号分镜表把时长排满，每一秒换一个机位。 | `npx skills add LearnPrompt/awesome-seedance --skill seedance-car-vehicle` |  |
| 11 | 时尚 lookbook 与人像写真片 | 一个人、一身造型、几个地点。一段从头写到脚的外观锁撑起整条片子，每个场景只给一个地点、一个动作、一种光。 | `npx skills add LearnPrompt/awesome-seedance --skill seedance-fashion-lookbook` |  |
| 12 | 恐怖悬疑短片 | 每一镜都带自己的时间码，身上只发生一个看得见的变化。吓人的地方在于这些变化一环扣一环：一个眼神、浮起的血管、一口咬下去、下一个人。结尾把门关上，事情不了结。 | `npx skills add LearnPrompt/awesome-seedance --skill seedance-horror-suspense` |  |
| 13 | 体育与极限运动 | 这类片子全押在动作闭环上。从助跑到落地，每个环节按顺序写出来，要哪几项物理就点名哪几项，负面清单专门用来打掉飞行、悬浮和瞬移。 | `npx skills add LearnPrompt/awesome-seedance --skill seedance-sports-extreme` |  |
| 14 | 游戏实机录屏与直播叠层 | 屏幕本身就是画面，假装是一段游戏实机、直播或桌面录屏。成立的关键是叠层钉死在固定位置，上面的数字和横幅跟着剧情一格一格变。 | `npx skills add LearnPrompt/awesome-seedance --skill seedance-game-ui-livestream` |  |
| 15 | 美食特写与吃播 ASMR | 烹饪特写、吃播和吃东西的 vlog。成立靠的是每一拍都让食物发生一个看得见的变化，再配上对应的一个声音，而且这道菜从头到尾都是同一道菜。 | `npx skills add LearnPrompt/awesome-seedance --skill seedance-food-asmr` |  |
| 16 | GoodCase 案例查询 | 让 agent 实时查整个 goodcase.ai 案例库：全部模型、完整提示语、热度、稳定分和复测基线。 | `npx skills add LearnPrompt/goodcase --skill goodcase` |  |
| 17 | POV / Vlog 临场感 | 用第一视角、手持运动和生活化细节制造可信的在场感。 | `npx skills add LearnPrompt/goodcase --skill pov-vlog-presence` |  |
| 18 | 产品广告镜头 | 从产品卖点出发，编排开场钩子、使用场景和品牌收束镜头。 | `npx skills add LearnPrompt/goodcase --skill product-ad-shot-design` |  |
| 19 | 动画风格与角色一致性 | 在多镜头动画中固定角色造型、运动语言和材质画风。 | `npx skills add LearnPrompt/goodcase --skill animation-style-consistency` |  |
| 20 | 动作连续性编排 | 把角色、运动方向、节奏和镜头衔接写成可复现的动作序列。 | `npx skills add LearnPrompt/goodcase --skill action-continuity-choreography` |  |
| 21 | 过程与变换叙事 | 把制作过程、改造和前后对比讲成一段段清楚又解压的阶段。 | `npx skills add LearnPrompt/goodcase --skill process-transformation-story` |  |
| 22 | 早年 DV 家庭录像 | 年代感靠机器缺陷清单和一件生活小事撑起来，整条像一盘真的旧带子。 | `npx skills add LearnPrompt/goodcase --skill retro-dv-home-video` |  |
| 23 | 奇幻科幻大场面 | 巨龙、泰坦、世界观展示：每个实体单独定义，镜头按时间码切，尺度感靠低机位和参照物换来。 | `npx skills add LearnPrompt/goodcase --skill epic-fantasy-scifi-spectacle` |  |
| 24 | 反转搞笑短片 | 所有节拍都为一个笑点服务，笑点落在看得见的东西上，荒诞设定配一本正经的镜头。 | `npx skills add LearnPrompt/goodcase --skill twist-comedy-skit` |  |
| 25 | 3D 卡通角色短片 | 一个拟人小角色撑起整条片子：外形逐项写死，画风写成可测量的渲染项，时间轴一段一个动作目标。 | `npx skills add LearnPrompt/goodcase --skill 3d-cartoon-character-short` |  |
| 26 | 电影感旅行漫游 | 一个人按场次走过一个地方，每场有自己的时间码、地点和一句短台词，质感靠胶片颗粒和黄金时刻的光。 | `npx skills add LearnPrompt/goodcase --skill travel-city-walk` |  |
| 27 | 宠物动物当主角 | 动物是主角，镜头交给一台手机：数量锁死成一只，动物只做动物做的事，包袱留给它逼近镜头。 | `npx skills add LearnPrompt/goodcase --skill pets-and-animals-lead` |  |
| 28 | 汽车与载具速度片 | 机器从头到尾是同一台，出力的是镜头：先按部件锁车，再用编号分镜表把时长排满，每秒换机位。 | `npx skills add LearnPrompt/goodcase --skill vehicles-at-speed` |  |
| 29 | 时尚 lookbook 与人像写真片 | 一个人、一身造型、几个地点：从头写到脚的外观锁撑起整条片子，每个场景只给一个地点、一个动作、一种光。 | `npx skills add LearnPrompt/goodcase --skill fashion-lookbook-portrait` |  |
| 30 | 恐怖悬疑短片 | 每一镜带自己的时间码，身上只发生一个看得见的变化；吓人的地方在于变化一环扣一环，结尾把门关上不了结。 | `npx skills add LearnPrompt/goodcase --skill horror-suspense-short` |  |
| 31 | 体育与极限运动 | 全押在动作闭环上：从助跑到落地按顺序写出来，要哪几项物理就点名哪几项，负面清单专门打掉飞行、悬浮和瞬移。 | `npx skills add LearnPrompt/goodcase --skill sports-extreme-stunts` |  |
| 32 | 分镜网格转视频 | 两步走：先用图像模型出一张带编号格子的分镜图，再把它当参考喂给 Seedance；顺序、构图和时长由分镜图定死。 | `npx skills add LearnPrompt/goodcase --skill storyboard-grid-to-video` |  |
| 33 | 游戏实机录屏与直播叠层 | 屏幕本身就是画面，假装是一段游戏实机、直播或桌面录屏。成立的关键是叠层钉死在固定位置，上面的数字和横幅跟着剧情一格一格变。 | `npx skills add LearnPrompt/goodcase --skill game-ui-livestream` |  |
| 34 | 美食特写与吃播 ASMR | 烹饪特写、吃播和吃东西的 vlog。成立靠的是每一拍都让食物发生一个看得见的变化，再配上对应的一个声音，而且这道菜从头到尾都是同一道菜。 | `npx skills add LearnPrompt/goodcase --skill food-asmr` |  |
| 35 | 电影感剧情短片 | 把一段剧情压进十几秒到半分钟。先说清人物关系和情绪在哪一刻转折，再逐镜写景别、表演和停顿，情绪交给光线、天气和声音去托。 | `npx skills add LearnPrompt/goodcase --skill cinematic-drama-scene` |  |
| 36 | 舞台表演与舞蹈 MV | 偶像舞台、翻跳和音乐短片。先定曲风、速度和段落，再把动作、站位和剪辑点卡在节拍上，段落之间靠灯光、服装和布景的变化来分开。 | `npx skills add LearnPrompt/goodcase --skill stage-dance-music-video` |  |

---

> [!info] 来源与许可
> - 原文：[data/skills.json](https://github.com/LearnPrompt/awesome-seedance/blob/main/data/skills.json)
> - 仓库：**[LearnPrompt/awesome-seedance](https://github.com/LearnPrompt/awesome-seedance)** ｜ 许可：MIT License ｜ 导入时间：2026-12-02
> - 内容版权归原作者所有；本库仅做本地归档与结构化索引，未改动提示词正文。
