# Quick start

## Requirements
- Python 3.11+
- Git
- macOS, Linux or Windows with a compatible Python environment

## Install from source
```bash
git clone https://github.com/ZEROAILAB/ZERO-AGENTIC.git
cd ZERO-AGENTIC
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`.

## Inspect a project
```bash
zero-agentic inspect .
zero-agentic inspect /path/to/project --max-files 200 --max-depth 4
```
The inventory is bounded, skips common generated/vendor directories, does not follow directory symlinks and does not execute project files. It is a file listing, not a security audit.

## Inspect policy defaults
```bash
zero-agentic policy
```
The current policy allows read/list and denies shell, write, delete and network. This is a policy data model; no autonomous tool executor is included.

## Run checks
```bash
ruff check .
pytest
```

## Known limitations
- No model provider is connected.
- No autonomous agent loop or tool executor exists.
- Session persistence is a prototype JSONL snapshot format.
- No production sandbox or security boundary is provided.
- Cost remains unknown until a provider supplies usage and pricing data.
