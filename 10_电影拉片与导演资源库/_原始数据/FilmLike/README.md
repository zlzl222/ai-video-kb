<p align="center">
  <a href="https://galloway0303.github.io/filmlike/">
    <img src="docs/showcase/still-01.jpg" width="260" alt="FilmLike" />
    <img src="docs/showcase/still-02.jpg" width="260" alt="FilmLike" />
    <img src="docs/showcase/still-03.jpg" width="260" alt="FilmLike" />
  </a>
</p>

<h1 align="center">FilmLike</h1>

<p align="center"><b>在线练电影镜头语言</b> · 镜头感浏览 · 拉片时间线</p>

<p align="center">
  <a href="https://galloway0303.github.io/filmlike/"><strong>👉 直接打开网站使用</strong></a>
</p>

<p align="center">
  不用装环境 · 点开就能刷 · 手机也能用
</p>

---

## 先看它干什么

| 你想练的 | 网站上怎么用 |
|----------|----------------|
| **构图眼睛** | 进 **「镜头感」**：贴脸 / 过肩 / 远景 / 剪影… 跨电影只看同一类画面 |
| **切镜节奏** | 进 **「拉片」**：选电影 → 选一场戏（有剧情名）→ 按时间看这一场镜头 |

不是片单、不是评分站、不是代码 demo 页——就是一个**网页产品**：画面为主，说明很短。

---

## 两种模式（网页里就这两个）

### 镜头感

跨电影按**感觉**逛静帧。点「贴脸」就只出现贴脸；每张下面写**为什么算这一类**。

<p align="center">
  <img src="docs/showcase/still-04.jpg" width="200" />
  <img src="docs/showcase/still-05.jpg" width="200" />
  <img src="docs/showcase/still-06.jpg" width="200" />
</p>

### 拉片

三步：

1. 选一部电影 / 黑镜一集  
2. 选**一场戏**（如：默里秀·高潮、三位一体、审讯室）  
3. 顺着镜头时间线往下看  

<p align="center">
  <img src="docs/showcase/still-07.jpg" width="200" />
  <img src="docs/showcase/still-08.jpg" width="200" />
  <img src="docs/showcase/still-09.jpg" width="200" />
</p>

---

## 为什么值得开源看一眼

1. **按镜头语言，不按片名墙** — 训练「同一类构图」的识别  
2. **拉片有剧情场次名** — 不是几千条「场次 237」  
3. **静帧真、界面少** — 深色、大图、少按钮，适合手机刷  

---

## 在线地址

**https://galloway0303.github.io/filmlike/**

（若首页还在部署，等 1～2 分钟刷新。）

---

## 片源与数据说明

- 网站上的静帧用于**学习 / 美学展示**，版权归原片方  
- 开源包为**可在线浏览的抽样数据**（每场代表性镜头），保证加载速度  
- **不包含**任何整片视频文件  

---

## 开发者（可选）

想改界面或自己部署：

```bash
npm install
npm start                 # 本地预览
npm run build:pages       # 构建 GitHub Pages
npm run deploy:pages      # 推到 gh-pages 分支
```

代码 MIT，见 [LICENSE](LICENSE)。

---

<p align="center">
  <a href="https://galloway0303.github.io/filmlike/">打开 FilmLike →</a>
</p>
