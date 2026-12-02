# IELTS 6.5–7.0 一站式交互自学平台

面向 **四年前通过六级、零雅思经验、计算机/软件开发与 AI 行业从业者** 打造的个人 1 年期英语与雅思自学工作台，目标达到 **IELTS 6.5–7.0（日常与职场无压力交流）**。

🌐 **在线访问地址（GitHub Pages）**：`https://luhao2000.github.io/ielts-learning-hub/`

---

## 核心功能

- **新手 3 分钟摸底 & 雅思初体验**：4 道真实微题（模拟听力填空 + 阅读 `TRUE / FALSE / NOT GIVEN` + 同义替换 + 职场口语），做完自动推荐起步级别。
- **全局三级难度分级（CEFR ↔ IELTS）**：
  - `L1 基础`（B1 · 5.0–5.5，第 1–3 个月）
  - `L2 进阶`（B2 · 6.0–6.5，第 4–8 个月）
  - `L3 冲刺`（C1 · 7.0+，第 9–12 个月）
- **每日学习流（双模式防断签）**：支持「标准 50 分钟版」与「加班保底 15 分钟版」一键切换。
- **英/美/澳发音实验室 & 影子跟读台**：
  - 支持全局英音/美音/澳音切换、调速、单句循环、**一键三步节奏跟读（0.8x 慢听 → 停顿跟读 → 1.0x 原速）**；
  - 接入 **Free Dictionary API** 实时查音标与真人 MP3 发音（支持一键存入个人词卡），并联动 **YouGlish / 剑桥词典**；
  - 内置浏览器录音自检对比与 **精听挖空听写实战**。
- **核心资料库**：
  - 26 组通用 + 软件开发 & AI 同义替换词卡，支持 **自测翻面模式（Active Recall）**、掌握度追踪与 **自定义添加个人生词/错题卡**；
  - 口语 Part 1/2/3 高分升级对比（含 1 分钟准备 + 2 分钟作答考场计时器）；
  - 写作 PEEL 万能结构 + 图表/书信高频句型；
  - **AI 考官批改 Prompt 生成器**（一键复制给任意 AI 按雅思官方 4 项标准估分改写）。
- **精选公开资源入口**：直链 British Council、BBC Learning English、YouGlish、Cambridge Dictionary、MIT OCW、Anthropic/DeepMind 工程博客、Software Engineering Daily 等免费公开资源。
- **浅色/深色主题 + 跨设备免费云同步**：
  - 点击右上角 **「☁️ 云同步」**，填入仅含 `gist` 权限的 GitHub Token，即可将所有进度、打卡和自建词卡自动同步到你自己的 **GitHub 私有（Secret）Gist**，换电脑或手机粘贴同一个 Token 自动识别并拉取（Token 仅存本机浏览器，不进代码仓库）；
  - 同时保留本地 `localStorage` 与手动 JSON 导出/导入备份。

---

## 本地预览与离线音频脚本（可选）

直接用浏览器打开 `index.html`，或本地起一个静态服务：

```bash
python3 -m http.server 8000
```

如需批量生成离线高质量神经语音（英/美/澳 `.mp3`）：

```bash
pip install edge-tts
python3 scripts/generate_tts.py "There is always a trade-off between accuracy and latency." --accent uk --out audio/sample.mp3
```
