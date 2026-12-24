# Contributing

感谢愿意改进 MiniNote Cover Design！

## 开发环境

```bash
git clone https://github.com/cosolar/mininote-cover-design.git
cd mininote-cover-design
pip install -r requirements.txt
```

按 [`assets/fonts/README.md`](assets/fonts/README.md) 准备字体后，运行示例验证环境：

```bash
python scripts/build_cover.py --config examples/skill-poster.json --out out/poster.webp
```

## 提交前自查

- 脚本能正常执行：`python -m py_compile scripts/build_cover.py`
- 示例配置是合法 JSON；
- 改动模板后至少渲染一张示例，并按 [`docs/design-spec.md`](docs/design-spec.md) 的质量清单检查；
- 不在仓库中提交 `FZCuYuan-M03S.otf`、`FacetedSilkenDisplay.ttf` 等非 MIT 授权的字体文件；
- 新增图标或配色时同步更新 `docs/configuration.md` 与 `SKILL.md`。

## 提交信息

提交信息使用英文，建议采用 Conventional Commits：

- `feat: add new icon set`
- `fix: prevent tag overflow on long labels`
- `docs: improve font setup guide`

## 许可

提交贡献即表示你同意以 [MIT License](LICENSE) 授权你的代码与文档改动。字体文件仍遵循各自原有许可证。