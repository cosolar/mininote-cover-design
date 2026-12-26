# 字体安装说明（Agent Skills）

本技能**所有文字统一使用文渊圆体（文源圆体）Bold** `WenYuanRoundedSC-Bold.ttf`（WenYuan Rounded SC，中西文全覆盖，SIL OFL 1.1 免费商用）。字体文件**不随仓库分发**，首次使用请按下面步骤安装一次。

## 1. 获取并安装字体

官方来源：[takushun-wu/WenYuanFonts](https://github.com/takushun-wu/WenYuanFonts)（v1.000 起「文源圆体」更名为「文渊圆体」）。

下载 `ttf/WenYuanRoundedSC-Bold.ttf`（约 18 MB）与授权文件 `LICENSE.md`，放进技能的 `assets/fonts/` 目录，保持文件名一致。

**macOS / Linux / Git Bash**

```bash
SKILL_DIR="$HOME/.workbuddy/skills/mininote-cover-design"   # 改为你的技能安装目录
curl -fL -o "$SKILL_DIR/assets/fonts/WenYuanRoundedSC-Bold.ttf" \
  "https://cdn.jsdelivr.net/gh/takushun-wu/WenYuanFonts@main/ttf/WenYuanRoundedSC-Bold.ttf"
curl -fL -o "$SKILL_DIR/assets/fonts/OFL-WenYuanRounded.txt" \
  "https://cdn.jsdelivr.net/gh/takushun-wu/WenYuanFonts@main/LICENSE.md"
```

**Windows PowerShell**

```powershell
$skillDir = "$env:USERPROFILE\.workbuddy\skills\mininote-cover-design"
Invoke-WebRequest -Uri "https://cdn.jsdelivr.net/gh/takushun-wu/WenYuanFonts@main/ttf/WenYuanRoundedSC-Bold.ttf" -OutFile "$skillDir\assets\fonts\WenYuanRoundedSC-Bold.ttf"
Invoke-WebRequest -Uri "https://cdn.jsdelivr.net/gh/takushun-wu/WenYuanFonts@main/LICENSE.md" -OutFile "$skillDir\assets\fonts\OFL-WenYuanRounded.txt"
```

也可以手动从官方仓库 `ttf/` 目录下载后放入 `assets/fonts/`；或放在任意目录，运行时用 `--font-dir` 指定。

## 2. 安装后的目录结构

```text
assets/fonts/
├── README.md                  # 本安装说明
├── WenYuanRoundedSC-Bold.ttf  # 需自行安装（被 .gitignore 忽略）
└── OFL-WenYuanRounded.txt     # SIL OFL 1.1 授权文件
```

## 3. 验证安装

```bash
python scripts/build_cover.py --config examples/skill-poster.json --out out/poster.webp
```

输出 `OK ... (2560x1440 无损 WebP)`，且没有 `WARN: 未找到 WenYuanRoundedSC-Bold.ttf` 告警，即表示字体已正确安装。未安装时脚本会短暂使用系统 YouYuan / Microsoft YaHei 占位渲染，字形与设计规范不一致。

## 4. 给 Agent 的安装提示

用户可直接对 Agent 说：「帮我安装 `mininote-cover-design` 技能，并按 `assets/fonts/README.md` 装好文渊圆体字体」。

Agent 安装本技能（例如 `git clone` 到 `~/.workbuddy/skills/mininote-cover-design`）后，应先检查 `assets/fonts/WenYuanRoundedSC-Bold.ttf` 是否存在；若不存在，按上面第 1 步下载安装，再开始生成封面。**不要把字体二进制文件提交到本仓库**（`.gitignore` 已忽略 `*.ttf` / `*.otf`）。

## 5. 授权说明

字体采用 [SIL Open Font License 1.1](https://github.com/takushun-wu/WenYuanFonts/blob/main/LICENSE.md)，可免费用于个人与商业项目；仓库的代码、HTML 模板与文档采用 MIT License，见根目录 `LICENSE`。生成的封面图片归你所有，字形使用仍遵循 SIL OFL 1.1 条款。
