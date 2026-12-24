# 配置说明

封面由一个 UTF-8 JSON 文件驱动。字段都可以省略，脚本会用默认值补齐；但为了让封面贴合主题，建议至少提供 `kicker`、`title_en`、`title_cn`、`subtitle`、`tags`、`nodes`、`pills`。

## 完整字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `theme` | `string` | 否 | 封面主题色；默认 `teal`（薄荷青绿），可选 `ocean`、`violet`、`sunset`、`forest`、`rose`、`midnight`、`lemon`、`crimson`。省略时使用默认青绿主题 |
| `kicker` | `string` | 否 | 标题上方的小眉标，建议格式：`英文主题 · 中文体裁` |
| `title_en` | `string` | 否 | 英文主标题；与 `title_cn` 至少提供一个。建议 ≤ 12 字符 |
| `title_cn` | `string` | 否 | 中文主标题；建议 6–10 个汉字，过长会自动缩小或分两行 |
| `subtitle` | `string` | 否 | 一句话价值说明，建议 12–20 字 |
| `tags` | `array<object\|string>` | 否 | 关键词标签，最多显示 6 个。对象格式：`{"text": "关键词", "style": "hot"}`；`style` 可选 `hot`、`plain`、`mint`，未指定时按 `hot / plain / mint` 交替 |
| `nodes` | `array<object>` | 否 | 两侧 4 张知识卡，顺序固定为：左上、左下、右上、右下；不足 4 个会用默认卡补齐 |
| `nodes[].label` | `string` | 否 | 卡片文案，建议 4–5 字 |
| `nodes[].icon` | `string` | 否 | 图标名，见下方图标表 |
| `nodes[].theme` | `string` | 否 | 配色主题，见下方配色表；默认 `teal / blue / green / aqua` |
| `pills` | `array<object>` | 否 | 底部章节步骤卡，建议 5–6 个，按阅读/学习顺序排列 |
| `pills[].label` | `string` | 否 | 步骤文案，建议 4–5 字 |
| `pills[].icon` | `string` | 否 | 图标名 |
| `pills[].theme` | `string` | 否 | 配色主题；默认 `amber / teal / coral / aqua / sea / leaf` |
| `badges.left` | `string \| string[]` | 否 | 左侧圆形徽章，1–2 行短英文，如 `["AGENT", "SKILL"]` |
| `badges.right` | `string \| string[]` | 否 | 右侧圆形徽章，如 `["2K", "WEBP"]` |
| `micro_tags.left` | `string` | 否 | 左侧虚线小标签，如 `HTML · CSS · PYTHON` |
| `micro_tags.right` | `string` | 否 | 右侧虚线小标签，如 `ONE PROMPT · ONE COVER` |
| `tech_labels` | `string[]` 或 `object` | 否 | 顶部装饰带的 4 个短标签；数组顺序为：芯片、左侧节点、右侧节点、存储 |

> 配置也可以包在 `{"cover": {...}}` 中，方便和其他元数据放在同一个文件里。

## 最小示例

```json
{
  "kicker": "RAG IN PRACTICE · 实战教程",
  "title_en": "RAG",
  "title_cn": "知识库实战指南",
  "subtitle": "从文档解析到检索增强生成",
  "tags": [
    {"text": "检索增强", "style": "hot"},
    {"text": "向量数据库", "style": "plain"},
    {"text": "文档解析", "style": "mint"},
    {"text": "混合检索", "style": "hot"},
    {"text": "重排序", "style": "plain"},
    {"text": "效果评估", "style": "mint"}
  ],
  "nodes": [
    {"label": "数据接入", "icon": "book", "theme": "teal"},
    {"label": "向量检索", "icon": "memory", "theme": "blue"},
    {"label": "检索链路", "icon": "flow", "theme": "green"},
    {"label": "生成融合", "icon": "spark", "theme": "aqua"}
  ],
  "badges": {"left": ["RAG", "PIPE"], "right": ["TOP", "K"]},
  "micro_tags": {"left": "PARSE · EMBED", "right": "SEARCH · RERANK"},
  "pills": [
    {"label": "全局观", "icon": "compass", "theme": "amber"},
    {"label": "快速上手", "icon": "play", "theme": "teal"},
    {"label": "数据处理", "icon": "sliders", "theme": "coral"},
    {"label": "检索增强", "icon": "blocks", "theme": "aqua"},
    {"label": "原理剖析", "icon": "chip", "theme": "sea"},
    {"label": "实战优化", "icon": "code", "theme": "leaf"}
  ],
  "tech_labels": ["DOC", "LLM", "RAG", "DB"]
}
```

## 封面主题色

`theme` 控制整套封面的背景渐变、文字颜色、标签、卡片边框、顶部科技符号与装饰件；侧卡/步骤卡的图标色会随主题自动联动。**优先级：`--theme` 命令行参数 > JSON 中的 `theme` > 默认 `teal`。**

| `theme` | 中文名 | 背景气质 | 适合主题 |
|---|---|---|---|
| `teal` | 薄荷青绿（默认） | 高饱和薄荷青绿 + 中心白光 | 通用科技、知识库、标准模板 |
| `ocean` | 海洋蓝 | 高饱和天蓝/海蓝 + 冰川白光 | 数据、云原生、基础设施 |
| `violet` | 星云紫 | 电光紫/靛紫 + 淡紫光晕 | AI、模型、前沿技术 |
| `sunset` | 落日橙 | 珊瑚橙/落日红 + 暖白光晕 | 发布、增长、运营复盘 |
| `forest` | 森林绿 | 翡翠绿/青草绿 + 清新白光 | 工程实践、效率、生态 |
| `rose` | 玫瑰粉 | 高饱和玫红/樱花粉 + 柔粉光晕 | 产品、设计、创意教程 |
| `midnight` | 暗夜黑金 | 深蓝黑底 + 青蓝/靛紫光晕 + 金色点缀 | 深空、安全、硬核技术、夜间主题 |
| `lemon` | 柠檬金黄 | 高饱和柠檬黄 + 深棕文字 + 紫/青点缀 | 效率、财务、运营增长、活力主题 |
| `crimson` | 赤霞红 | 高饱和绯红 + 深红棕文字 + 青金点缀 | 热点观察、复盘、品牌、消费主题 |

切换方式：

```json
{"theme": "ocean", "title_en": "MiniNote", "title_cn": "封面设计技能"}
```

```bash
python scripts/build_cover.py --config examples/theme-gallery.json --theme violet --out out/violet.webp
```

> 注意区分：`theme` 是**整张封面的主题色**；下面 `nodes[].theme` / `pills[].theme` 是**单个图标卡的配色**，两者不是同一套字段。

## 可用图标

| `icon` | 语义 | `icon` | 语义 |
|---|---|---|---|
| `team` | 团队 / 协作 | `memory` | 记忆库 / 数据 |
| `graph` | 节点图 / 架构 | `api` | 接口 |
| `compass` | 全局观 / 定位 | `play` | 上手 / 启动 |
| `sliders` | 调优 / 参数 | `blocks` | 模块 / 组件 |
| `chip` | 内核 / 原理 | `code` | 源码 / 实战 |
| `book` | 文档 / 教程 | `layers` | 分层 / 上下文 |
| `shield` | 安全 / 限制 | `flow` | 流程 / 编排 |
| `spark` | 灵感 / 亮点 | `target` | 目标 / 基准 |
| `rocket` | 发布 / 增长 | `terminal` | 终端 / 命令行 |

图标采用双色线性圆角风格：主色来自 `theme`，点缀色为琥珀橙或珊瑚红。

## 卡片图标配色

用于 `nodes[].theme` 与 `pills[].theme`，决定单个图标徽章的主色、点缀色与浅底。每个封面主题都已内置对应的 8 组装色，切换 `theme` 时会自动适配。

| `theme` | 主色倾向 | 适合 |
|---|---|---|
| `teal` | 青绿 | 默认主视觉 |
| `blue` | 蓝青 | 数据、检索 |
| `green` | 叶绿 | 生态、增长 |
| `aqua` | 水蓝 | 工具、平台 |
| `amber` | 琥珀橙 | 第一步、重点提示 |
| `coral` | 珊瑚红 | 基准、告警、对比 |
| `sea` | 海蓝 | 流程、基础设施 |
| `leaf` | 草绿 | 实战、收尾 |

相邻卡片尽量不要使用相同主题，保持 `teal / blue / green / aqua` 或 `amber / teal / coral / aqua / sea / leaf` 的节奏。

## 命令行参数

```text
python scripts/build_cover.py --config <config.json> --out <cover.webp>
                              [--theme <teal|ocean|violet|sunset|forest|rose|midnight|lemon|crimson>]
                              [--font-dir <fonts_dir>]
                              [--html-out <debug.html>]
                              [--version]
```

| 参数 | 说明 |
|---|---|
| `--config` | 必填，JSON 配置文件路径 |
| `--out` | 输出 WebP 路径；默认与配置同目录的 `cover.webp` |
| `--theme` | 可选，覆盖配置里的封面主题色；不传时读取 JSON 的 `theme`，仍为空则使用默认 `teal` |
| `--font-dir` | 可选，字体目录；默认 `assets/fonts` |
| `--html-out` | 可选，保存渲染用 HTML，便于调试 |
| `--version` | 打印版本号 |

## 排版规则

- `title_en` 与 `title_cn` 同时存在时：英文字号范围 92–156px，中文字号范围 70–126px，按估算宽度自动缩放。
- 只有中文标题时：字号足够则单行；过长时按词或中点拆成两行居中显示。
- 只有英文标题时：字号范围 84–168px。
- 6 个标签保持单行不换行；标签过多会被截断到 6 个。
- 输出前会校验渲染尺寸必须为 2560×1440，否则直接报错。