# Cài đặt, CLI `uipro` và xử lý sự cố

## 1. Các cách cài bản đầy đủ

**Claude Code Marketplace:**
```
/plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill
/plugin install ui-ux-pro-max@ui-ux-pro-max-skill
```
Client không phụ thuộc agent cụ thể dùng `.agents/plugins/marketplace.json` (cùng plugin).

**GitHub CLI:**
```bash
gh skill install nextlevelbuilder/ui-ux-pro-max-skill .claude/skills/ui-ux-pro-max
```

**CLI npm (khuyến nghị bởi tác giả):** gói npm tên `ui-ux-pro-max-cli`, lệnh là `uipro`. Gói cũ `uipro-cli` đã lỗi thời, đừng dùng.
```bash
npm install -g ui-ux-pro-max-cli      # hoặc chạy không cài: npx ui-ux-pro-max-cli init --ai claude
cd /duong/dan/du-an
uipro init --ai claude
```

**Toolkit này:** tải lên mục Skills của Claude.ai, hoặc chép thư mục vào `.claude/skills/` (dự án) hay `~/.claude/skills/` (toàn cục). Toolkit có khoảng 50 file nên vừa giới hạn 200 file của Claude.ai, trong khi zip toàn bộ repo gốc (895 file) thì bị từ chối.

## 2. Lệnh CLI

| Lệnh | Cờ | Tác dụng |
|---|---|---|
| `uipro init` | `-a/--ai <type>`, `-f/--force`, `-o/--offline`, `-g/--global`, `-t/--token`, `--dry-run` | Cài skill vào dự án hiện tại (hoặc `~` với `--global`); `--dry-run` chỉ xem trước |
| `uipro versions` | `-t/--token` | Liệt kê các bản phát hành trên GitHub |
| `uipro update` | `-a`, `-g`, `-t` | Kiểm tra bản mới; nếu khác phiên bản sẽ chạy `npm install -g ui-ux-pro-max-cli@<bản>`, nếu trùng thì làm mới file skill từ gói đang cài |
| `uipro uninstall` | `-a`, `-g` | Gỡ skill (tự phát hiện nền tảng) |

`--offline` chỉ là cờ tương thích; bản cài mẫu luôn dùng tài nguyên đóng gói sẵn. Token GitHub (`--token`, `UI_PRO_MAX_GITHUB_TOKEN` hoặc `GITHUB_TOKEN`) chỉ để tăng giới hạn API, không cần quyền gì cho repo công khai.

## 3. Giá trị `--ai` và nơi cài

| `--ai` | Thư mục dự án | Toàn cục (`--global`) |
|---|---|---|
| `claude` | `.claude/skills/ui-ux-pro-max` | `~/.claude/skills/` |
| `cursor` | `.cursor/skills/ui-ux-pro-max` | `~/.cursor/skills/` |
| `windsurf` | `.windsurf/skills/ui-ux-pro-max` | |
| `antigravity`, `codex`, `openclaw`, `universal` | `.agents/skills/ui-ux-pro-max` | `~/.agents/skills/` |
| `copilot` | `.github/skills/ui-ux-pro-max` | `~/.copilot/skills/` |
| `kiro` | `.kiro/steering/ui-ux-pro-max` | |
| `roocode` | `.roo/skills/ui-ux-pro-max` | |
| `qoder` | `.qoder/skills/…` | |
| `gemini` | `.gemini/skills/…` | |
| `trae` | `.trae/skills/…` (bật chế độ SOLO) | |
| `opencode` | `.opencode/skills/…` | |
| `continue` | `.continue/skills/…` | |
| `codebuddy` | `.codebuddy/skills/…` | |
| `droid` | `.factory/skills/…` | |
| `kilocode` | `.kilocode/skills/…` | |
| `warp` | `.warp/skills/…` | |
| `augment` | `.augment/skills/…` | |
| `codewhale` | `.codewhale/skills/…` | |
| `zcode` | `.zcode/skills/…` | `~/.zcode/skills/` |
| `kimi` | `.kimi-code/skills/…` | `~/.kimi-code/skills/` |
| `amazonq` | quy tắc ở `.amazonq/rules/ui-ux-pro-max.md`, dữ liệu ở `.amazonq/skills/` | |
| `autoclaw` | `skills/ui-ux-pro-max` | `~/.openclaw-autoclaw/skills/` |
| `all` | Tất cả các thư mục trên | |

`init` cài cả 7 skill (lõi + 6 sub-skill) cạnh nhau và xoá bố cục cũ nếu phát hiện.

**Chế độ sử dụng:** đa số agent tự kích hoạt skill khi người dùng yêu cầu việc UI/UX ("Build a landing page for my SaaS product"). Kiro, Roo Code, KiloCode dùng slash command: `/ui-ux-pro-max Build a landing page…`. Copilot đọc thêm `.github/copilot-instructions.md`; Antigravity đọc `AGENTS.md`.

## 4. Yêu cầu hệ thống

- Python 3.x cho công cụ tìm kiếm (chỉ thư viện chuẩn). Agent không được tự cài Python; người dùng tự cài từ python.org hoặc trình quản lý gói (Homebrew, apt, winget).
- Node.js 18+ cho CLI và các script `.cjs`.
- Tuỳ chọn: `google-genai`, `pillow` cho các script tạo ảnh/icon; Playwright cho thư mục `stack/`.

## 5. Xử lý sự cố

| Triệu chứng | Cách xử lý |
|---|---|
| `uipro: unknown command 'uninstall'` / `'update'` | CLI quá cũ: `npm install -g ui-ux-pro-max-cli@latest` |
| `uipro uninstall` báo không tìm thấy thư mục skill | Chạy ở đúng gốc dự án đã cài, hoặc `uipro uninstall --global`, hoặc xoá tay (`rm -rf .claude/skills/ui-ux-pro-max`, tương tự với `.cursor`, `.windsurf`, `.agents`, `.github`, `~/.copilot`) |
| Claude.ai báo "Zip contains too many files (maximum 200)" | Đừng tải zip cả repo; dùng toolkit này hoặc Marketplace/CLI |
| Marketplace báo "Zip file contains a symbolic link" | Lỗi của bản trước v2.5.1; dùng CLI |
| `npm install -g` lỗi quyền | Dùng trình quản lý phiên bản Node, hoặc `npx ui-ux-pro-max-cli init --ai claude` |
| Không tìm thấy Python | Người dùng tự cài Python 3 |
| Output design system bị cắt | Thêm `--json` hoặc `--full` |
| Claude Code báo vượt giới hạn token output | Chia nhỏ việc, ghi kết quả ra file dần; nếu cần, đặt `CLAUDE_CODE_MAX_OUTPUT_TOKENS` (ví dụ 64000) rồi mở lại Claude Code |

## 6. Phiên bản

Tại thời điểm đóng gói (mã nguồn ngày 2026-11-28): plugin/skill ghi `2.15.0`, còn `cli/package.json` ghi `2.5.0` (được đồng bộ khi phát hành qua `scripts/sync-release-version.mjs`). Dữ liệu catalog xác minh ngày 2026-11-26.
