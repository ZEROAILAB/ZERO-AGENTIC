# Architecture

## Goal
ZERO Agentic explores a small model-facing control surface with a complete human-facing runtime. The hypothesis that model-directed harnesses improve capability is a research question, not a measured ZERO result.

## Components
- **CLI:** startup, project selection and human flags.
- **Session manager:** event history, session IDs and resume semantics. JSONL is a prototype, not a concurrent database.
- **Context manager:** inspectable model context; model edits must be diffed and audited.
- **Provider adapter:** normalizes messages, streamed events, tool calls and usage metadata. Not yet implemented.
- **Tool router:** validates every request against policy before execution.
- **Meter:** displays tokens, elapsed time and provider-reported cost. Unknown values stay unknown.
- **Audit log:** policy decisions, approvals, tool calls and outcomes without secrets.

## Lifecycle
```text
User request -> session -> runtime/context -> model provider (planned)
 -> tool request -> policy -> deny / approve / sandbox execute
 -> append event + usage meter -> continue or final response
```

## Model-facing surface
Keep system instructions descriptive and compact. Operator policy remains outside the prompt and is enforced by code.

## Human-facing surface
Build CLI/headless first, then streaming, interruption, session list/resume, export, web workbench and desktop UI.
