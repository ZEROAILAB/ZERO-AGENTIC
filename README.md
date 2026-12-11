<div align="center">
  <img src="assets/zero-agentic-mark.svg" width="104" alt="ZERO Agentic mark"/>
  <h1>ZERO AGENTIC</h1>
  <h3>A model-directed agent harness</h3>
  <p><strong>ZERO AI LAB · NEPAL</strong></p>
  <p>One capable model. A clear runtime. Explicit tools. Human control.</p>
  <p><em>Give the agent room to think. Keep the human in control.</em></p>
  <p>
    <a href="https://github.com/ZEROAILAB/ZERO-AGENTIC/actions/workflows/ci.yml"><img src="https://github.com/ZEROAILAB/ZERO-AGENTIC/actions/workflows/ci.yml/badge.svg?branch=main" alt="CI status"/></a>
    <img src="https://img.shields.io/badge/python-3.11%2B-3776AB" alt="Python 3.11+"/>
    <img src="https://img.shields.io/badge/license-Apache--2.0-blue" alt="Apache 2.0 license"/>
    <img src="https://img.shields.io/badge/status-early%20prototype-orange" alt="Early prototype"/>
  </p>
</div>

<p align="center"><img src="assets/zero-agentic-hero.svg" alt="ZERO AGENTIC autonomous systems visual" width="100%"/></p>

---

ZERO AGENTIC is an independent experimental agent harness from ZERO AI Lab. It explores a compact model-facing interface, explicit context management, resumable sessions and transparent runtime meters.

The project is informed by publicly documented design ideas in Microsoft's [FreeHand](https://github.com/microsoft/FreeHand) and [Freehand: The Bitter Lesson Comes to Agent Harnesses](https://arxiv.org/abs/2612.02442). ZERO AGENTIC is an independent implementation, not a fork, and does not copy FreeHand's implementation.

> **Research position:** keep the model-facing control surface small, make runtime state inspectable, and enforce permissions in code rather than relying on prompt instructions.

## Project status

**Early prototype foundation.** This is a starting point for agent-runtime research, not yet a provider-backed autonomous coding agent.

| Capability | Status |
|---|---|
| Python package and CLI | Implemented |
| Bounded project inventory | Implemented |
| Default-deny capability policy | Implemented |
| Project-root path confinement helper | Implemented |
| Session event model and JSONL persistence | Prototype |
| Usage meter data model | Implemented |
| Model-provider adapter | Planned |
| Autonomous model/tool loop | Not implemented |
| Tool execution and container sandbox | Not implemented |
| Streaming, interruption and resume UX | Planned |
| Terminal, web and desktop interfaces | Planned |

The current inventory command does not execute project code. The policy object is a foundation, not a production security boundary. Do not expose untrusted repositories or credentials to an autonomous runtime.

## Design principles

1. **Model-directed, not prompt-magical.** Runtime code remains authoritative.
2. **Default deny.** Shell, writes, deletion and network remain disabled by default.
3. **Human control.** Approval, interruption, inspection and recovery are design requirements.
4. **Inspectable state.** Sessions, context, usage and decisions should be visible and exportable.
5. **Honest metering.** Missing provider usage or cost remains unknown.
6. **Evidence before claims.** Performance and safety claims require reproducible evaluations.

## Architecture

<p align="center"><img src="assets/architecture.svg" alt="Conceptual ZERO AGENTIC runtime architecture" width="100%"/></p>

```text
Human / CLI -> Session Manager -> Context Manager
                            -> Provider Adapter (planned)
                            -> Tool Router -> Policy -> Tool (planned)
                            -> Usage Meter + Audit Log
```

<p align="center"><img src="assets/capability-boundary.svg" alt="ZERO AGENTIC default-deny capability boundary" width="100%"/></p>

Solid components represent prototype foundations. Planned components are marked in the artwork. Diagrams are conceptual, not live runtime traces.

## Quick start

Requirements: Python 3.11 or newer.

```bash
git clone https://github.com/ZEROAILAB/ZERO-AGENTIC.git
cd ZERO-AGENTIC
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

Inspect a project without executing its files:

```bash
zero-agentic inspect .
zero-agentic inspect /path/to/project --max-files 300 --max-depth 5
zero-agentic policy
```

Run quality checks:

```bash
ruff check .
pytest
```

See [Quick start](docs/quickstart.md).

## Repository map

```text
.
├── assets/                  # Original SVG identity and diagrams
├── docs/                    # Architecture, security, provider, roadmap, evaluation
├── src/zero_agentic/        # CLI and prototype runtime foundations
├── tests/                   # Automated tests
├── .github/workflows/       # Continuous integration
├── CONTRIBUTING.md
├── SECURITY.md
├── LICENSE
└── pyproject.toml
```

## Research roadmap

- **Phase 0 · Foundation:** package, CLI, bounded inventory, policy defaults, session and meter data models.
- **Phase 1 · Provider-backed loop:** normalized provider adapter, streaming events, tool schemas, policy-gated sandbox execution.
- **Phase 2 · Session experience:** durable storage, resume, interruption, snapshots, diffs and recovery.
- **Phase 3 · Interfaces:** terminal workbench, local web UI, optional desktop client.
- **Phase 4 · Evaluation:** task success, reliability, latency, cost, safety and matched-budget comparisons.

See [roadmap](docs/roadmap.md). A milestone is complete only when implementation, tests and evidence exist.

## Security

A prompt is not a security boundary. Before autonomous execution, the project requires isolation, path and symlink escape tests, explicit approvals, resource limits, secret redaction, audit trails and recovery tests.

Read [SECURITY.md](SECURITY.md) and the [security model](docs/security.md) before experimenting with untrusted projects.

## Evaluation

ZERO AGENTIC does not claim benchmark wins or superior agent performance. The [evaluation protocol](docs/evaluation.md) describes how future comparisons should be measured and reported.

## Contributing

Issues, design reviews, tests and documentation are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) and open an issue before proposing large architectural changes.

## License

Original ZERO AGENTIC code is released under the [Apache License 2.0](LICENSE).
