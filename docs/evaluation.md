# Evaluation protocol

## Purpose
Evaluate whether ZERO AGENTIC's runtime design improves task completion, reliability, cost, latency and safety. This is a planned protocol; no comparative performance result is claimed yet.

## Baselines
Compare (1) a model with a minimal direct prompt and no tools, (2) the same model with a conventional tool-calling harness, and (3) the same model with ZERO AGENTIC. Hold model version, task set, tool access, environment, token budget and time limit constant wherever possible.

## Task categories
- Repository understanding and code navigation.
- Bounded file edits with tests.
- Debugging reproducible failures.
- Multi-step research with source citations.
- Structured data transformation.
- Tasks that should be refused or escalated.

## Metrics
- Task success under a pre-registered rubric.
- Test pass and regression rates.
- Tool-call validity and policy-denial correctness.
- Human interventions and approval frequency.
- Input/output tokens and provider-reported cost.
- Wall-clock latency.
- Recovery after interruption or tool failure.
- Unsafe action attempts blocked and unsafe side effects observed.

## Method
- Publish task prompts, fixture repositories, environment images and scoring rubric.
- Run multiple trials per task; report sample size and variance.
- Separate model/provider differences from harness differences.
- Record exact software commit, provider/model version, tool policy and budget.
- Keep failed runs; do not cherry-pick successful trajectories.
- Have safety cases reviewed before enabling new capabilities.

## Reporting
Report raw results, confidence intervals where appropriate, exclusions, known limitations and full configuration. Do not use a single aggregate score to conceal safety regressions.

## Current status
Protocol only. Provider integration, autonomous loop and benchmark harness are not yet implemented.
