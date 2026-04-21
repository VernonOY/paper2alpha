# paper2alpha

> Extract executable alpha factors from research PDFs via LLM — Chinese brokerage reports first.

paper2alpha turns a quant research PDF into structured `ResearchCard` metadata
and generator-ready Python factor code, with automatic static-analysis guardrails
from [qtype](https://github.com/VernonOY/qtype).

## Quick start

```bash
uv sync
export OPENAI_API_KEY=sk-...
uv run p2a run path/to/report.pdf --out ./out
```

Outputs:
- `out/card.json` — structured `ResearchCard`
- `out/factor_<name>.py` — generator code (qtype-clean)
- `out/qtype_report.json` — static-analysis report

See [docs/](docs/) for the full pipeline and configuration options.

## License

MIT — see [LICENSE](LICENSE). Vendored components retain their upstream
licenses; see [LICENSE-VENDORED.md](LICENSE-VENDORED.md).
