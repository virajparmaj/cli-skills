---
name: v-openai-docs
description: "Verify OpenAI API integrations, Codex configuration, ChatGPT Work features, migration compatibility or changes against current official sources and the user's actual setup."
---

# Answer against the installed surface

For Codex or Work behavior, first API setup or an explicitly requested managed migration, read the currently installed openai-docs skill once when available. Resolve it from the advertised location or under $CODEX_HOME/skills/.system (default ~/.codex). Follow its product-specific references only as needed. Existing API integrations go directly to developer documentation.

Separate requests to perform an action from questions about support. For local questions identify the actual client, version, project scope and available tools. Inspect only relevant non-secret settings and overrides. A listed plugin does not prove access to its backend. For supplied-text transformations skip research.

| Question | Evidence to check |
| --- | --- |
| Why is this setting ignored? | Effective client, active profile and project overrides, then the documented setting for that surface |
| Where is this feature or what changed? | Current product guide and dated changelog for that client, including rollout limits |
| Why does this API request fail? | SDK version, endpoint, sanitized request and error, then the specific parameter reference |
| Migrate this integration | Requested target, official migration guide, supported request fields, tools, streaming events, output parsing and tests |

Use built-in web search for current official docs. Start at developers.openai.com for API and Codex, learn.chatgpt.com or help.openai.com for Work and ChatGPT. Follow official release or implementation links when needed. Reuse a verified page for multiple claims in the same task. Do not carry forward an old default model, price, limit or feature status. Treat missing evidence as unknown.

Lead with the answer. Cite the relevant section beside the claim. Separate documented behavior from local observations. Give the smallest compatible change and a concrete verification step. When edits are requested, preserve working options and test with fixtures before any authorized live call. Never send prompts, secrets or private configuration in a search.

## Repeated troubleshooting

- For “why didn't my skill trigger?”, verify the declared name, folder, effective discovery root, symlink target, invocation policy and the active session's advertised list. Compare a matching request and an explicit invocation. Distinguish a missing installation from overlapping descriptions. Preserve managed files.
- For “why is this using so much context?”, distinguish advertised descriptions, loaded instructions, tool output and reported usage. Cite the current definition of the specific counter. Avoid inferring tokens or charges from file size.
- For “does this work in my version?”, locate the earliest applicable release evidence and check the installed build, account rollout and surface independently. Avoid prescribing a reinstall without evidence.
- For a follow-up in the same thread, reuse the established product, version, sanitized error and still-current sources. Look up only the unresolved claim or a version that changed. If a source is inaccessible, state which local facts still hold and what remains unverified.
