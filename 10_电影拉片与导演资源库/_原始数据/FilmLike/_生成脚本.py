#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
FilmLike 笔记生成脚本（可复现）
================================

数据源：https://github.com/Galloway0303/filmlike
  commit d7b9fdf78d3120e8426f038f9792d60a71aaef15（2026-08-01）
抓取归档：2026-12-02

本脚本只读取本目录下的 `data/*.json` 与 `media/` 静帧，复算全部数字，
生成以下笔记（写入同一 staging 库的 09_电影拉片与导演资源库/ 下）：

  02_FilmLike镜头感词典/
      00_FilmLike镜头感词典总览.md
      01_远·世界.md … 16_中景·说话.md
  03_FilmLike拉片时间线/
      00_FilmLike拉片目录总览.md
      《片名》_FilmLike拉片.md（28 篇，黑镜用《黑镜》S01E01_…）
  01_拉片方法/
      02_FilmLike_镜头感与拉片时间线使用说明.md
  以及本目录的 `_数据说明.md`（归档清单与口径）

用法：
    python3 _生成脚本.py            # 生成/覆盖上述笔记
    python3 _生成脚本.py --check    # 只校验数据与图片，不写文件

设计原则：
  1. 所有计数/时长/密度都从 JSON 现算，不手写数字；
  2. 抽样口径写死在模板里：lapi-catalog 每场只有 12 个采样镜，不是完整镜头表；
  3. 场末夹取镜（每场最后一镜的 tEnd 被数据对齐到场景末尾，125/125）单独标记，
     节奏统计给出「口径 A 全部采样镜」与「口径 B 剔除场末镜」两套数字；
  4. 图片一律用相对路径 markdown 链接，从笔记目录指回 _原始数据/FilmLike/media。
"""

from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
from pathlib import Path

# ---------------------------------------------------------------- 常量

DATE = "2026-12-02"
SOURCE = "https://github.com/Galloway0303/filmlike"
SITE = "https://galloway0303.github.io/filmlike/"
COMMIT = "d7b9fdf78d3120e8426f038f9792d60a71aaef15"
LICENSE_LINE = "MIT（代码）；影片静帧版权归原片方，仅个人学习"

HERE = Path(__file__).resolve().parent                 # _原始数据/FilmLike
LIB = HERE.parents[1]                                  # 09_电影拉片与导演资源库
DATA_DIR = HERE / "data"
MEDIA_DIR = HERE / "media"
DICT_DIR = LIB / "02_FilmLike镜头感词典"
TL_DIR = LIB / "03_FilmLike拉片时间线"
METHOD_DIR = LIB / "01_拉片方法"

# 从 02_/03_/01_ 三个笔记目录看归档图片，层级相同：../_原始数据/FilmLike/media/...
IMG_REL = "../_原始数据/FilmLike"

TAG_BASE = ["拉片", "FilmLike"]


# ---------------------------------------------------------------- 小工具

def load_json(name: str):
    path = DATA_DIR / name
    with path.open(encoding="utf-8") as fh:
        return json.load(fh)


def fmt_hms(sec: float) -> str:
    """秒 → h:mm:ss / m:ss（取整）。"""
    s = int(round(sec))
    h, r = divmod(s, 3600)
    m, ss = divmod(r, 60)
    return f"{h}:{m:02d}:{ss:02d}" if h else f"{m}:{ss:02d}"


def fmt_s(sec: float) -> str:
    return f"{sec:.1f}s"


def clean_cell(text: str) -> str:
    """表格单元格安全：竖线、换行转义。"""
    if text is None:
        return "—"
    text = str(text).replace("|", "\\|").replace("\n", " ")
    return text.strip() or "—"


def clean_why(text: str) -> str:
    """去掉 picks 里人工核验的附加说明，保留“为什么算这一类”。"""
    for tail in ("识图核对后归入本镜头感集合。",):
        text = text.replace(tail, "")
    return text.strip()


def img_link(src: str) -> str:
    """JSON 里的 /media/... → 相对 markdown 图片链接。

    从 02_/03_/01_ 笔记看归档：../_原始数据/FilmLike/media/...
    """
    assert src.startswith("/media/"), src
    return f"![](<{IMG_REL}{src}>)"


def frontmatter(title: str, tags, extra=()) -> str:
    lines = ["---", f"title: {title}", f"date: {DATE}", "category: 拉片资源", "tags:"]
    lines += [f"  - {t}" for t in tags]
    lines += [f"source: {SOURCE}", f"license: {LICENSE_LINE}"]
    for key, value in extra:
        lines.append(f"{key}: {value}")
    lines.append("---")
    return "\n".join(lines)


def abstract(text: str) -> str:
    return "> [!abstract] 一句话说明\n> " + text


def warning_callout(lines) -> str:
    return "> [!warning] 数据口径（先读）\n" + "\n".join("> - " + ln for ln in lines)


def nav(lines) -> str:
    return "---\n\n> [!nav] 关联导航\n" + "\n".join("> " + ln for ln in lines)


def write_md(path: Path, blocks) -> None:
    text = "\n\n".join(b.rstrip("\n") for b in blocks) + "\n"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print(f"  ✓ {path.relative_to(LIB)}")


def stats_of(durations) -> dict:
    d = list(durations)
    if not d:
        return {"n": 0, "mean": 0.0, "median": 0.0, "min": 0.0, "max": 0.0,
                "dist": [0, 0, 0, 0]}
    return {
        "n": len(d),
        "mean": statistics.mean(d),
        "median": statistics.median(d),
        "min": min(d),
        "max": max(d),
        "dist": [
            sum(1 for x in d if x < 2),
            sum(1 for x in d if 2 <= x < 5),
            sum(1 for x in d if 5 <= x < 10),
            sum(1 for x in d if x >= 10),
        ],
    }


# ---------------------------------------------------------------- 数据载入与校验

def load_all():
    collections = load_json("shot-collections.json")
    picks = load_json("collection-picks.json")
    catalog = load_json("lapi-catalog.json")
    sequences = load_json("cut-sequences.json")

    assert collections["version"] == 2, "shot-collections 版本变了，需复核"
    assert len(collections["collections"]) == 16, "预期 16 类镜头感"
    assert len(picks["picks"]) == 201, "预期 201 条 picks"
    assert len(catalog["films"]) == 28, "预期 28 部片/剧"
    assert len(sequences["sequences"]) == 125, "预期 125 条场次序列"

    # 场/镜数校验
    n_scenes = sum(len(f["scenes"]) for f in catalog["films"])
    n_shots = sum(len(s["shots"]) for f in catalog["films"] for s in f["scenes"])
    assert n_scenes == 125 and n_shots == 1500, (n_scenes, n_shots)
    for f in catalog["films"]:
        assert f["shotTotal"] == sum(len(s["shots"]) for s in f["scenes"]), f["id"]
        assert f["sceneTotal"] == len(f["scenes"]), f["id"]
        for s in f["scenes"]:
            assert len(s["shots"]) == 12, (f["id"], s["index"])

    # 引用图片集合（picks / catalog / sequences）
    refs = set()
    for p in picks["picks"]:
        refs.add(p["src"])
    for f in catalog["films"]:
        for s in f["scenes"]:
            for sh in s["shots"]:
                refs.add(sh["src"])
    for q in sequences["sequences"]:
        for b in q["beats"]:
            if b.get("src"):
                refs.add(b["src"])

    # cut-sequences 与 lapi-catalog 一一对应校验
    seq_ids = {q["id"] for q in sequences["sequences"]}
    cat_ids = {f"{f['id']}__sc-{s['index']:02d}"
               for f in catalog["films"] for s in f["scenes"]}
    assert seq_ids == cat_ids, "cut-sequences 与 lapi-catalog 场次 id 不一致"
    cmap = {f"{f['id']}__sc-{s['index']:02d}": s
            for f in catalog["films"] for s in f["scenes"]}
    for q in sequences["sequences"]:
        beats = [b["src"] for b in q["beats"] if b.get("kind") == "shot"]
        shots = [sh["src"] for sh in cmap[q["id"]]["shots"]]
        assert beats == shots, q["id"]
        assert q["stats"]["shotCount"] == len(beats), q["id"]

    # 图片文件存在性
    missing = []
    for src in sorted(refs):
        rel = src[len("/media/"):]
        if not (MEDIA_DIR / rel).is_file():
            missing.append(src)
    if missing:
        raise SystemExit(f"缺失 {len(missing)} 张引用图片，例：{missing[:3]}")

    return collections, picks, catalog, sequences, refs


# ---------------------------------------------------------------- 编辑补充内容（人写，非数据）

CARD_IDS = ["far-world", "face-close", "power-up", "power-down", "tilt-unease",
            "over-shoulder", "pair-frame", "back-figure", "object-detail",
            "screen-gaze", "crowd-mass", "silhouette", "frame-box", "empty-air",
            "body-stance", "talk-mid"]

# 每类挑 3–6 条代表 picks（人工从 201 条里挑，覆盖不同作品）
CARD_PICK_IDS = {
    "far-world": ["far-01", "far-02", "far-03", "far-05", "far-08"],
    "face-close": ["face-01", "face-03", "face-04", "face-05", "face-16"],
    "power-up": ["up-01", "up-03", "up-04", "up-07", "up-08"],
    "power-down": ["down-01", "down-03", "down-05", "down-06"],
    "tilt-unease": ["tilt-01", "tilt-02", "tilt-03", "tilt-04"],
    "over-shoulder": ["ots-01", "ots-02", "ots-03", "ots-04", "ots-08"],
    "pair-frame": ["pair-01", "pair-02", "pair-04", "pair-05", "pair-06"],
    "back-figure": ["back-01", "back-02", "back-03", "back-05", "back-06"],
    "object-detail": ["obj-01", "obj-03", "obj-07", "obj-08", "obj-11"],
    "screen-gaze": ["scr-01", "scr-02", "scr-03", "scr-05", "scr-12"],
    "crowd-mass": ["crowd-01", "crowd-02", "crowd-04", "crowd-06", "crowd-08"],
    "silhouette": ["sil-01", "sil-02", "sil-03", "sil-04"],
    "frame-box": ["box-01", "box-03", "box-07"],
    "empty-air": ["empty-01", "empty-02", "empty-04", "empty-06", "empty-07"],
    "body-stance": ["body-01", "body-02", "body-05", "body-08", "body-12"],
    "talk-mid": ["talk-01", "talk-02", "talk-03", "talk-05", "talk-08"],
}

# 每类的编辑补充：训练目标、三秒判断、易混淆分界、反例、练习
EDITORIAL = {
    "far-world": {
        "training": "练「先读环境、再读人」的构图直觉：什么时候该把人让给世界。",
        "check": "先找到人，再遮住人——遮住后画面仍然成立、甚至更完整，就是远·世界。",
        "confused": [
            ("留白·空", "两者都靠“大”成立，但留白的主角是**空本身**（情绪、构图），远·世界的主角是**环境里的尺度**（人必须小成比例尺）。人小但四周空得没信息，更像留白。"),
            ("俯·压人", "高空俯瞰常常两读：重心落在**世界的地形/建筑**时按远·世界读；机位高度在强调“人被动、像棋子”时按俯·压人读。数据里就有同一帧被两个集合收录。"),
            ("群·势", "人群变成环境纹理、人成了点阵，偏远·世界；能数清人、密度本身是戏，偏群·势。"),
        ],
        "anti": [
            "人在画幅里够大（占高度 1/3 以上），只是背景有山有海 → 不是。",
            "纯空镜/风光照，没有人的比例尺 → 不是。",
            "特写人物、背景用大屏放城市画面 → 假远景。",
        ],
        "practice": [
            "同一部电影里截同一角色 3 张镜头，标出角色高度占画幅的百分比，比哪张进入“远·世界”。",
            "在路口、海边、天台各拍 5 张，要求人只占画面 1/20 以下，回看是否“先看见世界”。",
            "把候选帧缩到手机缩略图大小：人点消失、环境仍成立 → 典型远·世界。",
        ],
    },
    "face-close": {
        "training": "练用脸承担信息：什么时候必须给到五官，而不是靠台词和环境。",
        "check": "把画面缩到缩略图大小，第一眼仍然是那张脸 → 成立。",
        "confused": [
            ("中景·说话", "分界线在胸线：能看到肩、手、桌面 → 中景；只剩脸和五官 → 贴脸。"),
            ("过肩", "过肩必须有“对面的第二个人”；贴脸可以是单人，画面信息主体是这张脸。"),
            ("剪影·轮廓", "同一帧既贴脸又逆光剪影时，问“先认形状还是先认五官”：先认形状归剪影。"),
        ],
        "anti": [
            "半身照但脸偏小、环境占一半 → 不是。",
            "屏幕/海报上的大脸（脸是屏幕内容）→ 先归屏·凝视。",
        ],
        "practice": [
            "选 5 张候选静帧，用手遮住背景 3/4，只看脸，仍成立才是贴脸。",
            "用 85mm 以上拍近距离人脸，体会“情绪无处可逃”来自距离+焦距的压迫。",
            "按情绪强度给 10 张贴脸排序（平静→崩溃），回看机位与光位。",
        ],
    },
    "power-up": {
        "training": "练机位高低带来的权力感：一眼看出“谁在上”。",
        "check": "看画面下缘：地面少、天花板/天空多，主体头顶压向画框上沿。",
        "confused": [
            ("俯·压人", "互为镜像：下缘地面少、上缘天空多 → 仰；反过来是俯。"),
            ("全身·站位", "低机位全身常常两读：看意图是“仰视带来的权力/神性”，还是“读身体语言”。"),
            ("远·世界", "广角低机位大场景会同时成立；看主体是否被推高成纪念碑。"),
        ],
        "anti": [
            "人物抬头看天/看高楼，但机位是平视 → 是动作不是仰拍。",
            "整幅画面倾斜（荷兰角）但没有仰角 → 归歪·失控。",
        ],
        "practice": [
            "同一被摄者：蹲下、站立、举高相机各拍一张，比较脸与背景的关系。",
            "找 3 张仰拍，遮住天空/天花板，看权力感是否消失（仰拍的权力来自背景的“上”）。",
            "在片里找“反派登场”的仰拍，记录它出现的叙事位置（首现/决战）。",
        ],
    },
    "power-down": {
        "training": "练俯角如何让角色变被动，以及顶视的几何压人。",
        "check": "看画面下缘：地面/桌面面积明显大于人，人物头顶朝向镜头。",
        "confused": [
            ("远·世界", "俯角很大时人也会变小；看“压人”的意图——地面/头顶信息在挤压人物、姿态被压低。"),
            ("物·细节", "俯视桌面/手部特写更接近物；俯·压人要求画面主体仍然是人。"),
            ("群·势", "俯拍人群常两读；看密度是否成为戏。"),
        ],
        "anti": [
            "平视拍摄跪着/弯腰的人（人物姿态低，不是机位高）→ 不是。",
            "航拍纯风景、画面里没有人 → 不是。",
        ],
        "practice": [
            "爬楼梯/上二楼俯拍同一场景，比较“人变小”带来的被动感。",
            "顶视拍桌面物件，再顶视拍人，对比“俯视＝信息/审判”的两种用法。",
            "找 3 个俯拍镜头，标出画面里的“地面线条”如何切割人体。",
        ],
    },
    "tilt-unease": {
        "training": "练“画面水平线即心理线”，把失衡读成情绪。",
        "check": "用画框当水平仪：画框与墙、柱、门框等真实垂直线是否一起歪。",
        "confused": [
            ("广角透视变形", "广角会让边缘垂直线倾斜，但画框本身仍水平；歪·失控要求整幅画框与重力线一起歪。"),
            ("被摄物体本身倾斜", "看参照物：斜放的画、斜塔是内容倾斜；墙面/地平线一起歪才是镜头歪。"),
        ],
        "anti": [
            "手机没端平的废片、旋转运镜的中间帧 → 不作为静帧类型。",
            "主体斜靠、画面水平 → 不是。",
        ],
        "practice": [
            "故意倾斜 3°/10°/30° 拍同一场景，记录“像失误”与“像表达”的阈值。",
            "找 3 个 Dutch angle，判断倾斜方向（左倾/右倾）与人物处境的关系。",
            "在倾斜画面里先找一条真实垂直线，训练“先看画框再看内容”。",
        ],
    },
    "over-shoulder": {
        "training": "练对话场景的在场感：前景肩背如何把观众按进对话。",
        "check": "必须同时看见“前景的肩/后脑”和“对面的脸”，缺一个就只是前景遮挡。",
        "confused": [
            ("双人同框", "过肩一前一后有主次；双人同框两人都是主语、权重接近。"),
            ("背影", "前景背影但对面没人、也没有对话关系 → 背影；有对面人物与视线交锋 → 过肩。"),
            ("中景·说话", "过肩可以是中景景别，但类型锚点是“前景肩背+对面脸”的构图关系。"),
        ],
        "anti": [
            "前景只是一团虚化路人，不对应任何对话 → 前景遮挡，不是过肩。",
            "双人并排访谈（两人都清晰、无前后景）→ 双人同框。",
        ],
        "practice": [
            "拍双人对话正反打各一组过肩，体会“谁的后脑在前景＝观众的立场”。",
            "对比同一对话的过肩与双人同框，写一句情绪差异。",
            "在某一场戏里数过肩次数，看对话戏的镜头语法。",
        ],
    },
    "pair-frame": {
        "training": "练关系构图：两个人同框时，谁大谁小、谁亮谁暗、谁先被看见。",
        "check": "挡住其中一人，画面是否失去意义——失去才是双人同框。",
        "confused": [
            ("过肩", "看权重：一人虚化在前景是过肩；两人都清晰、都参与叙事是双人同框。"),
            ("群·势", "3 人以上、人群是主语 → 群；2 人是关系主语 → 双人。"),
            ("框中框", "两人被门/窗框住时两读；先判断“关系”是否为画面核心。"),
        ],
        "anti": [
            "背景人群里恰好两个人（不是构图主语）→ 不是。",
            "两人一前一后、后者完全虚化成色块 → 更像过肩/主次镜头。",
        ],
        "practice": [
            "找 5 张双人同框，判断权力关系（谁高/谁大/谁在光里/谁先被看见）。",
            "用 35mm、50mm 各拍一组双人对话，练“两人都可读”的构图。",
            "同一场景对比单人镜头与双人镜头的信息差。",
        ],
    },
    "back-figure": {
        "training": "练用背影做留白式表演，让观众替角色去看。",
        "check": "找正脸：看不到眼鼻的正面信息，只给后脑/后背。",
        "confused": [
            ("剪影·轮廓", "背影逆光成剪影时，轮廓是主要信息 → 剪影；“背对”本身是叙事 → 背影。"),
            ("过肩", "背影+对面有人＝过肩；只有背影＝背影。"),
            ("远·世界", "远景背影常两读；看“孤独/告别”是否由背影承担。"),
        ],
        "anti": [
            "侧后方 45°、大半张脸可见 → 不是。",
            "只有后脑勺在画角、画面主体是别人 → 不是。",
        ],
        "practice": [
            "收集 10 个背影静帧，按情绪分类：告别/注视/疏离/追随。",
            "拍同一人的正面/侧面/背面三张，分别写清叙事功能。",
            "看背影镜头里“视线方向”留了什么信息给观众。",
        ],
    },
    "object-detail": {
        "training": "练把戏交给物件的插入镜：信息、悬念或节奏挂在一个局部上。",
        "check": "物件或局部是否承担了信息/动作/悬念，而不是纯装饰。",
        "confused": [
            ("屏·凝视", "屏幕也是物件，但屏幕有可读 UI/图像、且屏幕平面本身是构图 → 屏·凝视。"),
            ("框中框", "物件形成内框套住人 → 框中框；物件自己是信息主体 → 物·细节。"),
            ("留白·空", "物件在大量空白里，若空白承担情绪 → 两读；以物件信息为主 → 物·细节。"),
        ],
        "anti": [
            "全景中道具只是背景家具 → 不是。",
            "人物拿着物件、但画面主体是人 → 不是（除非物件是叙事焦点）。",
        ],
        "practice": [
            "每部片找 3 个“叙事物件”（枪/信/药/按钮），截特写并写它承担的信息。",
            "拍自己手部动作 10 个镜头，练“手也会演戏”。",
            "给插入镜分类：给信息、给悬念、还是给节奏。",
        ],
    },
    "screen-gaze": {
        "training": "练识别“屏幕即画面”，当代监视/界面叙事的构图。",
        "check": "屏幕边界是否在画面里清晰可读，或屏幕本身就是构图平面。",
        "confused": [
            ("物·细节", "非电子物件 → 物；电子屏幕、界面内容可读 → 屏·凝视。"),
            ("框中框", "屏幕即内框；但若“屏幕内容/界面”是信息主体 → 屏·凝视。"),
            ("贴脸", "屏幕里的大脸若仍以屏幕平面为主 → 屏；以人脸为主 → 贴脸或剪影。"),
        ],
        "anti": [
            "电视只是背景家具、屏幕虚焦不可读 → 不是。",
            "电脑屏幕只照亮脸、内容不可辨 → 更接近贴脸/中景。",
        ],
        "practice": [
            "找 3 个“屏幕占画面”的镜头，判断是监视/信息/异化哪一类。",
            "用手机界面全屏构图（录屏＋环境反射），体会“界面即画框”。",
            "统计《黑镜》某一集里屏幕镜头的占比，理解它的类型语法。",
        ],
    },
    "crowd-mass": {
        "training": "练把人群密度本身当视觉主语。",
        "check": "数得清吗？3 人以上、且人群构成视觉重量，不是背景板。",
        "confused": [
            ("远·世界", "人群大到大成地理/纹理 → 远·世界；能数清人、密度是戏 → 群·势。"),
            ("双人同框", "2 人是关系，3 人以上且集体是主语 → 群。"),
            ("俯·压人", "俯拍人群常两读；看密度与秩序是否在讲“群体压力”。"),
        ],
        "anti": [
            "背景虚化人群、主体是前面的个人 → 不是。",
            "三人散落画面、不构成视觉重量 → 不是。",
        ],
        "practice": [
            "找 3 张群像，判断密度与秩序（队形/散乱/包围）带来的情绪。",
            "用广角拍地铁、食堂人群，练“人挤人也是构图”。",
            "对比群像与主角特写的切换点，感受个体/群体的剪辑节奏。",
        ],
    },
    "silhouette": {
        "training": "练先读形再读脸：逆光造型与符号化能力。",
        "check": "眯眼看：能否只凭外形读出动作与情绪。",
        "confused": [
            ("背影", "背影可能逆光成剪影；剪影强调“外形符号”，背影强调“背对的叙事”。"),
            ("贴脸", "极近特写＋强逆光只剩轮廓 → 剪影；仍能看清五官 → 贴脸。"),
            ("屏·凝视", "屏幕亮、人成剪影的画面两读；看屏幕内容是否主导。"),
        ],
        "anti": [
            "暗调画面但五官仍清晰 → 不是。",
            "建筑/物体剪影、画面里没有人形 → 不是（那是影调，不是镜头感类型）。",
        ],
        "practice": [
            "在日落、门口、窗前逆光拍人形轮廓，练“只留外形也能读动作”。",
            "把剪影静帧调亮两档，看暗部还剩多少信息，理解“剪影＝主动放弃细节”。",
            "找 3 个剪影镜头，判断轮廓在讲什么（神性/威胁/孤独）。",
        ],
    },
    "frame-box": {
        "training": "练二次构图（内框）对主体的囚禁与引导。",
        "check": "数画框：主体周围是否有第二道明确矩形（门/窗/镜/栅栏）。",
        "confused": [
            ("屏·凝视", "屏幕/界面形成的框 → 屏；建筑/装置形成的框 → 框中框。"),
            ("物·细节", "物件是信息主体 → 物；物件是“框” → 框中框。"),
            ("留白·空", "内框里大片空 → 两读；看“关住人”的框是否成立。"),
        ],
        "anti": [
            "背景里的画框、门框与人无关（不在构图关系里）→ 不是。",
            "画面边缘恰好有柱子遮挡、内框不完整 → 不是。",
        ],
        "practice": [
            "用门、窗、镜子、栅栏拍 5 张“内框套人”，比较“囚禁”与“引导”两种方向。",
            "找电影里“镜子中的框中框”，注意镜像的二次构图。",
            "把内框遮住再对比：信息与情绪少了什么。",
        ],
    },
    "empty-air": {
        "training": "练负空间与“孤独的体积感”。",
        "check": "遮住人：剩余空间是否仍然有情绪、面积是否明显大于人。",
        "confused": [
            ("远·世界", "都以“大”为特征：远·世界靠环境尺度，留白靠**空白本身**的情绪。人小且环境空时两读，看作者意图。"),
            ("框中框", "空白在框内 → 两读；框本身是主体 → 框中框。"),
            ("物·细节", "空白底上的小物件 → 两读；物件是信息核心 → 物。"),
        ],
        "anti": [
            "人物居中、四周环境与人物信息量相当 → 不是留白。",
            "纯黑场/纯色转场（没有可读空间）→ 不是。",
        ],
        "practice": [
            "同一张脸放画左/画右/画中，三张对比负空间张力。",
            "找 3 个“空得有心事”的镜头，各写一句情绪词。",
            "练留白方向：空留在视线前方＝期待，留在背后＝压迫。",
        ],
    },
    "body-stance": {
        "training": "练全身姿态与身体语言：站位就是人物。",
        "check": "能否从头到脚读出姿态？遮住脸后身体是否还在讲故事。",
        "confused": [
            ("远·世界", "人小到成点、读不出姿态 → 远·世界；全身姿态可读 → 全身·站位。"),
            ("中景·说话", "牛仔景（大腿以上）到全身 → 全身；腰上/胸上 → 中景。"),
            ("背影", "全身背影可两读；看“姿态”与“背对”哪个是主语。"),
        ],
        "anti": [
            "只有脚/腿局部 → 物·细节。",
            "距离太远、姿态不可读 → 远·世界。",
        ],
        "practice": [
            "同一被摄者拍 5 种站姿（叉腰/含胸/军姿/倚墙/前倾），比较身体语言。",
            "找“谁站谁坐”的对峙镜头，分析高度差与权力。",
            "用牛仔景拍对峙，练“不用台词也能读懂关系”。",
        ],
    },
    "talk-mid": {
        "training": "练对话基本景别：表情与手同框的距离感。",
        "check": "是否到“腰上/胸上”：能看到表情与手的对话距离。",
        "confused": [
            ("贴脸", "分界在胸线/肩线：到胸上、带肩 → 中景；只剩脸 → 贴脸。"),
            ("双人同框", "两人都可读的中景可两读；关系是主语 → 双人同框。"),
            ("过肩", "过肩可以是中景景别；锚点在有前后景肩背。"),
        ],
        "anti": [
            "大远景里对话、表情不可读 → 不是。",
            "只拍手/道具的对话插入镜 → 物·细节。",
        ],
        "practice": [
            "同一段对话用 wide/medium/close 三档各拍一遍，比较信息量。",
            "找 3 个中景对话镜头，标出“手在做什么”。",
            "观察中景里背景如何参与表演（谁在听、谁在动）。",
        ],
    },
}


# ---------------------------------------------------------------- 02 词典

def gen_dictionary(collections, picks):
    items = collections["collections"]
    assert [c["id"] for c in items] == CARD_IDS, "shot-collections 顺序与卡片编号不一致"
    pick_by_id = {p["id"]: p for p in picks["picks"]}
    per_coll = {c["id"]: [p for p in picks["picks"] if p["collectionId"] == c["id"]]
                for c in items}
    total_picks = sum(len(v) for v in per_coll.values())
    assert total_picks == 201

    # ---- 16 张卡
    file_names = []
    for idx, c in enumerate(items, 1):
        cid = c["id"]
        card_name = f"{idx:02d}_{c['nameZh']}"
        fname = card_name + ".md"
        file_names.append(fname)
        ed = EDITORIAL[cid]
        cps = per_coll[cid]
        examples = [pick_by_id[pid] for pid in CARD_PICK_IDS[cid]]
        assert len(examples) == len(CARD_PICK_IDS[cid])

        blocks = [
            frontmatter(card_name, ["镜头感", "镜头语言", "构图"] + TAG_BASE,
                        [("collection_id", cid), ("sample_count", len(cps))]),
            f"# {card_name} · {c['nameEn']}",
            abstract(f"**{c['nameZh']}**（{c['nameEn']}）：{c['feel']} "
                     f"本类入库 {len(cps)} 张人工核验静帧，下面挑 {len(examples)} 张代表作例子。"),
            "## 定义（FilmLike 数据原文）\n\n"
            f"> {c['feel']}\n\n"
            f"**编辑补充 · 这类在练什么**：{ed['training']}",
            "## 必看特征（FilmLike 数据原文）\n\n"
            f"> {c['mustSee']}\n\n"
            f"**编辑补充 · 三秒判断**：{ed['check']}",
            "## 易混淆与反例（编辑补充）\n\n"
            "先看它最容易和谁混，再看什么不算：\n\n"
            "| 容易混成 | 分界点 |\n| :--- | :--- |\n"
            + "\n".join(f"| {clean_cell(a)} | {clean_cell(b)} |" for a, b in ed["confused"])
            + "\n\n**反例（不算这一类）**：\n"
            + "\n".join(f"- {a}" for a in ed["anti"]),
            f"## 代表案例（{len(examples)} 张静帧，均来自人工核验 picks）\n\n"
            "| 作品 | 为什么算这一类（原数据 why） | 静帧 |\n"
            "| :--- | :--- | :--- |\n"
            + "\n".join(
                f"| {clean_cell(pick_film_label(p))} | {clean_cell(clean_why(p['why']))} | {img_link(p['src'])} |"
                for p in examples),
            "## 怎么练（编辑补充）\n\n"
            + "\n".join(f"{i}. {x}" for i, x in enumerate(ed["practice"], 1)),
            "## 数据口径\n\n"
            f"- 本类示例数：**{len(cps)}** / 全库 {len(picks['picks'])} 条 picks；覆盖作品 "
            f"{len({p['film'] for p in cps})} 部（按 picks 的 film 去重；黑镜按一个作品计）。\n"
            "- 来源：`data/shot-collections.json`（16 类定义）、`data/collection-picks.json`（picks 与 why）；"
            f"静帧：`_原始数据/FilmLike/media/` 下对应 `src` 路径。\n"
            "- 静帧版权归原片方，仅个人学习研究。",
            nav([
                "上级：[[00_FilmLike镜头感词典总览]] ｜ 拉片：[[00_FilmLike拉片目录总览]] ｜ 方法：[[02_FilmLike_镜头感与拉片时间线使用说明]]",
                "上一类：" + (f"[[{idx-1:02d}_{items[idx-2]['nameZh']}]]" if idx > 1 else "（本篇是第一类）")
                + " ｜ 下一类：" + (f"[[{idx+1:02d}_{items[idx]['nameZh']}]]" if idx < len(items) else "（本篇是最后一类）"),
                "原始数据：`_原始数据/FilmLike/data/shot-collections.json`、`collection-picks.json`",
            ]),
        ]
        write_md(DICT_DIR / fname, blocks)

    # ---- 总览
    counts = [len(per_coll[c["id"]]) for c in items]
    works = {p["film"] for p in picks["picks"]}
    rows = []
    for idx, c in enumerate(items, 1):
        rows.append(
            f"| {idx:02d} | **{c['nameZh']}** | {c['nameEn']} | {c['feel']} | "
            f"{c['mustSee']} | {len(per_coll[c['id']])} | [[{idx:02d}_{c['nameZh']}]] |")
    overview = [
        frontmatter("00_FilmLike镜头感词典总览", ["镜头感", "镜头语言", "构图"] + TAG_BASE),
        "# FilmLike 镜头感词典 · 16 类速查",
        abstract("FilmLike 把电影静帧按“镜头感”分成 16 类，每张图都写了为什么算这一类。"
                 "本页是 16 类速查大表＋全部卡片入口；数字全部从 `collection-picks.json`（201 条）现算。"),
        "## 一、这是什么\n\n"
        f"{SOURCE} 是一个“按镜头感跨片刷静帧”的开源产品。它把 16 类构图感受做成可浏览集合，"
        f"并从 {len(works)} 部作品（{len(works) - 1} 部电影 + 《黑镜》）里人工核验了 **{len(picks['picks'])} 张** 静帧归入对应类别，"
        "每张都附一句 `why`（为什么算这一类）。\n\n"
        "**用法不是背术语，而是建立“感受 → 构图特征”的条件反射**：先看这一类长什么样，"
        "再回到片子里一眼认出它。",
        "## 二、16 类速查大表\n\n"
        "| # | 中文名 | 英文名 | 一句话感受 | 必看特征 | 示例数 | 卡片 |\n"
        "| :-: | :--- | :--- | :--- | :--- | :-: | :--- |\n" + "\n".join(rows),
        "## 三、怎么用这张词典\n\n"
        f"1. **先刷总览**：16 类里挑 3 类你写分镜时最缺的（多数人是「{items[0]['nameZh']}」「{items[2]['nameZh']}」「{items[1]['nameZh']}」），"
        "各点开卡片，把 3–6 张代表静帧看完再走。\n"
        "2. **再看卡片**：只看定义（feel）和必看特征（mustSee）两句原文，"
        "然后遮住 `why` 自己判断“这张为什么算这一类”，最后对照原文。\n"
        "3. **最后反向用**：拉片时遇到说不清“为什么这个画面有感觉”的镜头，"
        "回到速查表按“必看特征”找最近的一类；找不到就说明它不属于这 16 类，也是有效结论。\n\n"
        f"> 提示：示例数少的类（如 {min(counts)} 条）不是不重要，而是这类静帧在目前 {len(works)} 部作品里本来就稀有；"
        "它们往往是最好用的“调味料”。",
        "## 四、数据统计（复算口径）\n\n"
        "| 指标 | 数值 | 算法 |\n| :--- | ---: | :--- |\n"
        f"| 镜头感类别 | 16 | `shot-collections.json` → `collections` 长度 |\n"
        f"| 人工核验静帧 | {len(picks['picks'])} | `collection-picks.json` → `picks` 长度 |\n"
        f"| 覆盖作品 | {len(works)} | picks 的 `film` 去重（黑镜不区分集数） |\n"
        f"| 单类示例数 | {min(counts)}–{max(counts)}（中位数 {statistics.median(counts):.0f}） | 按 `collectionId` 分组计数 |\n"
        f"| 分类方法 | vision-verified | 数据文件 `method` 字段：人工/识图逐张核验 |\n"
        f"| 数据更新 | {picks['updatedAt'][:10]} | `collection-picks.json` → `updatedAt` |\n\n"
        "各作品被收录静帧数（picks 口径）："
        + "、".join(f"{k} {v}" for k, v in
                   sorted({w: sum(1 for p in picks['picks'] if p['film'] == w) for w in works}.items(),
                          key=lambda kv: -kv[1]))
        + "。",
        "## 五、16 张卡片目录\n\n"
        + "\n".join(f"- [[{idx:02d}_{c['nameZh']}]] · {c['nameEn']}（{len(per_coll[c['id']])} 例）"
                    for idx, c in enumerate(items, 1)),
        nav([
            "上级：[[00_电影拉片与导演资源库_MOC]] ｜ 拉片时间线：[[00_FilmLike拉片目录总览]] ｜ 方法：[[02_FilmLike_镜头感与拉片时间线使用说明]]",
            "原始数据：`_原始数据/FilmLike/`（含 `_数据说明.md`）",
        ]),
    ]
    write_md(DICT_DIR / "00_FilmLike镜头感词典总览.md", overview)
    return file_names


# ---------------------------------------------------------------- 03 拉片时间线

EP_RE = re.compile(r"bm-s(\d{2})e(\d{2})")


def pick_film_label(p) -> str:
    """picks 里黑镜只写“黑镜”，从 src 补集号。"""
    if p["film"] == "黑镜":
        m = EP_RE.search(p["src"])
        if m:
            return f"黑镜 S{m.group(1)}E{m.group(2)}"
    return p["film"]


def note_basename(f) -> tuple[str, str]:
    """返回 (文件名不含 .md, 标题显示的片名)。"""
    if f["kind"] == "series":
        # catalog 里 film 形如 “黑镜 S01E01”
        parts = f["film"].split(" ")
        ep = parts[1] if len(parts) > 1 else f["id"].upper()
        return f"《黑镜》{ep}_FilmLike拉片", f"《黑镜》{ep}"
    return f"《{f['film']}》_FilmLike拉片", f"《{f['film']}》"


def film_stats(f) -> dict:
    durs_a = [sh["duration"] for s in f["scenes"] for sh in s["shots"]]
    durs_b = [sh["duration"] for s in f["scenes"] for sh in s["shots"][:-1]]
    minutes = f["durationSec"] / 60.0
    sa = stats_of(durs_a)
    sb = stats_of(durs_b)
    return {
        "a": sa, "b": sb, "minutes": minutes,
        "density_a": len(durs_a) / minutes,
        "density_b": len(durs_b) / minutes,
        "n_clamped": len(f["scenes"]),
    }


def scene_stats(s) -> dict:
    durs = [sh["duration"] for sh in s["shots"]]
    return {
        "all": stats_of(durs),
        "b": stats_of(durs[:-1]),
        "density": len(durs) / (s["duration"] / 60.0),
    }


def gen_timeline(catalog):
    films = catalog["films"]
    note_names = {}
    for f in films:
        base, _ = note_basename(f)
        note_names[f["id"]] = base

    # 全库统计（总览与篇内引用共用）
    all_a, all_b = [], []
    for f in films:
        for s in f["scenes"]:
            all_a += [sh["duration"] for sh in s["shots"]]
            all_b += [sh["duration"] for sh in s["shots"][:-1]]
    g = {
        "n_film": sum(1 for f in films if f["kind"] == "film"),
        "n_series": sum(1 for f in films if f["kind"] == "series"),
        "runtime": sum(f["durationSec"] for f in films),
        "scenes": sum(len(f["scenes"]) for f in films),
        "shots": len(all_a),
        "a": stats_of(all_a),
        "b": stats_of(all_b),
        "clamped": sum(len(f["scenes"]) for f in films),
    }
    g["density_a"] = g["shots"] / (g["runtime"] / 60.0)
    g["density_b"] = g["b"]["n"] / (g["runtime"] / 60.0)

    scene_list = [(s["duration"], f, s) for f in films for s in f["scenes"]]

    # ---- 28 篇分片笔记
    for pos, f in enumerate(films):
        base, display = note_basename(f)
        st = film_stats(f)
        assert st["a"]["n"] == f["shotTotal"]
        n_local = len(list((MEDIA_DIR / "auto-lapi" / f["id"]).glob("*.jpg")))
        assert n_local == f["shotTotal"], (f["id"], n_local)

        kind_label = "电影" if f["kind"] == "film" else "剧集（黑镜单集）"
        prev_f = films[pos - 1] if pos > 0 else None
        next_f = films[pos + 1] if pos < len(films) - 1 else None

        # 场次表
        scene_rows = []
        for s in f["scenes"]:
            scene_rows.append(
                f"| {s['index']:02d} | {clean_cell(s['nameZh'])} | {s['tLabel']} – {s['tEndLabel']} | "
                f"{fmt_hms(s['duration'])} | {len(s['shots'])} | {clean_cell(s.get('note'))} |")

        # 逐场镜头表
        scene_blocks = []
        for s in f["scenes"]:
            ss = scene_stats(s)
            extra = ""
            if s.get("nameEn"):
                extra = f"（{s['nameEn']}）"
            shot_rows = []
            for sh in s["shots"]:
                is_last = sh is s["shots"][-1]
                mark = " †" if is_last else ""
                shot_rows.append(
                    f"| {sh['indexInScene']} | {sh['tLabel']} – {sh['tEndLabel']} | "
                    f"{sh['duration']:.1f}s{mark} | {img_link(sh['src'])} |")
            scene_blocks.append(
                f"### 场 {s['index']:02d} · {s['nameZh']}{extra}\n\n"
                f"`{s['tLabel']} – {s['tEndLabel']}` · 时长 {fmt_hms(s['duration'])} · "
                f"采样 {len(s['shots'])} 镜 · 平均采样镜长 {fmt_s(ss['b']['mean'])}（剔除场末 †）\n\n"
                "| 镜号 | 起止时间码 | 时长 | 静帧 |\n| :-: | :--- | ---: | :--- |\n"
                + "\n".join(shot_rows))

        # 分场节奏表
        rhythm_rows = []
        for s in f["scenes"]:
            ss = scene_stats(s)
            rhythm_rows.append(
                f"| {s['index']:02d} | {clean_cell(s['nameZh'])} | {fmt_hms(s['duration'])} | "
                f"{fmt_s(ss['b']['mean'])} | {fmt_s(ss['b']['min'])} | {fmt_s(ss['b']['max'])} | "
                f"{ss['density']:.2f} |")
        density_rows = []

        # 全库参照
        film_mean_b = st["b"]["mean"]
        diff = film_mean_b - g["b"]["mean"]
        fastest_scene = max(f["scenes"], key=lambda s: scene_stats(s)["b"]["mean"])
        slowest_scene = min(f["scenes"], key=lambda s: scene_stats(s)["b"]["mean"])
        longest_shot = max(
            ((sh["duration"], s) for s in f["scenes"] for sh in s["shots"][:-1]),
            key=lambda x: x[0])
        shortest_shot = min(
            ((sh["duration"], s) for s in f["scenes"] for sh in s["shots"][:-1]),
            key=lambda x: x[0])

        blocks = [
            frontmatter(base, ["拉片", "FilmLike", "时间线", "镜头语言"],
                        [("film", f["film"]), ("scenes", len(f["scenes"])),
                         ("sampled_shots", f["shotTotal"])]),
            f"# {display}_FilmLike 拉片",
            abstract(f"一页看完{display}的剧情分场与抽样镜头节奏："
                     f"{len(f['scenes'])} 场 · {f['shotTotal']} 个采样镜头 · 片长 {fmt_hms(f['durationSec'])}。"
                     "**每场只抽 12 镜，不是完整镜头表。**"),
            warning_callout([
                f"**开源抽样**：本片 {len(f['scenes'])} 场，每场只抽 12 个镜头 → "
                f"共 {f['shotTotal']} 个采样镜，**非完整镜头表**；真实切点数远大于此。",
                "场次为剧情分场（覆盖全片 100% 时长），场名来自 FilmLike 的叙事地图；切点由机器检测。",
                f"场末镜（表格中 †，全片 {len(f['scenes'])} 个）的结束时间被数据对齐到场景末尾，"
                "时长偏高，只用于定位时间，不参与节奏统计。",
                "静帧为原片截图，版权归原片方，仅个人学习研究。",
            ]),
            "## 一、元信息\n\n"
            "| 项目 | 值 |\n| :--- | :--- |\n"
            f"| 片名 | {display} |\n"
            f"| 类型 | {kind_label} |\n"
            f"| 片长 | {fmt_hms(f['durationSec'])}（{f['durationSec']:.1f}s） |\n"
            f"| 剧情分场 | {len(f['scenes'])} 场 |\n"
            f"| 采样镜头 | {f['shotTotal']}（每场 12） |\n"
            f"| 采样平均镜长 | {fmt_s(st['a']['mean'])}（口径 A）／{fmt_s(st['b']['mean'])}（口径 B） |\n"
            f"| 采样切点密度 | {st['density_a']:.2f} 个/分钟（估算） |\n"
            f"| 数据文件 | `_原始数据/FilmLike/data/lapi-catalog.json` → `films[]` 中 `id: {f['id']}` |\n"
            f"| 本地静帧 | `_原始数据/FilmLike/media/auto-lapi/{f['id']}/`（{n_local} 张） |",
            "## 二、场次表\n\n"
            "| 场号 | 场名 | 时间码 | 时长 | 采样镜数 | 一句话 note |\n"
            "| :-: | :--- | :--- | ---: | :-: | :--- |\n" + "\n".join(scene_rows),
            "## 三、逐场镜头表\n\n"
            "> 每场 12 个采样镜，按时间码升序。† 为场末夹取镜（结束时间对齐到场景末尾，时长偏高，慎用）。",
            "\n\n".join(scene_blocks),
            "## 四、节奏统计\n\n"
            f"### 4.1 全片（两套口径）\n\n"
            f"> 口径 A = 全部 {st['a']['n']} 个采样镜；口径 B = 剔除 {st['n_clamped']} 个场末夹取镜后的 "
            f"{st['b']['n']} 个采样镜（更接近真实镜长分布，建议引用 B）。\n\n"
            "| 指标 | 口径 A：全部采样镜 | 口径 B：剔除场末镜 | 算法 |\n"
            "| :--- | ---: | ---: | :--- |\n"
            f"| 参与统计镜头数 | {st['a']['n']} | {st['b']['n']} | A=全部 shots；B=每场去掉最后 1 镜 |\n"
            f"| 平均镜长 | {fmt_s(st['a']['mean'])} | {fmt_s(st['b']['mean'])} | 算术平均（`duration` 字段，1 位小数） |\n"
            f"| 中位镜长 | {fmt_s(st['a']['median'])} | {fmt_s(st['b']['median'])} | 排序取中位数 |\n"
            f"| 最短镜 | {fmt_s(st['a']['min'])} | {fmt_s(st['b']['min'])} | 最小值 |\n"
            f"| 最长镜 | {fmt_s(st['a']['max'])} | {fmt_s(st['b']['max'])} | 最大值 |\n"
            f"| 切点密度（估算） | {st['density_a']:.2f} 个/分钟 | {st['density_b']:.2f} 个/分钟 | 该口径镜头数 ÷ 片长（{st['minutes']:.1f} 分钟）；**采样密度，不是真实切点密度** |\n\n"
            f"### 4.2 分场节奏\n\n"
            "| 场号 | 场名 | 时长 | 平均镜长（B） | 最短 | 最长 | 采样密度（个/分钟） |\n"
            "| :-: | :--- | ---: | ---: | ---: | ---: | ---: |\n" + "\n".join(rhythm_rows),
            "### 4.3 镜长分布（口径 B）\n\n"
            "| 0–2s | 2–5s | 5–10s | ≥10s | 合计 |\n| ---: | ---: | ---: | ---: | ---: |\n"
            f"| {st['b']['dist'][0]} | {st['b']['dist'][1]} | {st['b']['dist'][2]} | {st['b']['dist'][3]} | {st['b']['n']} |",
            "### 4.4 节奏速读（编辑补充）\n\n"
            f"- 本片口径 B 平均镜长 **{fmt_s(st['b']['mean'])}**，全库 {g['n_film'] + g['n_series']} 部/剧均值 {fmt_s(g['b']['mean'])}"
            f"（{'+' if diff >= 0 else ''}{diff:.1f}s）。\n"
            f"- 平均镜长最长的场：第 {fastest_scene['index']:02d} 场《{fastest_scene['nameZh']}》"
            f"（{fmt_s(scene_stats(fastest_scene)['b']['mean'])}）；最短：第 {slowest_scene['index']:02d} 场"
            f"《{slowest_scene['nameZh']}》（{fmt_s(scene_stats(slowest_scene)['b']['mean'])}）。\n"
            f"- 最长的非场末镜 {fmt_s(longest_shot[0])}，出现在第 {longest_shot[1]['index']:02d} 场；"
            f"最短镜 {fmt_s(shortest_shot[0])}。\n"
            "- 注意：机器切点检测在部分作品（尤其《黑镜》个别单集）会漏检，数据里因此出现超长“镜头”；"
            "引用极值前先对照静帧确认是否真的没有切点。",
            "## 五、怎么用这篇笔记拉片（编辑补充）\n\n"
            "1. 先读「场次表」按剧情挑一场（note 列就是这一场在讲什么），再进「逐场镜头表」按时间码顺序过。\n"
            "2. 每过 4–6 镜暂停一次，用一句话记：景别 / 机位 / 运动 / 为什么在这里切。\n"
            "3. 回到节奏统计对照：这一场的平均镜长在片里算快还是慢？最长镜压在戏的哪个位置？\n"
            "4. 想练镜头感时，把某张静帧拿去词典对号入座（[[00_FilmLike镜头感词典总览]]）。",
            nav([
                "上级：[[00_FilmLike拉片目录总览]] ｜ 词典：[[00_FilmLike镜头感词典总览]] ｜ 方法：[[02_FilmLike_镜头感与拉片时间线使用说明]]",
                (f"上一部：[[{note_names[prev_f['id']]}]]" if prev_f else "上一部：（本篇是第一部）")
                + " ｜ " + (f"下一部：[[{note_names[next_f['id']]}]]" if next_f else "下一部：（本篇是最后一部）"),
                f"原始数据：`_原始数据/FilmLike/data/lapi-catalog.json`（film id: `{f['id']}`）",
            ]),
        ]
        write_md(TL_DIR / f"{base}.md", blocks)

    # ---- 总览
    rows = []
    for f in films:
        base, display = note_basename(f)
        kind = "电影" if f["kind"] == "film" else "剧集"
        rows.append(f"| {display} | {kind} | {fmt_hms(f['durationSec'])} | {len(f['scenes'])} | "
                    f"{f['shotTotal']} | [[{base}]] |")

    top_scenes = sorted(scene_list, key=lambda x: -x[0])[:5]
    bottom_scenes = sorted(scene_list, key=lambda x: x[0])[:5]
    top_rows = "\n".join(
        f"| {f['film']} · 场 {s['index']:02d} | {s['nameZh']} | {fmt_hms(s['duration'])} | {len(s['shots'])} |"
        for _, f, s in top_scenes)
    bottom_rows = "\n".join(
        f"| {f['film']} · 场 {s['index']:02d} | {s['nameZh']} | {fmt_hms(s['duration'])} | {len(s['shots'])} |"
        for _, f, s in bottom_scenes)

    overview = [
        frontmatter("00_FilmLike拉片目录总览", ["拉片", "FilmLike", "时间线", "镜头语言"]),
        "# FilmLike 拉片时间线 · 28 部片/剧总览",
        abstract(f"FilmLike 的拉片数据：{g['n_film']} 部电影 + {g['n_series']} 集《黑镜》，共 **{g['scenes']} 场**、"
                 f"**{g['shots']} 个采样镜头**、总片长 **{fmt_hms(g['runtime'])}**。"
                 "每场附剧情场名与会话时间码，点进分片笔记即可逐场看静帧。"),
        warning_callout([
            "**开源抽样，不是完整镜头表**：`lapi-catalog.json` 每场只抽 12 个镜头，"
            f"1500 = 125 场 × 12 镜；真实切点数远大于此。",
            "场次是剧情分场，覆盖每部片 100% 时长；切点由机器检测，个别集有漏检（会出现超长“镜头”）。",
            "场末镜（每场最后一镜）结束时间被对齐到场景末尾，时长偏高；节奏统计给出 A/B 两套口径。",
            "本库不含任何视频文件，只有静帧；静帧版权归原片方，仅个人学习研究。",
        ]),
        "## 一、全库统计（全部从 JSON 复算）\n\n"
        "| 指标 | 数值 | 算法 |\n| :--- | ---: | :--- |\n"
        f"| 作品数 | {g['n_film'] + g['n_series']}（电影 {g['n_film']} + 黑镜 {g['n_series']} 集） | `lapi-catalog.json` → `films` 计数；`kind` 分组 |\n"
        f"| 剧情分场 | {g['scenes']} | `films[].sceneTotal` 求和 |\n"
        f"| 采样镜头 | {g['shots']} | `films[].shotTotal` 求和（= 场数 × 12） |\n"
        f"| 总片长 | {fmt_hms(g['runtime'])}（{g['runtime']:.0f}s） | `durationSec` 求和 |\n"
        f"| 平均片长 | {g['runtime'] / len(films) / 60:.1f} 分钟 | 总片长 ÷ 28 |\n"
        f"| 平均场数 | {g['scenes'] / len(films):.2f} 场/部 | 场数 ÷ 28 |\n"
        f"| 采样平均镜长（A） | {fmt_s(g['a']['mean'])} | 全部 1500 镜 duration 均值 |\n"
        f"| 采样平均镜长（B） | {fmt_s(g['b']['mean'])} | 剔除 125 个场末夹取镜后 1375 镜均值 |\n"
        f"| 中位镜长（B） | {fmt_s(g['b']['median'])} | 中位数 |\n"
        f"| 最短 / 最长镜（B） | {fmt_s(g['b']['min'])} / {fmt_s(g['b']['max'])} | 极值 |\n"
        f"| 采样切点密度（A） | {g['density_a']:.2f} 个/分钟 | 1500 ÷ 总片长分钟数；**估算，非真实切点密度** |\n"
        f"| 采样切点密度（B） | {g['density_b']:.2f} 个/分钟 | 1375 ÷ 总片长分钟数 |\n\n"
        "镜长分布（口径 B，共 1375 镜）："
        f"0–2s **{g['b']['dist'][0]}** 镜 ｜ 2–5s **{g['b']['dist'][1]}** 镜 ｜ "
        f"5–10s **{g['b']['dist'][2]}** 镜 ｜ ≥10s **{g['b']['dist'][3]}** 镜。",
        "## 二、28 部片/剧清单\n\n"
        "| 片名 | 类型 | 总时长 | 场数 | 采样镜数 | 本地入口 |\n"
        "| :--- | :--- | ---: | :-: | :-: | :--- |\n" + "\n".join(rows),
        "## 三、全库最长 / 最短的场（编辑整理）\n\n"
        "最长 5 场：\n\n| 作品 · 场 | 场名 | 时长 | 采样镜数 |\n| :--- | :--- | ---: | :-: |\n" + top_rows
        + "\n\n最短 5 场：\n\n| 作品 · 场 | 场名 | 时长 | 采样镜数 |\n| :--- | :--- | ---: | :-: |\n" + bottom_rows,
        "## 四、怎么用这套拉片数据\n\n"
        "1. **从总览挑片**：按类型/片长/场数挑一部，进分片笔记先看「场次表」找到你想拆的戏。\n"
        "2. **逐场过镜**：每场 12 个采样镜按时间码排好，配静帧；一次只拆一场（10–20 分钟）。\n"
        "3. **配词典训练**：把静帧拿去 16 类镜头感里对号（[[00_FilmLike镜头感词典总览]]），"
        "练“看到画面就能叫出类型”。\n"
        "4. **自己补全**：抽样只覆盖每场 12 镜，真要逐镜拉片，用本表时间码回原片补齐——"
        "本笔记负责给你“场次骨架 + 采样锚点”。",
        "## 五、字段与口径\n\n"
        "| 字段 | 含义 | 注意 |\n| :--- | :--- | :--- |\n"
        "| `durationSec` | 片长（秒） | 全片时长 |\n"
        "| `scenes[]` | 剧情分场 | 覆盖全片 100% 时长 |\n"
        "| `shots[]` | 采样镜头 | **每场固定 12 个，不是全部镜头** |\n"
        "| `tLabel` / `tEndLabel` | 起止时间码 | 镜头精确到 0.01s，场次到分钟 |\n"
        "| `duration` | 单镜时长（秒，1 位小数） | 场末镜被对齐到场景末尾，偏长 |\n"
        "| `shotTotal` | 采样镜数 | = 场数 × 12，**不是影片真实总镜数** |\n"
        "| `cut-sequences.json` | 场次序列（125 条） | 与 `lapi-catalog` 一一对应，本笔记未重复引用 |",
        nav([
            "上级：[[00_电影拉片与导演资源库_MOC]] ｜ 方法：[[02_FilmLike_镜头感与拉片时间线使用说明]] ｜ 词典：[[00_FilmLike镜头感词典总览]]",
            "原始数据：`_原始数据/FilmLike/data/lapi-catalog.json`、`cut-sequences.json`",
        ]),
    ]
    write_md(TL_DIR / "00_FilmLike拉片目录总览.md", overview)
    return note_names, g


# ---------------------------------------------------------------- 01 使用说明

def gen_method(catalog, collections, picks, g):
    films = catalog["films"]
    # 找一个适合举例的镜头
    joker = next(f for f in films if f["id"] == "joker")
    ex_scene = joker["scenes"][0]
    ex_shot = ex_scene["shots"][0]
    far_pick = next(p for p in picks["picks"] if p["id"] == "far-01")

    blocks = [
        frontmatter("02_FilmLike_镜头感与拉片时间线使用说明", ["拉片", "FilmLike", "方法", "镜头语言"]),
        "# FilmLike 使用说明：镜头感模式 × 拉片时间线模式",
        abstract("FilmLike 有两种用法：**镜头感**（跨片刷同一类构图）和**拉片**（按剧情场次逐镜看切点）。"
                 "这篇说明两种模式各怎么用、数据是怎么来的、以及一条「先词典后单片」的练习路径。"),
        "## 一、两种模式，解决两个不同的问题\n\n"
        "| | 镜头感模式 | 拉片时间线模式 |\n"
        "| :--- | :--- | :--- |\n"
        "| 解决什么 | 「这个画面为什么有感觉」——按构图感受归类 | 「这场戏怎么剪的」——按剧情场次看镜头顺序与节奏 |\n"
        "| 数据 | `shot-collections.json`（16 类）+ `collection-picks.json`（201 条人工核验静帧 + why） | "
        f"`lapi-catalog.json`（{len(films)} 部/剧、{g['scenes']} 场、{g['shots']} 采样镜） |\n"
        "| 本库入口 | [[00_FilmLike镜头感词典总览]]（16 张卡） | [[00_FilmLike拉片目录总览]]（28 篇分片笔记） |\n"
        "| 适合什么时候用 | 没灵感、想建立构图词汇；写分镜前找参考 | 拆解一场戏的切点、镜长、景别变化 |\n\n"
        "## 二、镜头感模式怎么用\n\n"
        "1. **先看定义，不看片名**：进 [[00_FilmLike镜头感词典总览]]，按「一句话感受」挑 2–3 类。\n"
        "2. **自测再对答案**：打开卡片，先只看静帧，自己判断“它为什么算这一类”，"
        "再看数据原文的 `why`。判断和原文不一致时，回到「必看特征」找差在哪。\n"
        "3. **跨片对比**：同一类里换不同的片看——比如远·世界，星战式大场面和文艺片空镜是两种味道。\n"
        "4. **反向检索**：拉片时看到说不清的画面，回速查表按「必看特征」对号入座。\n\n"
        f"示例（「远·世界」的一条核验静帧，{far_pick['film']}）：\n\n"
        f"> {clean_why(far_pick['why'])}\n\n"
        f"{img_link(far_pick['src'])}\n\n"
        "## 三、拉片时间线模式怎么用\n\n"
        "1. **选片 → 选场 → 看镜**：在 [[00_FilmLike拉片目录总览]] 挑一部，进分片笔记，"
        "先从「场次表」按剧情 note 挑一场戏。\n"
        "2. **逐场过镜**：每场 12 个采样镜按时间码排列、配静帧；建议一次只拆一场。"
        "每过 4–6 镜记一句：景别 / 机位 / 运动 / 为什么在这里切。\n"
        "3. **对照节奏统计**：看这一场的平均镜长在片里算快还是慢、最长镜压在哪里。\n"
        "4. **回原片补全**：抽样只是锚点——用本库的时间码回原片，把两镜之间漏掉的镜头补上，"
        "才是完整拉片。\n\n"
        f"示例（{joker['film']} · 场 {ex_scene['index']:02d}《{ex_scene['nameZh']}》第 1 个采样镜，"
        f"{ex_shot['tLabel']}–{ex_shot['tEndLabel']}）：\n\n"
        f"{img_link(ex_shot['src'])}\n\n"
        "## 四、数据来源与抽样口径（重要）\n\n"
        "| 项目 | 说明 |\n| :--- | :--- |\n"
        f"| 来源 | {SOURCE}（线上版 {SITE}） |\n"
        f"| 版本 | commit `{COMMIT[:10]}`（{DATE} 抓取归档；仓库最后提交 2026-08-01） |\n"
        "| 归档 | `_原始数据/FilmLike/`（4 个 JSON + 1636 张静帧 + README/LICENSE） |\n"
        f"| 镜头感 | {len(collections['collections'])} 类定义、{len(picks['picks'])} 条人工核验 picks（每条含 film/why/src） |\n"
        f"| 拉片 | {g['n_film'] + g['n_series']} 部/剧、{g['scenes']} 场、{g['shots']} 个**采样**镜头 |\n"
        f"| 抽样规则 | 每场固定抽 12 镜（{g['scenes']} 场全部为 12）；片长与场次是完整的，镜头是抽样的 |\n"
        "| 切点来源 | 机器检测（不是人工逐帧标注），个别集有漏检 |\n"
        "| 许可 | 代码 MIT；影片静帧版权归原片方，仅个人学习研究，不可再分发/商用 |\n\n"
        "**一句话记住口径**：场次和片长是真的，镜头是每场抽 12 个的样本；"
        "「平均镜长」「切点密度」都是采样估算值，不能当成真实剪辑统计。\n\n"
        "## 五、建议练习路径（先词典，后单片）\n\n"
        "| 阶段 | 做什么 | 产出 |\n| :--- | :--- | :--- |\n"
        "| 第 1 周 | 每天 1 张词典卡片：看 3–6 张代表静帧，做「自测 why」 | 16 类 × 1 条自己的判断笔记 |\n"
        "| 第 2 周 | 挑 2 部片（一部长片 + 一集黑镜），每片只拆 2 场 | 每场 12 镜的镜头表 + 一句话节奏结论 |\n"
        "| 第 3 周 | 同一类型跨片对比：如「贴脸」在 3 部片里的用法差异 | 3 类 × 3 片的对照表 |\n"
        "| 第 4 周 | 回原片补全一场戏的完整镜头表（用本库时间码当锚点） | 完整拉片笔记 1 篇 |\n\n"
        "> 顺序不要反：先词典（建立词汇）→ 再单片（练手）→ 再跨片对比（找风格）；"
        "直接上完整拉片容易变成“记流水账”。\n\n"
        "## 六、版权与使用边界\n\n"
        "- **代码**：FilmLike 仓库为 MIT 许可，可自由使用/修改/分发（保留版权声明）。\n"
        "- **静帧**：全部截自原片，**版权归原片方**；本库仅作个人学习、拉片研究与非商业参考，"
        "请勿再分发、商用或用于训练/发布类用途。\n"
        "- **引用**：对外引用本库数据时，请注明来源 FilmLike（GitHub）与“开源抽样，每场 12 镜”的口径。",
        nav([
            "上级：[[00_电影拉片与导演资源库_MOC]] ｜ 词典：[[00_FilmLike镜头感词典总览]] ｜ 拉片：[[00_FilmLike拉片目录总览]]",
            "原始数据：`_原始数据/FilmLike/`（含 `_数据说明.md`）",
        ]),
    ]
    write_md(METHOD_DIR / "02_FilmLike_镜头感与拉片时间线使用说明.md", blocks)


# ---------------------------------------------------------------- _数据说明.md

def gen_datadoc(catalog, collections, picks, sequences, refs):
    import hashlib

    def size_mb(p: Path) -> str:
        return f"{p.stat().st_size / 1024 / 1024:.1f} MB"

    def sha256(p: Path) -> str:
        h = hashlib.sha256()
        with p.open("rb") as fh:
            for chunk in iter(lambda: fh.read(1 << 20), b""):
                h.update(chunk)
        return h.hexdigest()[:16]

    media_dirs = ["films", "auto-lapi", "black-mirror"]
    media_rows = []
    total_size = 0
    for d in media_dirs:
        files = sorted((MEDIA_DIR / d).rglob("*.jpg"))
        sz = sum(f.stat().st_size for f in files)
        total_size += sz
        media_rows.append(f"| `media/{d}/` | {len(files)} | {sz / 1024 / 1024:.1f} MB |")
    media_total = sum(len(list((MEDIA_DIR / d).rglob('*.jpg'))) for d in media_dirs)

    json_rows = []
    for name in ["shot-collections.json", "collection-picks.json", "lapi-catalog.json", "cut-sequences.json"]:
        p = DATA_DIR / name
        json_rows.append(f"| `data/{name}` | {p.stat().st_size:,} B | `{sha256(p)}` |")

    n_scenes = sum(len(f["scenes"]) for f in catalog["films"])
    n_shots = sum(len(s["shots"]) for f in catalog["films"] for s in f["scenes"])
    n_clamped = sum(1 for f in catalog["films"] for s in f["scenes"]
                    if abs(s["shots"][-1]["tEnd"] - s["tEnd"]) < 0.05)

    blocks = [
        frontmatter("_数据说明", ["拉片", "FilmLike", "原始数据", "数据说明"]),
        "# FilmLike 原始数据说明",
        abstract("这份归档存放 FilmLike 开源仓库的 4 个 JSON 数据、1636 张被引用的影片静帧、README 与 LICENSE，"
                 "以及可复现笔记生成的 `_生成脚本.py`。任何笔记里的数字都能从这里复算。"),
        "## 一、来源与版本\n\n"
        "| 项目 | 内容 |\n| :--- | :--- |\n"
        "| 仓库 | [Galloway0303/filmlike](https://github.com/Galloway0303/filmlike) |\n"
        "| 线上站 | https://galloway0303.github.io/filmlike/ |\n"
        f"| commit | `{COMMIT}`（最后提交 2026-08-01 21:01:33 +0800） |\n"
        f"| 抓取日期 | {DATE}（Asia/Shanghai，完整浅克隆 + 只拷贝被 JSON 引用的图片） |\n"
        "| 许可 | 代码 MIT（见 `LICENSE`）；影片静帧版权归原片方，仅个人学习 |\n"
        "| 说明 | 仓库 README 原文引用的 `docs/showcase/` 展示图未归档（与拉片数据无关） |",
        "## 二、文件清单与数量\n\n"
        "### 2.1 结构\n\n"
        "```text\n_原始数据/FilmLike/\n"
        "├── README.md            # 仓库 README 原文\n"
        "├── LICENSE              # MIT\n"
        "├── _数据说明.md         # 本文件\n"
        "├── _生成脚本.py         # 复现全部笔记（python3）\n"
        "├── data/                # 4 个 JSON\n"
        f"│   ├── shot-collections.json   # {len(collections['collections'])} 类镜头感定义\n"
        f"│   ├── collection-picks.json   # {len(picks['picks'])} 条人工核验静帧归类\n"
        f"│   ├── lapi-catalog.json       # {len(catalog['films'])} 部/剧 · {n_scenes} 场 · {n_shots} 采样镜\n"
        f"│   └── cut-sequences.json      # {len(sequences['sequences'])} 条场次序列（含 beats）\n"
        "└── media/               # 1636 张 jpg（按原路径）\n"
        "    ├── films/           # 106 张（镜头感 picks 用图）\n"
        "    ├── auto-lapi/       # 1500 张（拉片逐场采样静帧）\n"
        "    └── black-mirror/    # 30 张（黑镜 picks 用图）\n```\n\n"
        "### 2.2 JSON（含 sha256 前 16 位）\n\n"
        "| 文件 | 大小 | sha256[:16] |\n| :--- | ---: | :--- |\n" + "\n".join(json_rows)
        + "\n\n### 2.3 静帧\n\n"
        "| 目录 | 数量 | 大小 |\n| :--- | ---: | ---: |\n" + "\n".join(media_rows)
        + f"\n| **合计** | **{media_total}** | **{total_size / 1024 / 1024:.1f} MB** |\n\n"
        "每张静帧都被至少一个 JSON 的 `src` 字段引用（复算：picks / lapi-catalog / cut-sequences 三个含 `src` 字段的 JSON 的并集 = "
        f"{len(refs)} 个唯一路径，与磁盘 {media_total} 张 jpg 完全一致，0 张多余、0 张缺失）。",
        "## 三、4 个 JSON 的字段说明\n\n"
        "### 3.1 shot-collections.json（16 类镜头感）\n\n"
        "| 字段 | 含义 |\n| :--- | :--- |\n"
        "| `version` / `product` | 数据版本与产品说明 |\n"
        "| `collections[]` | 16 个镜头感集合 |\n"
        "| `collections[].id` | 集合 id（如 `far-world`） |\n"
        "| `collections[].nameZh` / `nameEn` | 中/英文名 |\n"
        "| `collections[].feel` | 一句话感受（定义） |\n"
        "| `collections[].mustSee` | 必看特征（怎么判断） |\n\n"
        "### 3.2 collection-picks.json（201 条静帧归类）\n\n"
        "| 字段 | 含义 |\n| :--- | :--- |\n"
        "| `method` | `vision-verified`：逐张识图/肉眼核验 |\n"
        "| `picks[]` | 201 条记录 |\n"
        "| `picks[].id` | 记录 id（如 `far-01`） |\n"
        "| `picks[].collectionId` | 归属的镜头感集合 id |\n"
        "| `picks[].src` | 静帧路径（`/media/...`） |\n"
        "| `picks[].film` | 片名（黑镜只写“黑镜”，集号可从 src 推出） |\n"
        "| `picks[].why` | 为什么算这一类（人工写的判断） |\n\n"
        "### 3.3 lapi-catalog.json（拉片目录，抽样）\n\n"
        "| 字段 | 含义 |\n| :--- | :--- |\n"
        "| `films[]` | 28 部/剧 |\n"
        "| `films[].id` / `film` / `kind` | 仓库 id、片名、类型（film/series） |\n"
        "| `films[].durationSec` | 片长（秒） |\n"
        "| `films[].shotTotal` | **采样**镜数（= 场数 × 12，不是真实总镜数） |\n"
        "| `films[].sceneTotal` | 剧情分场数 |\n"
        "| `films[].scenes[]` | 场次：`index/nameZh/nameEn/note/tStart/tEnd/tLabel/tEndLabel/duration/shotCount/summary` |\n"
        "| `scenes[].shots[]` | 采样镜头：`indexInScene/tStart/tEnd/duration/tLabel/tEndLabel/src` |\n\n"
        "### 3.4 cut-sequences.json（场次序列）\n\n"
        "| 字段 | 含义 |\n| :--- | :--- |\n"
        "| `sequences[]` | 125 条，与 `lapi-catalog` 的 125 场一一对应（id 形如 `joker__sc-01`） |\n"
        "| `titleZh/titleEn/film` | 场次标题、片名 |\n"
        "| `sceneFeel/logic` | 场景情绪与叙事逻辑 |\n"
        "| `beats[]` | 该场镜头序列：`src/t/tLabel/tEndLabel/duration/role/why/kind` |\n\n"
        "## 四、校验结果（生成时自动复算）\n\n"
        "| 校验项 | 结果 |\n| :--- | :--- |\n"
        "| 镜头感集合数 | 16 |\n"
        f"| picks 数 | {len(picks['picks'])} |\n"
        f"| 片/剧数 | {len(catalog['films'])}（电影 {sum(1 for x in catalog['films'] if x['kind'] == 'film')} + 黑镜 {sum(1 for x in catalog['films'] if x['kind'] == 'series')} 集） |\n"
        f"| 场数 | {n_scenes} |\n"
        f"| 采样镜数 | {n_shots}（每场固定 12 镜） |\n"
        f"| cut-sequences ↔ lapi-catalog | 125 条 ↔ 125 场一一对应，1500 beats ↔ 1500 shots 完全一致 |\n"
        f"| 引用图片去重后 | {len(refs)} 张 = 磁盘 {media_total} 张 |\n"
        f"| 场末夹取镜 | {n_clamped}/{n_scenes} 场（结束后对齐到场景末尾） |",
        "## 五、已知数据瑕疵与口径（引用前必读）\n\n"
        "1. **`shotTotal` 不是真实总镜数**：它等于「场数 × 12」，是开源抽样镜数。"
        "例如《小丑》`shotTotal=108`，真实影片镜头数远大于此。\n"
        "2. **场末夹取镜**：每场最后一个采样镜的 `tEnd` 被对齐到场景末尾（125/125 场成立），"
        "导致其 `duration` 偏长（个别达数百秒）。节奏统计因此给出口径 A（全部）与口径 B（剔除场末镜）。\n"
        "3. **机器切点漏检**：切点由机器检测，个别作品（明显如《黑镜》S04E04）出现 200–500s 的超长“镜头”，"
        "是漏检不是长镜头；引用极值前应对照静帧确认。\n"
        "4. **黑镜场次 note 为空**：19 集里 63 场没有中文 note / nameEn，分片笔记的 note 列显示「—」。\n"
        "5. **静帧与视频**：本归档不含视频，无法直接验证镜头运动；静帧仅代表每个采样镜的某一帧。\n"
        "6. **`films/` 与 `black-mirror/` 的图片服务于镜头感 picks**（136 张唯一图），"
        "`auto-lapi/` 的 1500 张服务于拉片逐场表；两套图片不互相替代。",
        "## 六、复现方式\n\n"
        "```bash\n"
        "# 在本目录（_原始数据/FilmLike/）执行：\n"
        "python3 _生成脚本.py          # 重新生成 02/03/01 三个目录的全部笔记 + 本说明\n"
        "python3 _生成脚本.py --check  # 只校验 JSON 与图片完整性，不写文件\n"
        "```\n\n"
        "脚本只依赖 Python 3 标准库；先校验 JSON 数量、场镜数、图片存在性，"
        "任何一项不符会直接报错而不是生成错误笔记。\n\n"
        "生成产物：`02_FilmLike镜头感词典/`（总览 + 16 卡）、"
        "`03_FilmLike拉片时间线/`（总览 + 28 篇）、"
        "`01_拉片方法/02_FilmLike_镜头感与拉片时间线使用说明.md`。",
        "## 七、许可与版权\n\n"
        "- **代码**：FilmLike 仓库代码为 MIT License（见 `LICENSE`）。\n"
        "- **静帧**：全部为原片截图，**版权归原片方**；本归档仅用于个人学习、拉片研究与非商业参考，"
        "不得再分发、商用或用于发布类用途。\n"
        "- 若版权方要求，应删除对应静帧并仅保留 JSON 与时间码数据。",
        nav([
            "上级：`_原始数据/00_抓取清单与来源.md` ｜ 词典：[[00_FilmLike镜头感词典总览]] ｜ 拉片：[[00_FilmLike拉片目录总览]]",
            "方法：[[02_FilmLike_镜头感与拉片时间线使用说明]]",
        ]),
    ]
    write_md(HERE / "_数据说明.md", blocks)


# ---------------------------------------------------------------- 入口

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="只校验不写文件")
    args = ap.parse_args()

    print("载入并校验数据 …")
    collections, picks, catalog, sequences, refs = load_all()
    print(f"  ✓ 16 类 / {len(picks['picks'])} picks / {len(catalog['films'])} 部剧 / "
          f"{sum(len(f['scenes']) for f in catalog['films'])} 场 / "
          f"{sum(f['shotTotal'] for f in catalog['films'])} 采样镜 / {len(refs)} 张引用图片")

    if args.check:
        print("校验通过，未写文件。")
        return

    print("生成 02_FilmLike镜头感词典 …")
    gen_dictionary(collections, picks)
    print("生成 03_FilmLike拉片时间线 …")
    _, g = gen_timeline(catalog)
    print("生成 01_拉片方法 使用说明 …")
    gen_method(catalog, collections, picks, g)
    print("生成 _数据说明.md …")
    gen_datadoc(catalog, collections, picks, sequences, refs)

    n_notes = len(list(DICT_DIR.glob("*.md"))) + len(list(TL_DIR.glob("*.md"))) + 1
    print(f"\n完成：笔记 {n_notes} 篇（02 词典 17 + 03 时间线 29 + 01 方法 1），"
          f"归档图片 {len(refs)} 张，另含 _数据说明.md。")


if __name__ == "__main__":
    main()
