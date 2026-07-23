# Media Prompt Rights Risk Scorecard

## 解决的痛点

Creators shipping AI video/images need a fast preflight check for likeness, brand and disclosure risks before publishing.

## 为什么现在值得做

Multimedia AI tools are surging, while platform and legal expectations around provenance/disclosure are becoming more visible.

## 安装与运行

```bash
python -m media_prompt_rights_risk_scorecard_20260723 examples/prompt.txt
```

## 示例

```bash
JSON reports matched risk categories and a practical recommendation.
```

## 自检

```bash
python -m unittest discover -s tests
```

## 路线图

- jurisdiction presets
- provenance card export
- batch folder scanning

## 许可证

MIT
