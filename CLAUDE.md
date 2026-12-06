# Mini-Project Engineering & Token Optimization Rules

## Tech Stack & Commands
- Map Repo: `python .claude/tools/repo_graph.py`
- Lint & Format: `npm run lint` / `npm run format:check`
- Test: `npm test -- --run`
- Build: `npm run build`

## Mandatory Gate: Plan Before Edit
- **HARD RULE:** NEVER modify, create, or delete any source code or config file without first presenting an Impact Analysis & Execution Plan and receiving explicit user approval ("ok", "duyệt", "triển khai", etc.).
- Even if the user asks to fix a bug directly in normal chat, execute the `/plan` workflow first.

## Smart Context & Token Economy
- **Map First:** Always consult `.claude/cache/01_index.md` and `Grep` `.claude/cache/02_graph.md` before searching the filesystem. Never run blind `find` or `ls -R`.
- **Subagent Offloading:** When an investigation requires reading more than 4 files, delegate raw file reading to a `Task` subagent so the main conversation context stays clean.
- **Targeted Reads & Edits:** Use `Read` with `offset`/`limit` for large files (>200 lines) and `Edit` for surgical diffs.
- **Truncated Build Logs:** Pipe long test/build outputs to show errors or the last 30 lines (`| tail -n 30`).

## Mini-Project Code Guardrails
- **Type Safety in JS:** `tsconfig.json` enables `checkJs` + `strict`. Always narrow `null` DOM lookups (e.g., `getEl(id)`) and add JSDoc `@param` / `@returns` on functions.
- **HTML / CSS / JS Sync:** Verify `id` and state classes (`.is-open`, `.is-active`, `.is-visible`) match across `index.html`, `src/style.css`, and `src/*.js`. Toggle classes instead of mutating inline styles.
- **Format Before Finish:** Run `npm run format` so Prettier checks pass on CI.
