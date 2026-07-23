# Media Prompt Rights Risk Scorecard

Creators shipping AI video/images need a fast preflight check for likeness, brand and disclosure risks before publishing.

## Why now

Multimedia AI tools are surging, while platform and legal expectations around provenance/disclosure are becoming more visible.

## Install and run

```bash
python -m media_prompt_rights_risk_scorecard_20260723 --help
python -m media_prompt_rights_risk_scorecard_20260723 examples/prompt.txt
```

## Example

```bash
JSON reports matched risk categories and a practical recommendation.
```

## Self-check

```bash
python -m unittest discover -s tests
```

## Roadmap

- jurisdiction presets
- provenance card export
- batch folder scanning

## License

MIT
