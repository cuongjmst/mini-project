# Sub-skill của UI UX Pro Max

Bản cài đầy đủ của dự án gốc (CLI `uipro init` hoặc Claude Marketplace) cài 7 skill cạnh nhau: `ui-ux-pro-max` (lõi, đã đóng gói trong toolkit này) và 6 sub-skill bên dưới. Đường dẫn script trong từng sub-skill là **tương đối với thư mục của sub-skill đó**; giữ thư mục làm việc ở gốc dự án vì các script đọc/ghi file dự án như `docs/brand-guidelines.md`, `assets/design-tokens.json`, `src/`.

Nếu người dùng chỉ có toolkit này (không có bản cài đầy đủ), các script bên dưới **không có sẵn**. Khi đó vẫn làm được phần lớn công việc bằng HTML/CSS và dữ liệu của toolkit (style, màu, font, UX), và nói rõ phần nào cần cài bản đầy đủ.

## Mục lục
1. design (logo, CIP, slides, banner, icon, social photos)
2. brand
3. design-system
4. ui-styling
5. slides
6. banner-design
7. Quy trình phối hợp

## 1. `design` – skill thiết kế tổng hợp

Bảng điều hướng:

| Việc | Đi tới |
|---|---|
| Brand identity, giọng thương hiệu, tài sản | sub-skill `brand` |
| Token, spec, biến CSS | sub-skill `design-system` |
| shadcn/ui, Tailwind, code | sub-skill `ui-styling` |
| Logo | `references/logo-design.md` |
| CIP (bộ nhận diện doanh nghiệp) | `references/cip-design.md` |
| Slides | `references/slides-create.md` |
| Banner | `references/banner-sizes-and-styles.md` |
| Ảnh social | `references/social-photos-design.md` |
| Icon SVG | `references/icon-design.md` |

### Logo
Dữ liệu: 55 style, 55 bảng màu, 55 ngành (`data/logo/*.csv`).

```bash
python3 scripts/logo/search.py "tech startup modern" --design-brief -p "BrandName"
python3 scripts/logo/search.py "minimalist clean" --domain style      # domain: style | color | industry
python3 scripts/logo/generate.py --brand "TechFlow" --style minimalist --industry tech
python3 scripts/logo/generate.py --prompt "coffee shop vintage badge" --style vintage
python3 scripts/logo/generate.py --brand "TechFlow" --provider atlas|muapi|uberllm
```

Cờ của `generate.py`: `--prompt/-p`, `--brand/-b`, `--style/-s` (minimalist, vintage, modern, luxury, playful, corporate, organic, geometric, hand-drawn, 3d, abstract, lettermark, wordmark, emblem, mascot, gradient, lineart, negative-space), `--industry/-i` (tech, healthcare, finance, food, fashion, fitness, eco, education, real-estate, creative), `--output/-o`, `--output-dir`, `--batch N`, `--brand-context`, `--pro` (gemini-3-pro-image), `--provider` (gemini mặc định | atlas | muapi | uberllm), `--atlas-model`, `--muapi-model` (nano-banana | nano-banana-pro), `--uberllm-model`, `--aspect-ratio` (1:1, 16:9, 9:16, 4:3, 3:4), `--list-styles`, `--list-industries`.

Biến môi trường: `GEMINI_API_KEY`, `ATLASCLOUD_API_KEY`, `MUAPI_API_KEY`, `UBERLLM_API_KEY`, tuỳ chọn `GEMINI_FLASH_IMAGE_MODEL`, `GEMINI_PRO_IMAGE_MODEL`. Cần `pip install google-genai pillow` cho Gemini. Luôn tạo logo nền trắng. Sau khi tạo, hỏi người dùng có muốn xem preview HTML không.

### CIP – bộ nhận diện doanh nghiệp
Dữ liệu: 50 hạng mục, 20 style, 20 ngành, 20 bối cảnh mockup.

```bash
python3 scripts/cip/search.py "tech startup" --cip-brief -b "BrandName"
python3 scripts/cip/search.py "business card letterhead" --domain deliverable   # deliverable | style | industry | mockup; --all để tìm mọi domain
python3 scripts/cip/generate.py --brand "TopGroup" --logo logo.png --deliverable "business card" --industry consulting
python3 scripts/cip/generate.py --brand "TopGroup" --logo logo.png --industry consulting --set
python3 scripts/cip/generate.py --brand "TopGroup" --logo logo.png --deliverable "business card" --model pro
python3 scripts/cip/generate.py --brand "TechFlow" --deliverable "business card" --no-logo-prompt
python3 scripts/cip/render-html.py --brand "TopGroup" --industry consulting --images ./cip-output
```

Cờ khác của `cip/generate.py`: `--deliverables` (danh sách phẩy), `--style`, `--mockup`, `--output`, `--ratio`, `--prompt-only`, `--json`. Model: `flash` (gemini-2.5-flash-image, mặc định) hoặc `pro` (gemini-3-pro-image). Key: `GEMINI_API_KEY` hoặc `GOOGLE_API_KEY`. Chưa có logo thì làm logo trước.

### Icon SVG
Dùng `gemini-3.1-pro-preview` sinh SVG dạng văn bản. 15 style: outlined, filled, duotone, thin, bold, rounded, sharp, flat, gradient, glassmorphism, pixel, hand-drawn, isometric, glyph, animated-ready. 12 nhóm: navigation, action, communication, media, file, user, commerce, data, development, social, weather, map.

```bash
python3 scripts/icon/generate.py --prompt "settings gear" --style outlined
python3 scripts/icon/generate.py --prompt "shopping cart" --style filled --color "#6366F1"
python3 scripts/icon/generate.py --name "dashboard" --category navigation --style duotone
python3 scripts/icon/generate.py --prompt "cloud upload" --batch 4 --output-dir ./icons
python3 scripts/icon/generate.py --prompt "user profile" --sizes "16,24,32,48" --output-dir ./icons
```

Cờ khác: `--size` (mặc định 24), `--viewbox` (24), `--output`, `--list-styles`, `--list-categories`.

### Slides (trong `design`)
Bài trình bày HTML dùng Chart.js, design token và công thức copywriting. Đọc `references/slides-create.md`, `slides-layout-patterns.md`, `slides-html-template.md`, `slides-copywriting-formulas.md`, `slides-strategies.md`.

### Ảnh social
HTML/CSS → chụp màn hình. Quy trình: phân tích → đưa 3–5 ý tưởng cho người dùng chọn → thiết kế (brand → design-system → ui-ux-pro-max) → xuất PNG đúng kích thước bằng Chrome headless/Playwright/Puppeteer (2x nếu được) → mở ảnh kiểm tra → báo cáo vào `plans/reports/` → sắp xếp file.

| Nền tảng | Kích thước | Nền tảng | Kích thước |
|---|---|---|---|
| IG Post | 1080×1080 | FB Post | 1200×630 |
| IG Story | 1080×1920 | X Post | 1200×675 |
| IG Carousel | 1080×1350 | LinkedIn | 1200×627 |
| YT Thumbnail | 1280×720 | Pinterest | 1000×1500 |

## 2. `brand`

Giọng thương hiệu, nhận diện hình ảnh, khung thông điệp, quản lý tài sản, kiểm tra nhất quán. Lệnh con: `update` (đọc `references/update.md`): hỏi tên theme, màu chính/phụ/nhấn kèm hex, font… rồi đồng bộ.

```bash
node scripts/inject-brand-context.cjs [--json]      # rút ngữ cảnh brand để đưa vào prompt
node scripts/validate-asset.cjs <asset> [--json]    # kiểm tra tên, kích thước, định dạng tài sản
node scripts/extract-colors.cjs --palette           # in bảng màu brand
node scripts/extract-colors.cjs <ảnh> [--brand-file f] [--json]  # so màu ảnh với bảng màu
node scripts/sync-brand-to-tokens.cjs [--dry-run] [--force] [--config f]
```

Luồng đồng bộ: `docs/brand-guidelines.md` (nguồn chân lý) → `assets/design-tokens.json` → `assets/design-tokens.css`. Lệnh sync **dừng lại** nếu phát hiện token, biến `:root`, `@theme` Tailwind v4 hay theme Tailwind có sẵn; chỉ chạy lại với `--force` khi chắc chắn đó là file do lần sync trước tạo ra. Template khởi đầu: `templates/brand-guidelines-starter.md`. Tài liệu: voice-framework, visual-identity, messaging-framework, consistency-checklist, brand-guideline-template, asset-organization, color-palette-management, typography-specifications, logo-usage-rules, approval-checklist.

## 3. `design-system`

Kiến trúc token 3 lớp: **primitive** (giá trị thô, `--color-blue-600: #2563EB`) → **semantic** (vai trò, `--color-primary: var(--color-blue-600)`) → **component** (`--button-bg: var(--color-primary)`).

```bash
node scripts/generate-tokens.cjs --config tokens.json -o tokens.css [-f css|tailwind]
node scripts/validate-tokens.cjs --dir src/ [--fix] [-i <thư mục bỏ qua>]   # tìm hex và px cứng
python scripts/search-slides.py "investor pitch" [-d strategy|layout|copy|chart] [--all] [--json]
python scripts/search-slides.py "problem slide" --context --position 2 --total 9 [--prev-emotion frustration]
python scripts/fetch-background.py [slide_type] [--list] [--css] [--json] [--colors] [--all]
python scripts/generate-slide.py --json slides.json -o deck.html   # hoặc --demo
python scripts/html-token-validator.py [files] [-t slides|infographics|all] [-v] [--colors] [--fix]
```

Dữ liệu ra quyết định cho slide (`data/`): slide-strategies (15 cấu trúc deck + cung cảm xúc), slide-layouts (25 layout), slide-layout-logic, slide-typography, slide-color-logic, slide-backgrounds (ảnh Pexels tuyển sẵn, không cần API), slide-copy (25 công thức PAS, AIDA, FAB), slide-charts. Template: `templates/design-tokens-starter.json`. Tài liệu: token-architecture, primitive/semantic/component-tokens, component-specs, states-and-variants, tailwind-integration.

Mẫu spec component: mỗi thuộc tính (nền, chữ, viền, bóng) có giá trị cho Default, Hover, Active, Disabled.

## 4. `ui-styling`

shadcn/ui (Radix + Tailwind), Tailwind utility-first, và thiết kế dạng canvas (poster, ấn phẩm; font ở `canvas-fonts/`).

```bash
npx shadcn@latest init
npx shadcn@latest add button card dialog form
python scripts/shadcn_add.py button card dialog [--all] [--overwrite] [--dry-run] [--list] [--project-root P]
python scripts/tailwind_config_gen.py --framework react|vue|svelte|nextjs [--js] [--output F] \
  --colors brand:#3b82f6 --fonts "sans:Inter,system-ui" [--spacing navbar:4rem] [--breakpoints 3xl:1920px] [--plugins] [--validate-only] [--force]
```

Chỉ Tailwind với Vite: `npm install -D tailwindcss @tailwindcss/vite`, thêm plugin `tailwindcss()` vào `vite.config.ts`, và `@import "tailwindcss";` trong CSS. Tài liệu: shadcn-components, shadcn-theming (dark mode với next-themes), shadcn-accessibility, tailwind-utilities, tailwind-responsive, tailwind-customization, canvas-design-system.

## 5. `slides`

Lệnh con `create` (đọc `references/create.md`). Tài liệu: layout-patterns, html-template, copywriting-formulas, slide-strategies. Định tuyến: lấy từ đầu tiên của tham số làm lệnh con, nạp file tham chiếu tương ứng, chạy với phần còn lại.

## 6. `banner-design`

Tự chứa, không cần script. Quy trình: hỏi mục đích, nền tảng/kích thước, nội dung, brand, style, số phương án (mặc định 3) → đọc `references/banner-sizes-and-styles.md` (22 style) → dựng 2–3 hướng nghệ thuật bằng HTML/CSS đúng kích thước → xuất PNG bằng công cụ chụp có sẵn (không có thì giao HTML và ghi rõ "chưa xuất PNG") → trình bày cạnh nhau và lặp lại.

| Nền tảng | Loại | Kích thước |
|---|---|---|
| Facebook | Cover | 820×312 |
| Twitter/X | Header | 1500×500 |
| LinkedIn | Personal | 1584×396 |
| YouTube | Channel art | 2560×1440 |
| Instagram | Story / Post | 1080×1920 / 1080×1080 |
| Google Ads | Medium Rectangle / Leaderboard | 300×250 / 728×90 |
| Website | Hero | 1920×600–1080 |

Luật: nội dung quan trọng nằm trong 70–80% trung tâm; một CTA, góc dưới phải, cao ≥44px; tối đa 2 font, chữ thân ≥16px, tiêu đề ≥32px; chữ dưới 20% diện tích với quảng cáo; in ấn 300 DPI, CMYK, bleed 3–5mm; prompt tạo ảnh không chứa chữ để chữ vẫn sửa được trong HTML. Đặt tên file: `assets/banners/{campaign}/{style}-{rộng}x{cao}.png`.

## 7. Quy trình phối hợp

**Gói thương hiệu hoàn chỉnh:** Logo (`logo/generate.py`) → CIP (`cip/generate.py --logo …`) → Slides (`slides-create.md`).

**Design system mới:** brand (màu, font, giọng) → design-system (token nhiều lớp) → ui-styling (Tailwind, shadcn/ui), dùng toolkit này để chọn style/màu/font ban đầu.
