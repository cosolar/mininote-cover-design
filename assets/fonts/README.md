# 字体说明

封面默认使用以下三款字体。为避免侵犯字体版权，**仓库不内置方正粗圆和 Faceted Silken Display 的字体文件**，请按需自行获取并放到本目录。

| 文件名 | 字体 | 用途 | 获取方式 / 授权 |
|---|---|---|---|
| `FZCuYuan-M03S.otf` | 方正粗圆简体 | 英文主标题、标签、副标题、卡片等全部周围文字 | 商业字体，请通过[方正字库官网](https://www.foundertype.com/)获取正式授权后使用，**不要将字体文件提交到本仓库** |
| `FacetedSilkenDisplay.ttf` | Faceted Silken Display | 中文主标题 | Mixfont 发布的 AI 中文字体，作者声明个人与企业均可免费商用。来源：[Mixfont 说明](https://www.mixfont.com/blog/what-it-takes-to-generate-a-chinese-font) / [猫啃网下载页](https://www.maoken.com/freefonts/63027.html)。不得用于 AI 训练或开发同类竞争性服务，其他条件以原作者条款为准 |
| `JetBrainsMono-Bold.ttf` | JetBrains Mono Bold | 顶部科技符号 | 已随仓库内置，遵循 SIL Open Font License 1.1，见 `JetBrainsMono-OFL.txt` |

## 放置位置

```
assets/fonts/
├── FZCuYuan-M03S.otf
├── FacetedSilkenDisplay.ttf
├── JetBrainsMono-Bold.ttf
└── JetBrainsMono-OFL.txt
```

文件名请保持一致。如果字体放在其他目录，可以在运行时指定：

```bash
python scripts/build_cover.py --config examples/skill-poster.json --out out/poster.webp --font-dir /path/to/fonts
```

## 为什么字体不直接开源？

代码和模板采用 MIT 许可证，但字体文件有各自独立的授权条款。方正粗圆是商业字体，不允许随仓库公开分发；Faceted Silken Display 虽可免费商用，但其条款也不等同于 MIT。仓库只保留下载说明，不放字体二进制文件。

## 生成图片的授权

你使用本工具生成的封面图片归你所有；但图片中使用的字形仍受对应字体授权约束。若用于商业发布，请确认你已取得方正粗圆的相应商用授权。