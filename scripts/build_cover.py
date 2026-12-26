#!/usr/bin/env python3
"""Build a mint/teal tech knowledge-base cover and export it as WebP.

Usage:
    python build_cover.py --config cover.json --out cover.webp
    python build_cover.py --config cover.json --out cover.webp --font-dir ./my-fonts
"""

from __future__ import annotations

import argparse
import html
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from PIL import Image

__version__ = "1.3.0"

SKILL_ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = SKILL_ROOT / "assets" / "template.html"
FONT_DIR = SKILL_ROOT / "assets" / "fonts"

FONT_SPECS = {
    "WenYuanRoundedSC-Bold.ttf": "文渊圆体 WenYuan Rounded SC Bold（SIL OFL 1.1，中西文统一字体）",
}

ICONS = {
    "team": '<circle cx="23" cy="20" r="9"/><path d="M8 51c1-13 7-20 15-20s14 7 15 20"/><circle cx="45" cy="25" r="7.5" class="stroke2"/><path d="M40 51c.8-10 5-15 11-15s10.5 5 11.5 15" class="stroke2"/><path d="M48 6l2.3 5.4 5.7 1.6-5.7 2L48 21l-2.3-6-5.7-2 5.7-1.6z" class="fill2"/>',
    "memory": '<ellipse cx="29" cy="14" rx="19" ry="7"/><path d="M10 14v11c0 4 8.5 7 19 7 4 0 8-.5 11-1.5"/><path d="M10 29v11c0 4 8.5 7 19 7 2.5 0 5-.2 7-.6"/><path d="M10 44v6c0 4 6.5 6.5 15 7"/><path d="M49 33l2.4 6.1L57.5 41l-6.1 1.9L49 49l-2.4-6.1L40.5 41l6.1-1.9z" class="fill2"/><circle cx="50" cy="14" r="3.2" class="fill2"/>',
    "graph": '<rect x="5" y="8" width="18" height="15" rx="4.5"/><rect x="41" y="8" width="18" height="15" rx="4.5" class="stroke2"/><rect x="23" y="41" width="18" height="16" rx="4.5"/><path d="M23 15.5h18M14 23v10c0 5 4 8 9 8M50 23v10c0 5-4 8-9 8"/><circle cx="32" cy="15.5" r="3" class="fill2"/><path d="M26 49h12M32 46v6" class="stroke2"/>',
    "api": '<path d="M20 25V13h8v12M36 25V13h8v12"/><rect x="10" y="25" width="44" height="28" rx="9"/><path d="M23 39h18M32 30v18"/><circle cx="16" cy="30.5" r="2.2" class="fill2"/><circle cx="48" cy="47.5" r="2.2" class="fill2"/>',
    "compass": '<circle cx="32" cy="32" r="22"/><path d="M38.5 25.5L35 35l-9.5 3.5L29 29z" class="stroke2"/><circle cx="32" cy="32" r="3.2" class="knob"/><path d="M32 6v5M32 53v5M6 32h5M53 32h5"/>',
    "play": '<path d="M4 26h6M2 32h7M4 38h6" class="stroke2"/><circle cx="34" cy="32" r="20"/><path d="M29 22l17 10-17 10z" class="fill2"/>',
    "sliders": '<path d="M10 18h44M10 32h44M10 46h44"/><circle cx="22" cy="18" r="6" class="knob"/><circle cx="43" cy="32" r="6" class="knob"/><circle cx="28" cy="46" r="6" class="knob"/>',
    "blocks": '<rect x="8" y="10" width="18" height="18" rx="5"/><rect x="38" y="10" width="18" height="18" rx="5" class="stroke2"/><rect x="23" y="36" width="18" height="18" rx="5"/><path d="M27 19h11M17 28v6c0 4 3 7 7 7M47 28v6c0 4-3 7-7 7"/><circle cx="32" cy="45" r="3.3" class="knob"/>',
    "chip": '<rect x="16" y="16" width="32" height="32" rx="8"/><rect x="24" y="24" width="16" height="16" rx="4" class="stroke2"/><path d="M23 8v8M32 8v8M41 8v8M23 48v8M32 48v8M41 48v8M8 23h8M8 32h8M8 41h8M48 23h8M48 32h8M48 41h8"/><circle cx="32" cy="32" r="3.4" class="knob"/>',
    "code": '<path d="M22 17L8 32l14 15M42 17l14 15-14 15"/><path d="M36 11L28 53" class="stroke2"/><circle cx="52" cy="12" r="3.4" class="knob"/>',
    "book": '<path d="M32 16c-6-4-14-5-22-3v34c8-2 16-1 22 3 6-4 14-5 22-3V13c-8-2-16-1-22 3z"/><path d="M32 16v34"/><path d="M16 22c3-.5 6 0 9 1M16 30c3-.5 6 0 9 1" class="stroke2"/><path d="M48 10l2 4.5 4.5 2-4.5 2-2 4.5-2-4.5-4.5-2 4.5-2z" class="fill2"/>',
    "layers": '<path d="M32 8L8 21l24 13 24-13z"/><path d="M8 32l24 13 24-13" class="stroke2"/><path d="M8 43l24 13 24-13"/><path d="M32 27l8 4-8 4-8-4z" class="fill2"/>',
    "shield": '<path d="M32 6l20 7v16c0 12-8 21-20 27C20 50 12 41 12 29V13z"/><path d="M22 31l7 7 13-14" class="stroke2"/><circle cx="32" cy="27" r="3" class="knob"/>',
    "flow": '<rect x="6" y="24" width="16" height="16" rx="5"/><rect x="42" y="8" width="16" height="14" rx="4" class="stroke2"/><rect x="42" y="42" width="16" height="14" rx="4"/><path d="M22 32h8c4 0 6-2 6-6V15h6M30 32c4 0 6 2 6 6v8h6"/><circle cx="36" cy="32" r="3" class="knob"/>',
    "spark": '<path d="M32 7c-11 0-19 8-19 18 0 7 4 12 8 16 2 2 3 4 3 7h16c0-3 1-5 3-7 4-4 8-9 8-16 0-10-8-18-19-18z"/><path d="M24 48h16M26 54h12"/><path d="M32 18v12M26 24h12" class="stroke2"/>',
    "target": '<circle cx="32" cy="32" r="23"/><circle cx="32" cy="32" r="14" class="stroke2"/><circle cx="32" cy="32" r="4" class="knob"/><path d="M32 3v8M32 53v8M3 32h8M53 32h8"/>',
    "rocket": '<path d="M32 6c9 6 13 16 13 27l7 8-11-2c-3 6-6 10-9 13-3-3-6-7-9-13l-11 2 7-8C19 22 23 12 32 6z"/><circle cx="32" cy="25" r="5" class="stroke2"/><path d="M24 46c-4 3-5 8-4 13 5-2 8-6 9-10M40 46c4 3 5 8 4 13-5-2-8-6-9-10" class="stroke2"/>',
    "terminal": '<rect x="6" y="10" width="52" height="44" rx="9"/><path d="M19 27l9 7-9 7M34 41h12" class="stroke2"/><circle cx="14" cy="18" r="1.8" class="knob"/><circle cx="21" cy="18" r="1.8" class="knob"/><circle cx="28" cy="18" r="1.8" class="knob"/>',
}

ICON_THEMES = ["teal", "blue", "green", "aqua", "amber", "coral", "sea", "leaf"]
COVER_THEMES = ["teal", "ocean", "violet", "sunset", "forest", "rose", "midnight", "lemon", "crimson"]
DEFAULT_THEME = "teal"
NODE_THEMES = ["teal", "blue", "green", "aqua"]
PILL_THEMES = ["amber", "teal", "coral", "aqua", "sea", "leaf"]

DEFAULTS = {
    "kicker": "TECH GUIDE · 深度指南",
    "tags": ["核心知识", "实战指南", "快速上手", "进阶技巧", "原理剖析", "案例复盘"],
    "nodes": [
        {"label": "核心概念", "icon": "book", "theme": "teal"},
        {"label": "关键方法", "icon": "sliders", "theme": "blue"},
        {"label": "实践路径", "icon": "flow", "theme": "green"},
        {"label": "工具生态", "icon": "blocks", "theme": "aqua"},
    ],
    "pills": [
        {"label": "全局观", "icon": "compass", "theme": "amber"},
        {"label": "快速上手", "icon": "play", "theme": "teal"},
        {"label": "核心能力", "icon": "sliders", "theme": "coral"},
        {"label": "进阶实践", "icon": "blocks", "theme": "aqua"},
        {"label": "原理剖析", "icon": "chip", "theme": "sea"},
        {"label": "实战案例", "icon": "code", "theme": "leaf"},
    ],
}


def esc(value) -> str:
    return html.escape(str(value), quote=True)


def two_line(value, fallback: str = "") -> str:
    """Accept 'A\\nB', ['A','B'] or 'A / B' for circular badges."""
    if value is None:
        value = fallback
    if isinstance(value, (list, tuple)):
        lines = [esc(x) for x in value if str(x).strip()]
    else:
        raw = str(value)
        if "\n" in raw:
            lines = [esc(x.strip()) for x in raw.splitlines() if x.strip()]
        elif " / " in raw:
            lines = [esc(x.strip()) for x in raw.split(" / ", 1)]
        else:
            lines = [esc(raw)]
    return "<br>".join(lines)


def check_fonts(font_dir: Path) -> list[str]:
    """Return missing font names; fall back to Windows rounded fonts when available."""
    missing = [name for name in FONT_SPECS if not (font_dir / name).is_file()]
    if not missing:
        return []
    fallback = Path(r"C:\Windows\Fonts\SIMYOU.TTF")
    if sys.platform == "win32" and fallback.is_file():
        print(
            "WARN: 未找到 "
            + ", ".join(missing)
            + "；本次使用系统字体 YouYuan / Microsoft YaHei 占位渲染。"
            + "如需按设计规范渲染，请按 assets/fonts/README.md 安装字体到 "
            + str(font_dir)
            + " 或用 --font-dir 指定。",
            file=sys.stderr,
        )
        return missing
    lines = [f"缺少 {len(missing)} 个必需字体文件："]
    for name in missing:
        lines.append(f"  - {name}：{FONT_SPECS[name]}")
    lines.append(f"请将字体放入 {font_dir}，或通过 --font-dir 指定字体目录。")
    lines.append("字体获取与授权说明见 assets/fonts/README.md。")
    raise FileNotFoundError("\n".join(lines))


def find_chrome() -> str:
    candidates = [
        os.environ.get("CHROME_PATH"),
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
        shutil.which("google-chrome"),
        shutil.which("google-chrome-stable"),
        shutil.which("chromium"),
        shutil.which("chromium-browser"),
        shutil.which("microsoft-edge"),
    ]
    for item in candidates:
        if item and Path(item).exists():
            return item
    raise RuntimeError("找不到 Chrome/Edge。请设置环境变量 CHROME_PATH 指向浏览器可执行文件。")


def build_tags(tags) -> str:
    if not tags:
        return ""
    styles = ["hot", "", "mint", "hot", "", "mint"]
    items = []
    for idx, tag in enumerate(tags[:6]):
        if isinstance(tag, dict):
            text = str(tag.get("text", "")).strip()
            style = str(tag.get("style", styles[idx])).strip()
        else:
            text, style = str(tag).strip(), styles[idx]
        if not text:
            continue
        cls = "tag" + (f" {style}" if style in {"hot", "mint"} else "")
        items.append(f'<span class="{cls}"><i></i>{esc(text)}</span>')
    return f'<div class="tags">{"".join(items)}</div>' if items else ""


def text_units(value: str) -> float:
    """Approximate rendered width in em for mixed CJK/Latin text."""
    total = 0.0
    for ch in value:
        if ch == " ":
            total += 0.35
        elif ord(ch) > 0x2E7F:
            total += 1.05
        else:
            total += 0.68
    return max(total, 1.0)


def split_title_cn(value: str) -> tuple[str, str]:
    """Split a long Chinese title into two visually balanced lines."""
    words = value.split()
    if len(words) > 1:
        best = None
        for i in range(1, len(words)):
            left, right = " ".join(words[:i]), " ".join(words[i:])
            diff = abs(text_units(left) - text_units(right))
            if best is None or diff < best[0]:
                best = (diff, left, right)
        return best[1], best[2]
    mid = len(value) // 2
    return value[:mid], value[mid:]


def build_title(cfg: dict) -> tuple[str, str, str]:
    en = str(cfg.get("title_en", "")).strip()
    cn = str(cfg.get("title_cn", "")).strip()
    if not en and not cn:
        raise ValueError("配置必须至少提供 title_en 或 title_cn。")
    classes = ["title"]
    if en and cn:
        en_size = max(92, min(156, int(880 / text_units(en))))
        cn_size = max(70, min(126, int(850 / text_units(cn))))
        block = (
            f'<div class="{" ".join(classes)}">'
            f'<span class="en" style="font-size:{en_size}px">{esc(en)}</span>'
            f'<span class="cn" style="font-size:{cn_size}px">{esc(cn)}</span></div>'
        )
        return "has-en", block, ""
    if cn:
        size = min(138, int(840 / text_units(cn)))
        if size >= 92:
            block = (
                f'<div class="{" ".join(classes)}">'
                f'<span class="cn" style="font-size:{size}px">{esc(cn)}</span></div>'
            )
            return "cn-only", block, ""
        line1, line2 = split_title_cn(cn)
        line_size = max(78, min(116, int(840 / max(text_units(line1), text_units(line2)))))
        block = (
            f'<div class="{" ".join(classes)}">'
            f'<span class="cn" style="font-size:{line_size}px">{esc(line1)}</span>'
            f'<span class="cn" style="font-size:{line_size}px">{esc(line2)}</span></div>'
        )
        return "cn-only two-line", block, ""
    en_size = max(84, min(168, int(920 / text_units(en))))
    classes.append("en-only")
    block = (
        f'<div class="{" ".join(classes)}">'
        f'<span class="en" style="font-size:{en_size}px">{esc(en)}</span></div>'
    )
    return "en-only", block, ""


def build_nodes(nodes) -> str:
    if not nodes:
        nodes = DEFAULTS["nodes"]
    if len(nodes) < 4:
        nodes = list(nodes) + DEFAULTS["nodes"][len(nodes):4]
    out = []
    for idx, node in enumerate(nodes[:4]):
        item = dict(DEFAULTS["nodes"][idx])
        item.update(node or {})
        label = str(item.get("label", "")).strip()
        icon_key = str(item.get("icon", DEFAULTS["nodes"][idx]["icon"])).strip()
        theme = str(item.get("theme", NODE_THEMES[idx])).strip()
        if icon_key not in ICONS:
            raise ValueError(f"未知图标 '{icon_key}'。可用图标: {', '.join(sorted(ICONS))}")
        if theme not in ICON_THEMES:
            theme = NODE_THEMES[idx]
        out.append(
            f'<div class="node n{idx + 1} theme-{theme}"><div class="iconWrap">'
            f'<svg viewBox="0 0 64 64">{ICONS[icon_key]}</svg></div>'
            f'<span>{esc(label)}</span></div>'
        )
    return "\n    ".join(out)


def build_decor(cfg: dict) -> str:
    parts = []
    badges = cfg.get("badges") or {}
    if badges.get("left"):
        parts.append(f'<div class="badge left">{two_line(badges.get("left"))}</div>')
    if badges.get("right"):
        parts.append(f'<div class="badge">{two_line(badges.get("right"))}</div>')
    micro = cfg.get("micro_tags") or {}
    if micro.get("left"):
        parts.append(f'<div class="small-tag">{esc(micro.get("left"))}</div>')
    if micro.get("right"):
        parts.append(f'<div class="small-tag right">{esc(micro.get("right"))}</div>')
    return "\n    ".join(parts)


def build_pills(pills) -> str:
    if not pills:
        pills = DEFAULTS["pills"]
    if len(pills) > 6:
        pills = pills[:6]
    if len(pills) < 5:
        pills = list(pills) + DEFAULTS["pills"][len(pills):6]
    out = []
    for idx, pill in enumerate(pills):
        default = DEFAULTS["pills"][idx] if idx < len(DEFAULTS["pills"]) else DEFAULTS["pills"][-1]
        item = {"label": "", "icon": default["icon"], "theme": PILL_THEMES[idx % len(PILL_THEMES)]}
        item.update(pill or {})
        label = str(item.get("label", "")).strip()
        icon_key = str(item.get("icon", default["icon"])).strip()
        theme = str(item.get("theme", PILL_THEMES[idx % len(PILL_THEMES)])).strip()
        if icon_key not in ICONS:
            raise ValueError(f"未知图标 '{icon_key}'。可用图标: {', '.join(sorted(ICONS))}")
        if theme not in ICON_THEMES:
            theme = PILL_THEMES[idx % len(PILL_THEMES)]
        out.append(
            f'<div class="pill theme-{theme}"><div class="iconWrap">'
            f'<svg viewBox="0 0 64 64">{ICONS[icon_key]}</svg></div>'
            f'<span>{esc(label)}</span></div>'
        )
        if idx < len(pills) - 1:
            out.append(
                '<div class="arrow"><svg viewBox="0 0 26 28">'
                '<path d="M2 14h20M15 6l8 8-8 8" fill="none" stroke="currentColor" stroke-width="3.2" '
                'stroke-linecap="round" stroke-linejoin="round"/></svg></div>'
            )
    return "\n    ".join(out)


def normalize_theme(value) -> str:
    theme = str(value or DEFAULT_THEME).strip().lower()
    if theme not in COVER_THEMES:
        raise ValueError(f"未知主题 '{theme}'。可用主题: {', '.join(COVER_THEMES)}")
    return theme


def render_html(cfg: dict, font_dir: Path = FONT_DIR, theme: str = DEFAULT_THEME) -> str:
    template = TEMPLATE.read_text(encoding="utf-8")
    theme = normalize_theme(theme)
    body_class, title_block, _ = build_title(cfg)
    body_class = f"palette-{theme} {body_class}".strip()
    kicker = str(cfg.get("kicker") or DEFAULTS["kicker"]).strip()
    subtitle = str(cfg.get("subtitle") or "").strip()
    kicker_block = f'<div class="kicker">{esc(kicker)}</div>' if kicker else ""
    subtitle_block = f'<div class="subtitle">{esc(subtitle)}</div>' if subtitle else ""
    tech = cfg.get("tech_labels") or {}
    if isinstance(tech, (list, tuple)):
        tech = dict(zip(["chip", "node", "api", "store"], tech))
    tech_defaults = {"chip": "LLM", "node": "AGENT", "api": "MCP", "store": "OTTO"}
    replacements = {
        "__FONT_DIR__": font_dir.resolve().as_uri(),
        "__BODY_CLASS__": body_class,
        "__KICKER_BLOCK__": kicker_block,
        "__TAGS_BLOCK__": build_tags(cfg.get("tags") or DEFAULTS["tags"]),
        "__TITLE_BLOCK__": title_block,
        "__SUBTITLE_BLOCK__": subtitle_block,
        "__NODES__": build_nodes(cfg.get("nodes")),
        "__DECOR__": build_decor(cfg),
        "__PILLS__": build_pills(cfg.get("pills")),
        "__TECH_CHIP__": esc(str(tech.get("chip") or tech_defaults["chip"])),
        "__TECH_NODE__": esc(str(tech.get("node") or tech_defaults["node"])),
        "__TECH_API__": esc(str(tech.get("api") or tech_defaults["api"])),
        "__TECH_STORE__": esc(str(tech.get("store") or tech_defaults["store"])),
    }
    for key, value in replacements.items():
        template = template.replace(key, value)
    return template


def run_chrome(chrome: str, html_path: Path, png_path: Path) -> None:
    profile = tempfile.mkdtemp(prefix="cover-chrome-")
    try:
        cmd = [
            chrome,
            "--headless=new",
            "--hide-scrollbars",
            "--disable-gpu",
            "--no-first-run",
            "--no-default-browser-check",
            f"--user-data-dir={profile}",
            "--force-device-scale-factor=1.6",
            "--window-size=1600,900",
            "--virtual-time-budget=3000",
            f"--screenshot={png_path}",
            html_path.resolve().as_uri(),
        ]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        # On Windows chrome.exe may return before the headless child finishes writing the screenshot.
        deadline = time.monotonic() + 60
        while not png_path.exists() and time.monotonic() < deadline:
            time.sleep(0.2)
        if not png_path.exists() or png_path.stat().st_size == 0:
            raise RuntimeError(f"Chrome 渲染失败: {result.stderr[-500:] or result.stdout[-500:] or '未生成截图'}")
    finally:
        # The detached headless child may still hold files in the profile briefly on Windows.
        for _ in range(6):
            try:
                shutil.rmtree(profile)
                break
            except OSError:
                time.sleep(0.3)
        else:
            shutil.rmtree(profile, ignore_errors=True)


def main() -> int:
    parser = argparse.ArgumentParser(description="生成薄荷青绿科技风知识库/文章封面（2560×1440 无损 WebP）")
    parser.add_argument("--config", required=True, help="JSON 配置文件路径")
    parser.add_argument("--out", help="输出 WebP 路径；默认与配置同目录的 cover.webp")
    parser.add_argument("--theme", choices=COVER_THEMES, help="封面主题色；默认 teal（薄荷青绿），配置里的 theme 字段会被其覆盖")
    parser.add_argument("--font-dir", help="字体目录；默认使用 assets/fonts")
    parser.add_argument("--html-out", help="可选：保存渲染用 HTML 以便调试")
    parser.add_argument("--version", action="version", version=f"mininote-cover-design {__version__}")
    args = parser.parse_args()

    cfg_path = Path(args.config).resolve()
    cfg = json.loads(cfg_path.read_text(encoding="utf-8-sig"))
    if hasattr(cfg, "get"):
        # Allow wrapping the config under a "cover" key.
        cfg = cfg.get("cover", cfg)

    theme = normalize_theme(args.theme or cfg.get("theme"))
    font_dir = Path(args.font_dir).expanduser().resolve() if args.font_dir else FONT_DIR
    check_fonts(font_dir)

    out_path = Path(args.out).resolve() if args.out else cfg_path.with_name("cover.webp")
    out_path.parent.mkdir(parents=True, exist_ok=True)

    html_text = render_html(cfg, font_dir, theme)
    if args.html_out:
        Path(args.html_out).resolve().write_text(html_text, encoding="utf-8")

    chrome = find_chrome()
    with tempfile.TemporaryDirectory(prefix="cover-build-") as tmp:
        tmpdir = Path(tmp)
        html_path = tmpdir / "cover.html"
        png_path = tmpdir / "cover.png"
        html_path.write_text(html_text, encoding="utf-8")
        run_chrome(chrome, html_path, png_path)
        image = Image.open(png_path).convert("RGB")
        if image.size != (2560, 1440):
            raise RuntimeError(f"渲染尺寸异常: {image.size}，预期 (2560, 1440)")
        image.save(out_path, "WEBP", lossless=True, quality=100, method=6)

    size_mb = out_path.stat().st_size / 1024 / 1024
    print(f"OK {out_path} ({size_mb:.2f} MB, 2560x1440 无损 WebP, theme={theme})")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)