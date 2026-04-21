# Changelog

All notable changes to this project will be documented in this file.
The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

## [0.1.0] — 2026-04-20

### Added
- Initial MVP: PDF → `ResearchCard` → Python factor stub pipeline.
- OpenAI-backed LLM client with swappable `LLMClient` Protocol and in-memory
  `MockClient` for offline tests.
- PyMuPDF-based PDF parser with Chinese-heading section splitting and
  deterministic synthetic PDF fixture (`tests/cases/build_fixture.py`).
- `p2a run <pdf> --out <dir>` CLI entry point, with `--config` and
  `--llm-mock` flags.
- Vendored `qtype` static analyzer for generated-code guardrails; vendored
  `context_distiller` reserved for v0.2 retrieval augmentation.
- Unit + end-to-end subprocess tests; ≥ 80% coverage gate in CI.
- Jinja2 codegen escapes LLM-controlled strings so generated code parses
  cleanly even with hostile input.
- Clean CLI error (no traceback) when the LLM provider API key env var
  is missing.
