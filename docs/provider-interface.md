# Provider interface (planned)

No model-provider SDK is wired into the starter package yet. Define this boundary before choosing provider-specific APIs.

A normalized request contains provider/model ID, role-tagged messages, optional tool schemas, streaming flag, output-token limit and timeout.

Normalized events: response_started, text_delta, tool_call, usage, response_completed and provider_error.

Capture provider-reported input/output tokens, cached tokens and actual cost where available. Pricing must be versioned with its source and effective date. Never label an estimate as actual cost.

Keep provider IDs and raw payloads only when useful and safe. Secrets must never enter transcripts or logs.
