<div align="center">

# MiniNote Cover Design

**给技术文章、知识库和教程的「薄荷青绿科技风」封面生成技能**

[![License: MIT](https://img.shields.io/badge/License-MIT-0b887e.svg)](LICENSE)
![Python](https://img.shields.io/badge/Python-3.9%2B-157f9d.svg)
![Output](https://img.shields.io/badge/Output-2560×1440%20Lossless%20WebP-0a8d70.svg)
![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-ffb23c.svg)

[中文](README.md) · [English](README.en.md)

<img src="assets/poster.webp" alt="MiniNote Cover Design 技能宣传海报" width="100%">

</div>

## 这是什么

**给一个标题，得到一张可以直接发布的 2560×1440 无损 WebP 封面。**

MiniNote Cover Design 把一套固定的「薄荷青绿科技风」视觉规范——高饱和青绿背景、顶部科技装饰带、居中超大标题、关键词标签、两侧知识卡、底部分章步骤卡——沉淀成可配置的 JSON 模板和无头浏览器渲染脚本。

它既可以作为 **Agent Skill** 交给 AI 自动完成「读文章 → 提炼文案 → 选图标配色 → 渲染 → 自检 → 交付」，也可以作为普通 **CLI 工具** 独立运行。

## 效果预览

![Kimi K3.2 Flash 文章封面示例](examples/kimi-k3.2-flash.webp)

> 示例配置：[`examples/kimi-k3.2-flash.json`](examples/kimi-k3.2-flash.json)

## 特性

- **统一的系列感**：所有封面共享同一套背景、网格、顶部科技符号、卡片与步骤条骨架，适合专栏、知识库、教程系列长期使用。
- **标题永远居中且足够大**：中英文混排自动计算字号；中文标题过长时自动拆成两行，避免缩小到看不清。
- **真正的无损输出**：设计稿 1600×900，按 1.6x 渲染为 **2560×1440**，使用 `lossless=True, quality=100, method=6` 编码 WebP，保证字体与线条边缘清晰。
- **JSON 驱动，改字不改版**：标题、标签、侧卡、章节步骤、徽章文案全部写在 JSON 配置里，无需改 HTML。
- **18 个双色图标 × 8 套配色**：图标为圆角线性风格，主色青绿/蓝绿/叶绿，点缀琥珀橙或珊瑚红，相邻卡片自动错色。
- **自动质量校验**：渲染后校验输出尺寸必须为 2560×1440；内置示例配置可直接复现。
- **Agent Skill 友好**：根目录提供完整的 [`SKILL.md`](SKILL.md)，任何支持 Skill 的 Agent 都能按同一套流程工作。

## 快速开始

### 1. 环境要求

- Python 3.9+
- Pillow（`pip install -r requirements.txt`）
- 本机已安装 Chrome / Edge / Chromium

### 2. 克隆仓库

```bash
git clone https://github.com/cosolar/mininote-cover-design.git
cd mininote-cover-design
pip install -r requirements.txt
```

### 3. 准备字体

由于字体版权原因，仓库**不内置**以下两款字体：

| 文件名 | 字体 | 获取方式 |
|---|---|---|
| `FZCuYuan-M03S.otf` | 方正粗圆简体 | 通过[方正字库官网](https://www.foundertype.com/)获取正式授权 |
| `FacetedSilkenDisplay.ttf` | Faceted Silken Display | [Mixfont 说明](https://www.mixfont.com/blog/what-it-takes-to-generate-a-chinese-font) / [猫啃网下载页](https://www.maoken.com/freefonts/63027.html)（作者声明可免费商用） |

把字体放进 `assets/fonts/`，保持文件名一致；也可以放在任意目录，运行时用 `--font-dir` 指定。JetBrains Mono Bold 已随仓库内置（SIL OFL 1.1）。

详细授权说明见 [`assets/fonts/README.md`](assets/fonts/README.md)。

### 4. 生成一张封面

```bash
python scripts/build_cover.py \
  --config examples/kimi-k3.2-flash.json \
  --out out/kimi-k3.2-flash.webp
```

指定字体目录：

```bash
python scripts/build_cover.py \
  --config examples/skill-poster.json \
  --out out/poster.webp \
  --font-dir /path/to/fonts
```

Windows PowerShell 下建议给路径加引号：

```powershell
python ".\scripts\build_cover.py" --config ".\examples\skill-poster.json" --out ".\out\poster.webp"
```

脚本会自动查找 Chrome / Edge；如果找不到，设置环境变量 `CHROME_PATH` 指向浏览器可执行文件。

成功后会输出：

```text
OK .../out/kimi-k3.2-flash.webp (1.66 MB, 2560x1440 无损 WebP)
```

## 配置说明

一个完整的配置示例：

```json
{
  "kicker": "KIMI K3.2 FLASH · 模型解读",
  "title_en": "Kimi K3.2",
  "title_cn": "首款 Flash 模型",
  "subtitle": "1M 上下文，2 元 / 百万 token",
  "tags": [
    {"text": "1M 上下文", "style": "hot"},
    {"text": "2 元输入", "style": "plain"},
    {"text": "缓存 2%", "style": "mint"},
    {"text": "Agentic", "style": "hot"},
    {"text": "多模态", "style": "plain"},
    {"text": "Pro 分工", "style": "mint"}
  ],
  "nodes": [
    {"label": "百万上下文", "icon": "layers", "theme": "teal"},
    {"label": "缓存超低价", "icon": "memory", "theme": "blue"},
    {"label": "高频执行者", "icon": "rocket", "theme": "green"},
    {"label": "多模态输入", "icon": "spark", "theme": "aqua"}
  ],
  "badges": {"left": ["KIMI", "FLASH"], "right": ["1M", "CTX"]},
  "micro_tags": {"left": "2 元 / 百万 TOKEN", "right": "CACHE · 0.04"},
  "pills": [
    {"label": "模型定位", "icon": "compass", "theme": "amber"},
    {"label": "家族演进", "icon": "layers", "theme": "teal"},
    {"label": "基准成绩", "icon": "target", "theme": "coral"},
    {"label": "定价与缓存", "icon": "memory", "theme": "aqua"},
    {"label": "日常场景", "icon": "blocks", "theme": "sea"},
    {"label": "限制与选型", "icon": "shield", "theme": "leaf"}
  ],
  "tech_labels": ["KIMI", "1M CTX", "AGENT", "CACHE"]
}
```

| 字段 | 作用 | 建议 |
|---|---|---|
| `kicker` | 标题上方眉标 | `英文主题 · 中文体裁` |
| `title_en` | 英文主标题 | ≤ 12 字符 |
| `title_cn` | 中文主标题 | 6–10 字 |
| `subtitle` | 一句话价值说明 | 12–20 字 |
| `tags` | 标题上方关键词标签 | 恰好 6 个，2–5 字 |
| `nodes` | 两侧 4 张知识卡 | 4–5 字，顺序：左上/左下/右上/右下 |
| `badges` | 左右圆形徽章 | 各 2 行短英文 |
| `micro_tags` | 左右虚线小标签 | 短英文或数字 |
| `pills` | 底部 5–6 张步骤卡 | 4–5 字，按阅读顺序排列 |
| `tech_labels` | 顶部 4 个科技标签 | 芯片、节点、接口、存储 |

完整字段、图标库和配色表见 [`docs/configuration.md`](docs/configuration.md)。

### 可用图标

`team` · `memory` · `graph` · `api` · `compass` · `play` · `sliders` · `blocks` · `chip` · `code` · `book` · `layers` · `shield` · `flow` · `spark` · `target` · `rocket` · `terminal`

### 可用配色

`teal` · `blue` · `green` · `aqua` · `amber` · `coral` · `sea` · `leaf`

## 作为 Agent Skill 使用

仓库根目录的 [`SKILL.md`](SKILL.md) 就是一份完整的 Agent Skill 说明。安装方式二选一：

**用户级安装**

```bash
git clone https://github.com/cosolar/mininote-cover-design.git \
  ~/.agents/skills/mininote-cover-design
```

Windows 对应目录：`C:\Users\<你的用户名>\.agents\skills\mininote-cover-design`。

**项目级安装**

```bash
git clone https://github.com/cosolar/mininote-cover-design.git \
  .user_skills/mininote-cover-design
```

安装后把字体放进技能的 `assets/fonts/` 目录，即可直接对 Agent 说：

> 用 `mininote-cover-design` 给这篇文章配一张封面，标题突出「……」，标题用「……」作为主标题。

Agent 会读取 `SKILL.md`，提炼标题、标签、四张侧卡和六个章节步骤，生成 JSON 配置，调用 `scripts/build_cover.py` 渲染，检查成图后交付 WebP。

## 设计规范

- 画布：1600×900 设计稿，1.6x 渲染为 2560×1440。
- 背景：高饱和薄荷青绿渐变 + 深青绿四周晕染 + 中心柔白光晕 + 42px 网格与电路线。
- 顶部：芯片、节点图、4 个 JetBrains Mono 胶囊标签、数据库、齿轮，以及 `01 / 10`、`</>`、`{ }`、`0101`。
- 中央：kicker → 6 个标签 → 超大主标题 → 副标题，全部水平居中。
- 两侧：4 张圆角知识卡，双色图标徽章 + 方正粗圆大字。
- 底部：5–6 张章节步骤卡，卡间用箭头连接。
- 不加底部说明行、页脚、页码或「参考资料」章节。

完整版式坐标、色值、字号与质量检查清单见 [`docs/design-spec.md`](docs/design-spec.md)。

## 项目结构

```text
mininote-cover-design/
├── .github/workflows/ci.yml   # 语法、配置与示例产物校验
├── SKILL.md                   # Agent Skill 工作流说明
├── LICENSE                    # MIT（代码与模板）
├── README.md                  # 中文说明
├── README.en.md               # English README
├── CONTRIBUTING.md            # 贡献指南
├── requirements.txt           # Python 依赖
├── assets/
│   ├── poster.webp            # 技能宣传海报
│   ├── template.html          # 1600×900 封面模板
│   └── fonts/
│       ├── README.md          # 字体获取与授权说明
│       ├── JetBrainsMono-Bold.ttf
│       └── JetBrainsMono-OFL.txt
├── docs/
│   ├── configuration.md       # 配置字段、图标与配色
│   └── design-spec.md         # 视觉规范与质量检查
├── examples/
│   ├── skill-poster.json
│   ├── kimi-k3.2-flash.json
│   └── kimi-k3.2-flash.webp
└── scripts/
    └── build_cover.py         # 渲染与导出脚本
```

## 常见问题

**提示「找不到 Chrome/Edge」怎么办？**

安装 Chrome 或 Edge，或者设置环境变量 `CHROME_PATH`：

```powershell
$env:CHROME_PATH = "C:\Program Files\Google\Chrome\Application\chrome.exe"
```

**提示缺少字体怎么办？**

脚本会列出缺少的字体文件。按 [`assets/fonts/README.md`](assets/fonts/README.md) 准备字体，或者用 `--font-dir` 指向已有字体目录。

**标题太长怎么办？**

优先精简 `title_cn` 到 10 字以内；也可以拆成 `title_en` + `title_cn`，让中文标题控制在 6–10 字。不要靠反复缩小字号解决。

**输出文件为什么有 1–3 MB？**

因为使用无损 WebP（VP8L）保留文字和线条边缘，体积大于有损压缩是正常现象。

**可以换背景色或改布局吗？**

可以。颜色变量、卡片坐标和图标 SVG 都在 `assets/template.html` 里。建议保留 1600×900 画布、标题居中和无损输出约定。

## 参与贡献

欢迎提交 Issue 和 Pull Request。提交前请阅读 [`CONTRIBUTING.md`](CONTRIBUTING.md)，并注意：

- 不要提交 `FZCuYuan-M03S.otf`、`FacetedSilkenDisplay.ttf` 等非 MIT 授权的字体文件；
- 改动模板后至少渲染一张示例封面并自查 [`docs/design-spec.md`](docs/design-spec.md) 中的质量清单；
- 新增图标或配色时同步更新 `docs/configuration.md`。

## 许可证与字体授权

- 本仓库的**代码、HTML 模板与文档**采用 [MIT License](LICENSE)。
- `assets/fonts/JetBrainsMono-Bold.ttf` 采用 [SIL Open Font License 1.1](assets/fonts/JetBrainsMono-OFL.txt)。
- **方正粗圆简体**为商业字体，不随仓库分发，请通过方正字库官方渠道获取授权。
- **Faceted Silken Display** 由 Mixfont 发布，作者声明可免费用于个人与商业项目，但不得用于 AI 训练或开发同类竞争性服务；具体以原作者条款为准。
- 使用本工具生成的封面图片归你所有，但图片中使用的字形仍受对应字体授权约束；商业发布前请确认字体授权范围。

## 致谢

- [Mixfont](https://www.mixfont.com/) — Faceted Silken Display
- [JetBrains Mono](https://github.com/JetBrains/JetBrainsMono) — 顶部科技符号字体
- [方正字库](https://www.foundertype.com/) — 方正粗圆简体

</div>