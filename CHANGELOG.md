# Changelog

All notable changes to this project will be documented in this file.
The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

## [0.1.0] — planned

### Added
- Initial MVP: PDF → ResearchCard → Python factor code pipeline
- OpenAI-backed LLM client with swappable `LLMClient` Protocol
- Synthetic PDF fixture + mock LLM responses for offline tests
- CLI `p2a extract`, `p2a generate`, `p2a run`
- Vendored `qtype` for generated-code static check
- Vendored `context_distiller` (reserved for v0.2 retrieval augmentation)
