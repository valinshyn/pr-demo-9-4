# AGENTS.md

Shared rules for every agent that works on or reviews this repo (Claude, Codex, Copilot, CodeRabbit).
Claude reads this file through the `@AGENTS.md` line in CLAUDE.md.

## Project context

A small Python API: login, access tokens with expiry and refresh, request rate limiting.
Treat every external input (user ids, emails, tokens, query parameters, request bodies) as untrusted.

## Review guidelines

Start every finding with its priority tag in square brackets, e.g. `[P0]`, then `file:line`, the problem class and a concrete fix.

- **[P0] Blocks the merge.** Security and data integrity:
  - untrusted input concatenated or formatted into SQL, a shell command or a file path (use parameterised queries, never string building);
  - a hard-coded secret, token or password in code, tests or config;
  - a token that is accepted or re-issued without checking it is authentic and not expired beyond the allowed window.
- **[P1] Fix before the merge.** Logic bugs, wrong boundaries, unhandled edge cases, regressions, new behaviour without a test.
- Do not report style or naming unless it hides a P0 or P1.

The agent review adds to the deterministic checks (tests, secret scan, SAST); it does not replace them.
