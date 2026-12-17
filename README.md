# jw-workflow-hub

企业提效精选开源工作流改造库（Dify DSL / n8n）· Curated & Hardened Enterprise AI Workflows with Schema & Secret Linter CLI.

[![CI](https://github.com/jerrywongace/jw-workflow-hub/actions/workflows/ci.yml/badge.svg)](https://github.com/jerrywongace/jw-workflow-hub/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

---

## Architecture

```mermaid
flowchart LR
    U[Community Dify / n8n Templates] --> R[Refactor: jw_ Prefix + Env Injection + Guardrails]
    R --> L[src/wf_lint.py: Schema & Secret Scanner]
    L -->|CI Pass| P[Production-Ready Dify YAML & n8n JSON]
```

## Included Workflows

| Platform | File | Purpose |
| :--- | :--- | :--- |
| Dify DSL | `dify/jw_kb_qa_guardrailed.yml` | Enterprise KB Q&A with citation grounding and sensitive-word filtering |
| Dify DSL | `dify/jw_meeting_action_extractor.yml` | Extracts owners, due dates, and risks from transcripts to webhook |
| Dify DSL | `dify/jw_ticket_triage_router.yml` | Classifies internal IT/Ops tickets into severity tiers and routes alerts |
| n8n | `n8n/jw_webhook_incident_router.json` | Severity-based incident router dispatching signed Feishu notifications |
| n8n | `n8n/jw_daily_digest_pipeline.json` | Weekday cron digest fetching internal metrics and posting morning summaries |

## Quick Start

Run linter & unit tests:

```bash
python -m src.wf_lint --root .
python -m unittest discover -s tests -v
```

Upstream attributions and hardening notes are documented in [UPSTREAM_CREDITS.md](UPSTREAM_CREDITS.md).

## License

MIT © 2026 Jerry Wong
