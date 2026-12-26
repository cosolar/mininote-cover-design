---
name: mininote-cover-design
description: 制作高饱和科技风的知识库、教程、文章封面，内置 9 套主题色（默认薄荷青绿），输出 2560×1440 无损 WebP（16:9）。当用户提供文章标题、知识库标题或教程主题并要求生成/设计封面、头图、知识库封面时使用；也用于迭代替换主题色、文案、图标与标题排版。
---

# MiniNote 科技风封面

把任意文章、教程或知识库主题设计成统一的「薄荷青绿科技风」封面，并交付单张无损 WebP。内置 9 套主题色模板（三组共九款），**用户未指定主题色时始终使用默认 `teal`（薄荷青绿）**。

> 字体：**所有文字统一使用文渊圆体（文源圆体）`WenYuanRoundedSC-Bold.ttf`**（WenYuan Rounded SC Bold，SIL OFL 1.1，中西文全覆盖）。字体文件不随仓库分发，首次使用请按 `assets/fonts/README.md` 安装；若 `assets/fonts/WenYuanRoundedSC-Bold.ttf` 已存在则无需重复安装。

## 固定视觉规范

- 主题色：默认 `teal`（薄荷青绿）；可选 `ocean`（海洋蓝）、`violet`（星云紫）、`sunset`（落日橙）、`forest`（森林绿）、`rose`（玫瑰粉）、`midnight`（暗夜黑金）、`lemon`（柠檬金黄）、`crimson`（赤霞红）。只有用户明确要求换色时才覆盖默认 `teal`。
- 画布：设计稿 1600×900（16:9），按 1.6x 渲染输出 **2560×1440**，最终输出**无损 WebP**（`lossless=True, quality=100, method=6`），保证文字与线条边缘清晰；体积通常 1–3 MB。
- 背景：高饱和主题色渐变 + 四周深色晕染 + 中心柔白光晕 + 细网格与电路线；禁止改成浅淡粉彩。
- 顶部：固定科技装饰带（芯片、节点图、胶囊标签、数据库、齿轮、`01 / 10`、`</>`、`{ }`、`0101`）。
- 中央：小眉标（kicker）、6 个关键词标签、超大主标题、副标题；全部水平居中，主标题视觉中心落在画布中部。
- 两侧：左上、左下、右上、右下共 4 张圆角知识卡，每张包含双色圆角图标徽章 + 文渊圆体大字标签。
- 底部：5–6 张章节步骤卡，卡间有箭头，图标与文字都使用文渊圆体与大字号。
- 字体：
  - 全部文字（中英文主标题、标签、副标题、卡片、徽章、小标签、顶部科技符号）：文渊圆体 `WenYuan Rounded SC Bold`（`WenYuanRoundedSC-Bold.ttf`，SIL OFL 1.1，中西文均覆盖），缺失字符回退 YouYuan / Microsoft YaHei
- 图标：双色线性圆角徽章，主色为青绿/蓝绿/叶绿，点缀琥珀橙、珊瑚红；相邻卡片不要同色。
- 不要添加底部说明行（如「27 章正文 + …」）、页脚、页码或「参考资料」章节。

## 工作流程

### 1. 拆解输入

用户可能只给一个标题，也可能给出副标题、章节、标签。缺失的语义信息由你根据主题补全：

| 字段 | 要求 |
|---|---|
| `theme` | 可选。封面主题色，默认 `teal`；可选 `ocean` / `violet` / `sunset` / `forest` / `rose` / `midnight` / `lemon` / `crimson`。用户没提就不写或写 `teal` |
| `title_en` | 可选。产品名/英文主题，尽量 ≤12 字符；纯中文标题可省略 |
| `title_cn` | 中文主标题，优先 6–10 个汉字；过长时脚本会自动缩小或分两行 |
| `kicker` | 英文主题 + `·` + 中文体裁，如 `RAG IN PRACTICE · 实战教程` |
| `subtitle` | 一句话说明价值或范围，12–20 字 |
| `tags` | 恰好 6 个关键词，2–5 字；样式按 `hot / plain / mint / hot / plain / mint` 交替 |
| `nodes` | 恰好 4 个侧卡：左上、左下、右上、右下各一个，4–5 字 |
| `pills` | 5–6 个底部章节卡，按学习路径或架构层次排序，4–5 字 |
| `badges` | 可选。左右圆形徽章，各 2 行短英文，如 `["AGENT","OTTO"]` |
| `micro_tags` | 可选。左右虚线小标签，如 `WORKFLOW · MEMORY` |
| `tech_labels` | 可选。顶部 4 个短标签，顺序：芯片、左侧节点、右侧节点、存储；AI 主题默认 `LLM / AGENT / MCP / OTTO`，其他主题请替换 |

语义原则：`nodes` 概括四个核心看点，`pills` 概括全文/全书的六个阶段；标签中至少两个使用 `hot` 样式形成节奏，总数不要超过 6。

### 2. 选择主题色、图标与配色

- **封面主题色**（`theme`）：默认 `teal` 薄荷青绿，整套背景、文字、卡片、标签、顶部符号都会联动切换，不是只换背景。
- **卡片图标配色**（`nodes[].theme` / `pills[].theme`）：可选 `teal`、`blue`、`green`、`aqua`、`amber`、`coral`、`sea`、`leaf`，已针对每个封面主题做联动适配。

可用图标 `icon`：

`team` 团队、`memory` 记忆库/数据、`graph` 节点图、`api` 接口、`compass` 全局观、`play` 上手、`sliders` 调优、`blocks` 模块、`chip` 内核、`code` 源码、`book` 文档、`layers` 分层、`shield` 安全、`flow` 流程、`spark` 灵感、`target` 目标、`rocket` 发布、`terminal` 终端。

可用配色 `theme`：`teal`、`blue`、`green`、`aqua`、`amber`、`coral`、`sea`、`leaf`。

推荐默认：侧卡 `teal / blue / green / aqua`；底部 `amber / teal / coral / aqua / sea / leaf`。图标要贴合语义，例如团队用 `team`、数据库用 `memory`、架构用 `graph`、安全用 `shield`。

主题色速查：

| `theme` | 中文名 | 适用气质 |
|---|---|---|
| `teal` | 薄荷青绿（默认） | 通用科技、知识库标准色 |
| `ocean` | 海洋蓝 | 数据、云原生、基础设施 |
| `violet` | 星云紫 | AI、模型、前沿技术 |
| `sunset` | 落日橙 | 发布、增长、运营复盘 |
| `forest` | 森林绿 | 工程实践、效率、生态 |
| `rose` | 玫瑰粉 | 产品、设计、创意教程 |
| `midnight` | 暗夜黑金 | 深空、安全、硬核技术、夜间主题 |
| `lemon` | 柠檬金黄 | 效率、财务、运营增长、活力主题 |
| `crimson` | 赤霞红 | 热点观察、复盘、品牌、消费主题 |

### 3. 写配置并渲染

把配置写成 UTF-8 JSON，完整字段说明见 `docs/configuration.md`，示例见 `examples/`。最小示例：

```json
{
  "kicker": "MININOTE COVER DESIGN · AGENT SKILL",
  "title_en": "MiniNote",
  "title_cn": "封面设计技能",
  "subtitle": "薄荷青绿科技风 · 一键生成 2K 封面",
  "tags": [
    {"text": "薄荷青绿", "style": "hot"},
    {"text": "科技感", "style": "plain"},
    {"text": "无损 WebP", "style": "mint"},
    {"text": "2560×1440", "style": "hot"},
    {"text": "标题居中", "style": "plain"},
    {"text": "可定制", "style": "mint"}
  ],
  "nodes": [
    {"label": "六大标签", "icon": "spark", "theme": "teal"},
    {"label": "双色图标", "icon": "blocks", "theme": "blue"},
    {"label": "章节步骤", "icon": "flow", "theme": "green"},
    {"label": "无损出图", "icon": "rocket", "theme": "aqua"}
  ],
  "badges": {"left": ["AGENT", "SKILL"], "right": ["2K", "WEBP"]},
  "micro_tags": {"left": "HTML · CSS · PYTHON", "right": "ONE PROMPT · ONE COVER"},
  "pills": [
    {"label": "提供主题", "icon": "book", "theme": "amber"},
    {"label": "生成配置", "icon": "sliders", "theme": "teal"},
    {"label": "渲染校验", "icon": "target", "theme": "coral"},
    {"label": "无损输出", "icon": "rocket", "theme": "aqua"},
    {"label": "自由替换", "icon": "blocks", "theme": "sea"},
    {"label": "直接发布", "icon": "spark", "theme": "leaf"}
  ],
  "tech_labels": ["HTML", "CSS", "SKILL", "WEBP"]
}
```

运行脚本（Windows 使用 PowerShell，路径加引号）：

```powershell
python "<skill_dir>\scripts\build_cover.py" --config "<config.json>" --out "<output.webp>"
```

也可以显式指定字体目录或主题色（`--theme` 优先级高于 JSON 里的 `theme`）：

```powershell
python "<skill_dir>\scripts\build_cover.py" --config "<config.json>" --out "<output.webp>" --theme ocean --font-dir "<fonts_dir>"
```

脚本自动定位 Chrome/Edge，在临时目录渲染，只保留最终 WebP。若找不到浏览器，设置环境变量 `CHROME_PATH`。依赖 Python 3.9+ 与 Pillow。

### 4. 质量检查

渲染后必须查看图片，至少检查：

1. 主标题居中、没有被两侧卡片遮挡；长中文标题是否自动分成两行。
2. 6 个标签不碰到左右卡片，卡片文字不换行、不溢出。
3. 周围文字均为文渊圆体、足够大且加粗；图标颜色有变化，但整体与当前主题协调。
4. 没有残留模板占位符（`__…__`），没有底部说明行、页脚或页码。
5. 输出尺寸为 2560×1440（16:9），格式为无损 WebP。

不满足时优先缩短标题/标签、减少字数或调整 `title_en`；不要反复缩小字号到看不清。

### 5. 交付

最终只交付 WebP 图片本身，并附一句简短说明。除非用户明确要求，不要上传到任何内容平台。

## 常见调整

- **标题太长**：优先缩短 `title_cn` 到 10 字以内；`title_en` 超过 12 字符时脚本会自动降字号，但建议精简。
- **用户要求换主题色**：在 JSON 里加 `"theme": "ocean"` 等，或命令行传 `--theme ocean`；用户没指定就保持默认 `teal`，不要主动换色。九款可选：`teal`、`ocean`、`violet`、`sunset`、`forest`、`rose`、`midnight`、`lemon`、`crimson`。
- **纯中文标题**：省略 `title_en`，脚本自动启用单行/双行居中布局。
- **非 AI 主题**：务必替换 `tech_labels`、`badges`、`micro_tags` 中的 AI 术语，避免出现 LLM/MCP/OTTO 等不相关词。
- **改风格但保留骨架**：只改 `assets/template.html` 中的颜色变量与图标 SVG；保持 1600×900、标题居中、字号与字体约定。
- **字体缺失**：脚本会列出缺失文件；按 `assets/fonts/README.md` 下载安装文渊圆体，或用 `--font-dir` 指向已准备好的字体目录。不要把字体文件提交回仓库。