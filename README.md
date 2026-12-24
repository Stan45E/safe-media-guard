# Safe Media Guard

[![Run AI Safety Eval Tests](https://github.com/Stan45E/safe-media-guard/actions/workflows/tests.yml/badge.svg)](https://github.com/Stan45E/safe-media-guard/actions/workflows/tests.yml)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Stan45E/safe-media-guard/blob/main/demo.ipynb)

Lightweight, local-first **AI safety & governance toolkit** that:
1. **Redacts PII** (emails, Indian phone numbers, PAN, and 12-digit ID patterns) *before* prompts hit any cloud LLM or media API.
2. **Embeds AI provenance metadata** into generated MP4 videos using `FFmpeg` (lossless, no re-encoding).
3. **Verifies guardrails automatically** with `pytest` and GitHub Actions CI.

## Quickstart

```bash
git clone [https://github.com/Stan45E/safe-media-guard.git](https://github.com/Stan45E/safe-media-guard.git)
cd safe-media-guard
pip install -r requirements.txt
pytest -v
