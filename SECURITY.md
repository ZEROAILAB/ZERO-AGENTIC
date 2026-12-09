# Security policy

ZERO Agentic may eventually operate on local files and run commands. Treat it as security-sensitive software.

The current prototype has no autonomous model-to-shell loop. Its inventory command lists files under a selected project root and does not execute project code. It is not a secure sandbox.

For untrusted projects, use a disposable container or VM. Never expose credentials, SSH keys, cloud tokens or production environment files. Keep network access disabled unless deliberately allowed. Review changes before applying them.

Before autonomous execution ships, require policy enforcement, path confinement, approvals, sandboxing, resource limits, audit trails, secret redaction and security tests.
