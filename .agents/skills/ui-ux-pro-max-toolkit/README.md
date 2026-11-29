# UI/UX Pro Max Toolkit

Một skill tự chứa, đóng gói phần lõi của dự án mã nguồn mở [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) (MIT) để AI agent (Claude, Cursor, Copilot, Codex…) có "bộ não thiết kế": tra cứu style, bảng màu, font, luật UX và hướng dẫn theo framework, rồi sinh ra một design system hoàn chỉnh trước khi viết code giao diện.

Toolkit chạy hoàn toàn offline bằng Python 3 thuần, không cần cài thư viện, không gọi mạng, và chỉ có khoảng 50 file nên tải lên được Claude.ai (repo gốc có 895 file, vượt giới hạn 200 file).

## Mục lục

1. [Toolkit làm được gì](#toolkit-làm-được-gì)
2. [So với repo gốc](#so-với-repo-gốc)
3. [Yêu cầu](#yêu-cầu)
4. [Cài đặt](#cài-đặt)
5. [Cách dùng](#cách-dùng)
6. [Lệnh tham khảo nhanh](#lệnh-tham-khảo-nhanh)
7. [Dữ liệu đi kèm](#dữ-liệu-đi-kèm)
8. [Cấu trúc thư mục](#cấu-trúc-thư-mục)
9. [Bảo mật](#bảo-mật)
10. [Giới hạn](#giới-hạn)
11. [Cập nhật dữ liệu từ upstream](#cập-nhật-dữ-liệu-từ-upstream)
12. [Xử lý sự cố](#xử-lý-sự-cố)
13. [Giấy phép và ghi công](#giấy-phép-và-ghi-công)

## Toolkit làm được gì

**Sinh design system từ một câu mô tả.** Ví dụ "fintech banking app dark" cho ra: pattern trang (thứ tự section, vị trí CTA), style phù hợp, bảng màu 16 vai trò kèm biến CSS (`--color-primary`, `--color-on-primary`, `--color-background`, `--color-ring`…), cặp font kèm link Google Fonts, hiệu ứng chính, những thứ ngành đó nên tránh, và checklist trước khi giao.

**Tinh chỉnh bằng ba núm 1–10:** `--variance` (tối giản ↔ táo bạo), `--motion` (nhẹ ↔ biên đạo phức tạp, kèm snippet GSAP), `--density` (thoáng ↔ dày đặc kiểu dashboard).

**Lưu cho cả dự án:** `design-system/<dự-án>/MASTER.md` làm nguồn chân lý, `pages/<trang>.md` để ghi đè theo trang, `preview.html` để xem trực quan, và `tokens.json`/`tokens.css` (chuẩn W3C DTCG hoặc biến CSS).

**Tra cứu theo chuyên đề:** 12 domain (style, product, color, typography, google-fonts, landing, chart, ux, icons, gsap, react, web) và 23 stack (React, Next.js, Vue, Nuxt, Nuxt UI, Svelte, Astro, Angular, Laravel, SwiftUI, React Native, Flutter, Jetpack Compose, HTML+Tailwind, shadcn/ui, Three.js, JavaFX, WPF, WinUI, Avalonia, Uno, UWP, PySide6/QSS).

**Hỗ trợ RTL** (Ả Rập, Do Thái, Ba Tư, Urdu) với mức tương thích `full`/`partial`/`caveats` cho từng style và loại sản phẩm.

**Quy trình cho agent:** hướng dẫn agent phân tích yêu cầu, phát hiện stack từ dự án, chọn chế độ tìm kiếm nhỏ nhất đủ dùng, thử lại đúng một lần khi không có kết quả, không bịa dữ liệu, rồi kiểm tra theo 10 nhóm luật ưu tiên (accessibility → chạm → hiệu năng → style → layout → chữ/màu → animation → form → điều hướng → biểu đồ). Có sẵn quy trình đổi theme cho app đang chạy và quy trình review/sửa giao diện.

**Trả lời đúng về hệ sinh thái UI UX Pro Max:** cách cài bằng CLI `uipro` cho 25 AI agent, 6 sub-skill (brand, design, design-system, ui-styling, slides, banner-design) với đầy đủ lệnh và cờ, lỗi thường gặp, và các lưu ý bảo mật.

## So với repo gốc

| | Repo gốc | Toolkit này |
|---|---|---|
| Số file | 895 | ~50 |
| Tải lên Claude.ai | Không (vượt 200 file) | Được |
| Công cụ tìm kiếm + toàn bộ dữ liệu | Có | Có (giống hệt bản gốc) |
| CLI cài cho nhiều agent | Có | Không (có tài liệu hướng dẫn) |
| 6 sub-skill (logo, CIP, slides, banner, icon, brand, token, shadcn) | Có | Không kèm script; có tài liệu đầy đủ để dùng khi đã cài bản gốc |
| Gallery Next.js, dự án mẫu, bộ `stack/` | Có | Không |
| Test, CI, công cụ làm mới dữ liệu | Có | Không |
| SKILL.md | Tiếng Anh, chỉ lõi | Tiếng Việt, gộp lõi + điều hướng toàn hệ sinh thái + bảo mật |

Dữ liệu và 5 script Python lõi được chép nguyên vẹn, không sửa. Đã bỏ `phosphor-icons-upstream.json` (chỉ dùng để kiểm tra dữ liệu khi phát triển, công cụ không đọc lúc chạy) và các thư mục test.

## Yêu cầu

- Python 3.x (chỉ thư viện chuẩn). Kiểm tra: `python3 --version`. Windows dùng `python` hoặc `py -3`.
- Một AI agent hỗ trợ Agent Skills (Claude.ai, Claude Code, Cursor, Copilot, Codex, Gemini CLI…), hoặc dùng trực tiếp từ terminal.

## Cài đặt

**Claude.ai / ứng dụng Claude:** mở phần cài đặt Skills trong Settings, tải lên file `ui-ux-pro-max-toolkit.skill` (hoặc file zip của thư mục), rồi bật skill. Cần bật Code execution.

**Claude Code:**
```bash
# cho một dự án
mkdir -p .claude/skills && cp -r ui-ux-pro-max-toolkit .claude/skills/
# hoặc cho mọi dự án
mkdir -p ~/.claude/skills && cp -r ui-ux-pro-max-toolkit ~/.claude/skills/
```

**Agent khác:** chép thư mục vào thư mục skill của agent đó, ví dụ `.cursor/skills/`, `.agents/skills/` (Codex, Antigravity), `.github/skills/` (Copilot), `.gemini/skills/`.

**Không dùng agent:** giải nén ở đâu cũng được và gọi `python3 ui-ux-pro-max-toolkit/scripts/search.py …`.

Nếu bạn muốn bản đầy đủ có cả sub-skill tạo logo/ảnh: `npx ui-ux-pro-max-cli init --ai claude` (xem `references/cli-and-install.md`). Không nên cài cả hai cùng lúc trong một dự án vì sẽ có hai skill trùng chức năng.

## Cách dùng

Với agent, chỉ cần nói tự nhiên; skill tự kích hoạt khi việc liên quan tới giao diện:

```
Thiết kế landing page cho phòng khám nha khoa, dùng Next.js
Làm dashboard phân tích bán hàng, mật độ dày, dark mode
Review form đăng ký này về accessibility
Đổi theme app React hiện tại sang phong cách Minimalism & Swiss, giữ nguyên logic
Gợi ý cặp font cho thương hiệu mỹ phẩm cao cấp
Giao diện app tiếng Ả Rập cho ví điện tử, cần RTL
```

Agent sẽ: xác định loại sản phẩm, đối tượng và stack → chạy `--design-system` → (nếu bạn muốn) lưu MASTER.md → tra thêm domain/stack khi cần → viết code → kiểm tra trước khi giao.

Mẹo viết yêu cầu: nêu loại sản phẩm + ngành + 1–3 từ khoá phong cách, nêu stack nếu agent không tự thấy, và nói rõ có muốn lưu design system vào dự án hay không.

## Lệnh tham khảo nhanh

Gọi từ gốc dự án, thay `$K` bằng đường dẫn tới thư mục toolkit.

```bash
# Design system
python3 "$K/scripts/search.py" "beauty spa wellness" --design-system -p "Serenity Spa"
python3 "$K/scripts/search.py" "internal analytics dashboard" --design-system --variance 8 --motion 7 --density 8 -p "Ops Console"
python3 "$K/scripts/search.py" "saas" --design-system -f markdown
python3 "$K/scripts/search.py" "saas" --design-system --json

# Lưu vào dự án (luôn truyền đường dẫn tuyệt đối)
python3 "$K/scripts/search.py" "beauty spa" --design-system --persist -p "Serenity Spa" \
  --output-dir "$(pwd)" --page home --preview --tokens css

# Token
python3 "$K/scripts/search.py" "fintech" --design-system --tokens dtcg
python3 "$K/scripts/search.py" "fintech" --design-system --tokens css

# Tra cứu theo domain
python3 "$K/scripts/search.py" "glassmorphism dark" --domain style
python3 "$K/scripts/search.py" "error summary validation" --domain ux -n 3
python3 "$K/scripts/search.py" "playful modern" --domain typography
python3 "$K/scripts/search.py" "scroll reveal stagger" --domain gsap

# Theo stack
python3 "$K/scripts/search.py" "suspense streaming image" --stack nextjs

# RTL
python3 "$K/scripts/search.py" "swiss grid" --domain style --rtl=full
python3 "$K/scripts/search.py" "wallet" --design-system --preview --lang ar --direction rtl
```

Toàn bộ cờ: `references/search-engine.md`.

## Dữ liệu đi kèm

| Hạng mục | Số lượng |
|---|---|
| Style (tìm được / active) | 80 / 51 (tổng 89, gồm 9 deprecated) |
| Loại sản phẩm, bảng màu, luật suy luận ngành | 194 mỗi loại |
| Cặp font | 74 |
| Google Fonts | 1.934 |
| UX guideline | 141 |
| Icon tuyển chọn | 105 |
| Preset GSAP | 20 |
| Loại biểu đồ | 25 |
| Pattern landing | 34 |
| Guideline app/native | 32 |
| Luật hiệu năng React/Next | 44 |
| Stack / guideline stack | 23 / 1.346 |

Số liệu xác minh theo `data/catalog-summary.json` (2026-11-26).

## Cấu trúc thư mục

```
ui-ux-pro-max-toolkit/
├── SKILL.md                    # Hướng dẫn cho agent (điểm vào)
├── README.md                   # Tài liệu này
├── LICENSE-upstream.txt        # Giấy phép MIT của repo gốc
├── scripts/
│   ├── search.py               # Điểm vào dòng lệnh
│   ├── core.py                 # BM25, cấu hình domain/stack, lọc RTL/trạng thái
│   ├── design_system.py        # Sinh design system, persist, token
│   ├── preview.py              # Xuất preview.html
│   └── reasoning_contract.py   # Áp luật suy luận ngành
├── data/
│   ├── *.csv                   # 13 file dữ liệu domain
│   ├── stacks/*.csv            # 23 file guideline stack
│   ├── catalog-summary.json, data-provenance.json, google-font-licenses.json
└── references/
    ├── search-engine.md        # Toàn bộ cờ, domain, stack, output
    ├── quick-reference.md      # 141 luật UX theo 10 nhóm (từ repo gốc)
    ├── pro-rules.md            # Checklist trước khi giao UI app (từ repo gốc)
    ├── sub-skills.md           # 6 sub-skill: lệnh, cờ, quy trình
    ├── cli-and-install.md      # CLI uipro, đường dẫn 25 agent, sự cố
    ├── security.md             # Kết quả rà soát bảo mật, quy tắc cho agent
    └── repo-map.md             # Cấu trúc repo gốc, số liệu, quy trình đóng góp
```

## Bảo mật

Các script trong toolkit chỉ dùng thư viện chuẩn, không mở kết nối mạng, không đọc file bí mật, không chạy lệnh hệ thống; chỉ ghi file khi bạn dùng `--persist`/`--preview`. File `preview.html` tải font từ Google Fonts khi mở trong trình duyệt.

Repo gốc đã được rà soát toàn bộ và trùng khớp từng byte với bản công khai trên GitHub; không có mã độc. Nếu bạn dùng bản đầy đủ, đọc `references/security.md` về: quyền `Read(//home/**)` trong `stack/.claude/settings.json`, việc script tạo logo đọc `~/.claude/.env`, CLI dùng `GITHUB_TOKEN`, và các phụ thuộc `@latest`.

## Giới hạn

- Không kèm script tạo ảnh bằng AI (logo, CIP, icon) và script token/brand của sub-skill; agent sẽ làm bằng HTML/CSS hoặc chỉ bạn cài bản đầy đủ.
- Kết quả là gợi ý dựa trên dữ liệu tuyển chọn, không tự sửa code; agent vẫn cần tổng hợp và kiểm tra.
- Truy vấn quá chung có thể trả 0 kết quả (ví dụ `"dashboard" --domain style --rtl=full`); agent được hướng dẫn thử lại một lần với từ khoá cụ thể hơn.
- Dữ liệu là ảnh chụp ngày 2026-11-28; không tự cập nhật.

## Cập nhật dữ liệu từ upstream

```bash
git clone --depth 1 https://github.com/nextlevelbuilder/ui-ux-pro-max-skill.git /tmp/uupm
cp /tmp/uupm/src/ui-ux-pro-max/scripts/{core,search,design_system,preview,reasoning_contract}.py ui-ux-pro-max-toolkit/scripts/
cp /tmp/uupm/src/ui-ux-pro-max/data/*.csv /tmp/uupm/src/ui-ux-pro-max/data/{catalog-summary,data-provenance,google-font-licenses}.json ui-ux-pro-max-toolkit/data/
cp /tmp/uupm/src/ui-ux-pro-max/data/stacks/*.csv ui-ux-pro-max-toolkit/data/stacks/
cp /tmp/uupm/.claude/skills/ui-ux-pro-max/references/{quick-reference,pro-rules}.md ui-ux-pro-max-toolkit/references/
python3 ui-ux-pro-max-toolkit/scripts/search.py "saas" --design-system   # kiểm tra chạy được
```

Lấy hai file tham chiếu từ `.claude/skills/ui-ux-pro-max/references/`, không lấy `templates/base/quick-reference.md` (đó là template sinh file cho CLI, nội dung khác). Sau khi cập nhật, đối chiếu lại số liệu trong SKILL.md và `references/` với `catalog-summary.json` mới, và rà diff của script trước khi dùng.

## Xử lý sự cố

| Triệu chứng | Cách xử lý |
|---|---|
| `python3: command not found` | Dùng `python` hoặc `py -3`; nếu chưa có, cài Python 3 |
| `No matches` | Đổi từ khoá cụ thể hơn hoặc thêm `--domain` |
| Output bị cắt | Thêm `--json` hoặc `--full` |
| File lưu sai chỗ | Truyền `--output-dir` là đường dẫn tuyệt đối tới gốc dự án |
| `MASTER.md` không được cập nhật | Đó là hành vi bảo vệ; thêm `--force` nếu thực sự muốn ghi đè |
| `BrokenPipeError` khi pipe vào `head` | Vô hại |

## Giấy phép và ghi công

Dữ liệu, script lõi, `quick-reference.md` và `pro-rules.md`: © các tác giả UI UX Pro Max (nextlevelbuilder), giấy phép MIT, xem `LICENSE-upstream.txt`. Dữ liệu Google Fonts kèm thông tin license trong `data/google-font-licenses.json`. SKILL.md và các file trong `references/` (trừ hai file kể trên) được viết mới cho toolkit này dựa trên mã nguồn gốc, cũng phát hành theo MIT.
