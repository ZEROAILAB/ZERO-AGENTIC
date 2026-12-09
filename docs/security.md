# Security model

## Threat model
Models can generate wrong or malicious commands. Repository files, issue text and project agent instructions are untrusted inputs. An unrestricted agent can destroy files or expose credentials.

## Current defaults
- Read/list only inside selected project root.
- Shell execution disabled.
- File mutation disabled pending approvals.
- Network disabled.
- Delete/move/overwrite denied.
- Access outside project root denied.

## Sandbox policy
Run untrusted work inside a disposable container or VM. A prompt is not a security boundary.

## Requirements before autonomous execution
1. Container/VM sandbox integration.
2. Path canonicalization and symlink escape tests.
3. Command capability policy and approval UI.
4. Process timeouts, memory/CPU limits and output truncation.
5. Secret redaction and environment minimization.
6. Audit log for decisions and side effects.
7. Undo/change-set mechanism and recovery tests.
8. Security review before enabling network or privileged commands.
