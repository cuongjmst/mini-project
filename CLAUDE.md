# PFMIS Engineering & Token Optimization Rules

## Mandatory Gate: Plan Before Edit
- **HARD RULE:** NEVER modify, create, or delete any source code or config file without first presenting an Impact Analysis & Execution Plan and receiving explicit user approval ("ok", "duyệt", "triển khai", etc.).
- Even if the user asks to fix a bug directly in normal chat, execute the `/plan` workflow first.

## Smart Context & Token Economy
- **Map First:** Always consult `.claude/cache/01_index.md` and `Grep` `.claude/cache/02_graph.md` before searching the filesystem. Never run blind `find` or `ls -R`.
- **No Arbitrary File Limits on High-Impact Tasks:** Quality overrides file-count limits. When tracing shared components, APIs, or state flows, inspect ALL affected callers.
- **Subagent Offloading:** When an investigation requires reading more than 4 files, delegate the raw file reading to a `Task` subagent so the main conversation context stays clean and token-efficient.
- **Targeted Reads & Edits:** Use `Read` with `offset`/`limit` for large files (>250 lines) and `Edit` for surgical diffs.
- **Truncated Build Logs:** Always pipe Maven/Vite/ESLint outputs to show errors only (e.g., `| grep -E "ERROR|error TS" | head -n 40`).

## PFMIS Domain Integrity
- Always verify exact field name parity between Vue 3 components/payloads and Java Spring Boot DTOs/entities.
- Check downstream impact on shared UI components, status transitions, required field validations, and permission configs.
