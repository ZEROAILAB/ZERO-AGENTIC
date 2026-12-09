# ZERO AGENTIC

<div align="center">
  <img src="assets/zero-agentic-mark.svg" width="112" alt="ZERO Agentic mark"/>
  <h2>A model-directed agent harness</h2>
  <p><strong>ZERO AI LAB · NEPAL</strong></p>
  <p>One capable model. A clear runtime. Tools it can reason about. Memory it can manage.</p>
  <em>Give the agent room to think. Keep the human in control.</em>
</div>

<p align="center">
  <img src="assets/zero-agentic-hero.svg" alt="ZERO AGENTIC autonomous systems research visual" width="100%"/>
</p>

---

ZERO AGENTIC is an independent experimental agent harness inspired by publicly documented design ideas in Microsoft's [FreeHand](https://github.com/microsoft/FreeHand). It is not a fork and does not copy FreeHand's implementation. It explores a compact model-facing interface, explicit context management, resumable sessions and transparent runtime meters.

**Status: early prototype foundation.** This repository currently includes a safe CLI, default-deny capability policy, project inventory, session data model and usage-meter data model. It does not yet include a model provider SDK, autonomous agent loop, shell executor, TUI, web UI, desktop app or production sandbox.

## Design

The model-facing interface should remain small: a short descriptive runtime prompt, one command interface, an explicit context document and a meter. The human-facing layer can add persistent sessions, resume, streaming, interruption, undoable change sets, model switching and terminal/web/desktop clients.

ZERO AGENTIC defaults to read-only. Shell, writes, deletion and network are disabled until policy, approval and sandbox layers exist.

## Quick start

Python 3.11+:

```bash
git clone https://github.com/ZEROAILAB/ZERO-AGENTIC.git
cd ZERO-AGENTIC
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

```bash
zero-agentic --help
zero-agentic inspect .
zero-agentic policy
ruff check .
pytest
```

## Architecture

<p align="center">
  <img src="assets/capability-boundary.svg" alt="ZERO AGENTIC default-deny capability boundary" width="100%"/>
</p>

```text
Human / CLI -> Session Manager -> Context Manager
                            -> Provider Adapter (planned)
                            -> Tool Router -> Policy -> Tool (planned)
                            -> Usage Meter + Audit Log
```

See [architecture](docs/architecture.md), [security](docs/security.md), [provider interface](docs/provider-interface.md) and [roadmap](docs/roadmap.md).

## Reference

Design inspiration: Microsoft's FreeHand repository and *Freehand: The Bitter Lesson Comes to Agent Harnesses* (https://arxiv.org/abs/2612.02442). This project is an independent implementation. Original ZERO Agentic code is Apache-2.0.

## License

Apache-2.0. See [LICENSE](LICENSE).
