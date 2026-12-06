# Bản đồ mã nguồn UI UX Pro Max

Repo gốc: `github.com/nextlevelbuilder/ui-ux-pro-max-skill` (MIT). Trang chủ: uupm.cc. Bản rà soát: nhánh main, 895 file.

## Cấu trúc

```
ui-ux-pro-max-skill/
├── src/ui-ux-pro-max/          # NGUỒN CHÂN LÝ
│   ├── data/                   # 13 CSV domain + 23 CSV stack + JSON catalog/provenance/license
│   ├── scripts/                # search.py, core.py (BM25), design_system.py, preview.py,
│   │                           # reasoning_contract.py, validate_data.py, tests/
│   └── templates/
│       ├── base/               # skill-content.md, quick-reference.md
│       └── platforms/          # 25 file JSON cấu hình cho từng AI agent
├── cli/                        # CLI npm `ui-ux-pro-max-cli` (lệnh `uipro`), TypeScript
│   ├── src/commands/           # init, update, uninstall, versions
│   ├── src/utils/              # github.ts, extract.ts, template.ts, detect.ts
│   ├── assets/                 # bản sao data/scripts/templates + 6 sub-skill (đồng bộ tự động)
│   └── tests/e2e/              # Playwright
├── .claude/skills/             # 7 skill dùng thử với Claude Code: ui-ux-pro-max, banner-design,
│                               # brand, design, design-system, slides, ui-styling
├── .claude-plugin/             # plugin.json + marketplace.json cho Claude Marketplace
├── .agents/plugins/            # marketplace.json cho client chung
├── stack/                      # Dự án mẫu "Claude Website Design Stack" (xem dưới)
├── gallery/                    # Ứng dụng Next.js duyệt các style (StyleCard, FilterBar…)
├── projects/                   # 3 trang mẫu: saas-landing, healthcare-dashboard, portfolio-dark
├── preview/                    # Trang demo xiaomaomi-app.html
├── scripts/                    # validate-csv, evaluate-relevance, refresh-google-fonts,
│                               # refresh-icon-catalog, generate-catalog-summary, smoke tests
├── docs/                       # INSTALL.md, ime-composition.md, journals/
├── .github/workflows/          # tests, release, bump-versions, check-asset-sync,
│                               # smoke-stacks, refresh-catalogs
├── AGENTS.md, CLAUDE.md, .github/copilot-instructions.md   # hướng dẫn cho agent
└── README.*.md                 # 9 ngôn ngữ (có tiếng Việt: README.vi.md)
```

## Số liệu dữ liệu (catalog-summary.json, xác minh 2026-11-26)

| Hạng mục | Số lượng |
|---|---|
| Style tổng / tìm được / active / supplemental / deprecated | 89 / 80 / 51 / 29 / 9 |
| Loại sản phẩm, bảng màu, luật suy luận | 194 mỗi loại |
| Cặp font | 74 |
| Google Fonts | 1.934 (thêm 8 font bị loại chờ xác minh license) |
| Icon tuyển chọn | 105 (manifest Phosphor gốc: 1.512) |
| UX guideline | 141 |
| Preset chuyển động GSAP | 20 |
| Loại biểu đồ | 25 |
| Pattern landing | 34 |
| Stack / guideline stack | 23 / 1.346 |

Nhóm style active: 43 họ hình ảnh chung, 2 style riêng mobile, 4 hệ thống thiết kế chính thức (Fluent 2, Shopify Polaris, Adobe Spectrum, Apple Native Experience), 1 chất liệu nền tảng (Liquid Glass của Apple), 1 style phân tích lõi.

## Thư mục `stack/`

Dự án Claude Code mẫu ghép 5 lớp: kiến thức (ui-ux-pro-max), gu thẩm mỹ (plugin `frontend-design` của Anthropic), component (`shadcn` MCP), phản hồi hình ảnh (Playwright MCP + Chrome DevTools MCP), review tự động (subagent `design-review`, lệnh `/design-review` và `/design-plan`). `scripts/setup.sh` chạy `npm install`, cài Chromium cho Playwright và `npx ui-ux-pro-max-cli init --ai claude`. `scripts/design-audit.mjs --url … | --file …` chụp 6 viewport (360, 390, 768, 1024, 1440, 1920) và kiểm tra tràn ngang, ảnh thiếu kích thước/alt, vùng chạm < 44px, focus, nhãn truy cập, cấu trúc heading, viewport/lang meta, lỗi console và tương phản ước lượng; ghi `report.md` + `report.json`. Xem `security.md` về quyền trong `stack/.claude/settings.json`.

## Quy trình đóng góp

1. Chỉ sửa trong `src/ui-ux-pro-max/` (data, scripts, templates).
2. Đồng bộ và kiểm tra: `cd cli && npm run sync:assets && npm run check:assets && npm run verify:data && npm run typecheck`.
3. Kiểm tra thêm trước PR: `python3 -m pytest .claude/skills -q`, `cd cli && npx playwright test`, `cd gallery && npm test`.
4. Build và thử CLI: `npm run build` (dùng Bun nếu có, không thì tsc), `node dist/index.js init --ai claude --offline` trong thư mục tạm, hoặc `--dry-run`.
5. Tạo nhánh `feat/...`, commit theo Conventional Commits, mở PR; không push thẳng lên main.

`verify:data` gồm: validate-csv, validate_data (ngữ nghĩa), validate-agent-guide, kiểm tra catalog-summary, unit test Python, đánh giá độ liên quan (evaluate-relevance), smoke test domain và stack, kiểm tra đồng bộ asset. CI thường không cần mạng; làm mới dữ liệu Google Fonts/Phosphor chỉ chạy trong workflow `refresh-catalogs.yml` (thứ Hai 03:17 UTC hoặc chạy tay, cần secret `GOOGLE_FONTS_API_KEY`) và luôn ra file ứng viên chờ duyệt.

Phát hành: semantic-release trên nhánh `main` (beta trên `dev`), tag `v${version}`, publish gói npm từ `cli/`.

## Bản Basic và Premium

Repo này là bản Basic mã nguồn mở. Theo README, bản Premium (uupm.cc) mở rộng thêm skill thương hiệu (brand identity, logo, CIP, banner, slides, icon), tạo tài sản bằng AI sâu hơn, kiến trúc token cho doanh nghiệp và hỗ trợ ưu tiên.
