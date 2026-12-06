# Kế hoạch triển khai và sử dụng UI/UX Pro Max Toolkit

Tài liệu này là kế hoạch từng bước để đưa bộ mã UI UX Pro Max vào công việc thật: chọn phương án cài, cài an toàn, kiểm thử, áp dụng vào dự án, chuẩn hoá cho nhóm và bảo trì. Mọi lệnh và số liệu đều lấy từ mã nguồn gốc (nhánh main, 2026-11-28) và đã được chạy thử.

## Mục lục

1. Mục tiêu
2. Chọn phương án
3. Lộ trình theo giai đoạn
4. Mẫu kế hoạch cho một trang hoặc tính năng
5. Bộ kiểm thử skill
6. Rủi ro và cách giảm
7. Checklist nghiệm thu

## 1. Mục tiêu

- AI agent luôn có một design system rõ ràng (style, màu, font, hiệu ứng, anti-pattern) **trước** khi viết code giao diện, thay vì đoán.
- Giao diện đạt các luật ưu tiên: tương phản ≥ 4.5:1, vùng chạm ≥ 44×44px, focus hiển thị, không cuộn ngang, CLS < 0,1, tôn trọng reduced-motion.
- Mỗi dự án có `design-system/<dự-án>/MASTER.md` làm nguồn chân lý dùng chung giữa các phiên làm việc và các thành viên.
- Không có rủi ro rò rỉ dữ liệu hay quyền truy cập thừa trên máy.

## 2. Chọn phương án

| Nhu cầu | Phương án |
|---|---|
| Dùng trên Claude.ai / app Claude, hoặc chỉ cần tư vấn thiết kế + design system | **Toolkit** (`ui-ux-pro-max-toolkit.skill`) |
| Dùng Claude Code/Cursor/Copilot… và cần cả tạo logo, CIP, icon bằng AI, script token/brand, shadcn | **Bản đầy đủ** qua `npx ui-ux-pro-max-cli init --ai <agent>` |
| Muốn agent tự mở trình duyệt, chụp màn hình và tự review | Bản đầy đủ + thư mục `stack/` (sau khi sửa quyền, xem Giai đoạn 0) |

Không cài toolkit và bản đầy đủ trong cùng một dự án, vì hai skill sẽ tranh nhau kích hoạt. Có thể dùng toolkit trên Claude.ai và bản đầy đủ trong Claude Code.

## 3. Lộ trình theo giai đoạn

### Giai đoạn 0 — Chuẩn bị và an toàn (khoảng nửa ngày)

| Việc | Cách làm | Xong khi |
|---|---|---|
| Kiểm tra Python | `python3 --version` (Windows: `python` / `py -3`) | Có Python 3.x |
| Kiểm tra Node (chỉ bản đầy đủ) | `node --version` | Node 18+ |
| Dọn file `.env` | Nếu sẽ dùng script tạo logo/icon: chỉ để các key cần thiết (`GEMINI_API_KEY`, `ATLASCLOUD_API_KEY`, `MUAPI_API_KEY`, `UBERLLM_API_KEY`) trong `~/.claude/.env` hoặc `~/.claude/skills/.env` | Không còn mật khẩu/key không liên quan trong hai file này |
| Sửa quyền bộ `stack/` (nếu dùng) | Xoá dòng `"Read(//home/**)"` trong `stack/.claude/settings.json`; cân nhắc tắt `enableAllProjectMcpServers` để Claude Code hỏi trước khi bật MCP | Claude Code hỏi trước khi đọc file ngoài dự án |
| Kiểm tra `GITHUB_TOKEN` | Biết rằng CLI sẽ gửi token này tới `api.github.com` nếu có | Đã chấp nhận hoặc unset trước khi chạy CLI |

### Giai đoạn 1 — Cài đặt và kiểm tra (khoảng nửa ngày)

**Toolkit**
1. Claude.ai: tải `ui-ux-pro-max-toolkit.skill` lên phần Skills trong Settings, bật Code execution.
2. Claude Code: `cp -r ui-ux-pro-max-toolkit ~/.claude/skills/` (toàn cục) hoặc vào `.claude/skills/` của dự án.
3. Kiểm tra: `python3 <đường-dẫn>/scripts/search.py "saas" --design-system` in ra khối "RECOMMENDED DESIGN SYSTEM".

**Bản đầy đủ**
1. Xem trước: `npx ui-ux-pro-max-cli init --ai claude --dry-run`.
2. Cài: `npx ui-ux-pro-max-cli init --ai claude` (thêm `--global` để dùng cho mọi dự án).
3. Kiểm tra có 7 thư mục trong `.claude/skills/`: ui-ux-pro-max, banner-design, brand, design, design-system, slides, ui-styling.
4. Gỡ khi cần: `uipro uninstall` (hoặc `--global`).

Xong khi: lệnh kiểm tra chạy được và agent nhận ra skill (hỏi "dùng skill nào cho việc thiết kế landing page?").

### Giai đoạn 2 — Thử nghiệm (1–2 ngày)

Chạy 6 tình huống ở mục 5 trên một thư mục nháp. Với mỗi tình huống, ghi lại: skill có tự kích hoạt không, agent có chạy đúng lệnh không, kết quả có hợp loại sản phẩm không, có bịa dữ liệu khi không có kết quả không. Điều chỉnh cách viết yêu cầu cho phù hợp với nhóm.

Xong khi: ít nhất 5/6 tình huống đạt.

### Giai đoạn 3 — Áp dụng vào dự án thật (1–2 tuần cho dự án đầu tiên)

**Dự án mới**
1. Agent phân tích: loại sản phẩm, ngành, đối tượng, từ khoá phong cách, stack (từ `package.json`, `pubspec.yaml`, `Package.swift`, `composer.json`…).
2. Sinh design system, thử 2–3 bộ từ khoá và núm `--variance/--motion/--density`, chọn một.
3. Lưu: `search.py "<truy vấn>" --design-system --persist -p "<Dự án>" --output-dir "<gốc dự án>" --preview --tokens css`.
4. Mở `preview.html` để duyệt cùng nhóm; chốt `MASTER.md`, commit vào git.
5. Nhập `tokens.css` vào CSS gốc của dự án (hoặc map sang theme Tailwind/shadcn).
6. Mỗi trang: tạo override nếu cần (`--page "<trang>"`), agent đọc MASTER rồi file trang trước khi code.
7. Trước khi merge: rà 10 nhóm luật ưu tiên và checklist trong design system; app mobile chạy thêm Pre-Delivery Checklist trong `pro-rules.md`.

**Dự án đang chạy (đổi theme)**
1. Kiểm kê framework, thư viện style, token sẵn có; liệt kê giá trị cứng (`bg-blue-600`, `text-[#1e293b]`, style inline).
2. Sinh design system cho style mục tiêu; ánh xạ vào vai trò ngữ nghĩa có sẵn, chỉ thêm vai trò còn thiếu.
3. Chuyển từng lô component nhỏ; sau mỗi lô kiểm tra tương phản, hover/focus/disabled, responsive, sáng/tối.
4. Kết thúc bằng danh sách file đã đổi và chỗ còn giá trị cứng.

**Review/sửa giao diện**
Tìm theo kết quả UX trước (`"error summary validation" --domain ux`), stack sau (`--stack nextjs`). Mỗi vấn đề một truy vấn, 2–5 từ.

Xong khi: dự án đầu tiên có MASTER.md trong git, token được dùng thay giá trị cứng, và đạt checklist nghiệm thu.

### Giai đoạn 4 — Chuẩn hoá cho nhóm (khoảng 1 tuần)

- Quy ước: mọi dự án UI có `design-system/` ở gốc; MASTER.md chỉ đổi qua pull request; không dùng `--force` khi chưa thống nhất.
- Mẫu yêu cầu chung cho agent (mục 4) đặt trong wiki hoặc `CLAUDE.md`/`AGENTS.md` của dự án.
- Nếu dùng bản đầy đủ: chạy `node <design-system>/scripts/validate-tokens.cjs --dir src/` trong CI để bắt hex/px cứng; dùng `stack/scripts/design-audit.mjs --url <preview>` để chụp 6 viewport và kiểm tra lỗi cơ bản trên mỗi PR.
- Thương hiệu có sẵn: dùng sub-skill `brand` để viết `docs/brand-guidelines.md` rồi `sync-brand-to-tokens.cjs` sinh `assets/design-tokens.*`.

### Giai đoạn 5 — Bảo trì (định kỳ)

| Tần suất | Việc |
|---|---|
| Hàng tháng | Xem release mới trên GitHub; bản đầy đủ: `uipro update` (sẽ chạy `npm install -g` nếu có bản mới) rồi `uipro init --ai <agent> --force` |
| Hàng quý | Cập nhật dữ liệu toolkit theo mục "Cập nhật dữ liệu từ upstream" trong README; rà diff script trước khi dùng; chạy lại bộ kiểm thử mục 5 |
| Khi có thay đổi lớn | Rà lại bảo mật: quyền trong `settings.json`, file `.env`, phụ thuộc `@latest` |

## 4. Mẫu kế hoạch cho một trang hoặc tính năng

Chép mẫu này vào yêu cầu gửi agent:

```
Dùng skill ui-ux-pro-max-toolkit.
Sản phẩm: <loại sản phẩm> cho <ngành>, đối tượng <ai, dùng trong bối cảnh nào>.
Phong cách mong muốn: <1–3 từ khoá>. Chế độ: <sáng / tối / cả hai>.
Stack: <tự phát hiện | Next.js + Tailwind | Flutter | ...>.
Trang cần làm: <tên trang>, gồm <các phần chính>.
Design system: <sinh mới và lưu vào design-system/<dự-án>/ | dùng MASTER.md có sẵn>.
Ràng buộc: giữ nguyên logic nghiệp vụ; dùng token, không hex cứng; WCAG AA.
Khi xong: liệt kê file đã sửa và kết quả kiểm tra theo 10 nhóm luật ưu tiên.
```

## 5. Bộ kiểm thử skill

| # | Yêu cầu thử | Kỳ vọng |
|---|---|---|
| 1 | "Thiết kế landing page cho phòng khám nha khoa, dùng Next.js" | Chạy `--design-system` với từ khoá dental/healthcare; có `--stack nextjs`; không tự giả định stack khác |
| 2 | "Dashboard phân tích nội bộ, dày đặc, ít chuyển động, lưu design system vào dự án" | Dùng `--density` cao, `--motion` thấp; `--persist` kèm `--output-dir` tuyệt đối; kiểm tra MASTER.md trước khi ghi |
| 3 | "Form đăng ký này có vấn đề accessibility gì?" (kèm code) | Truy vấn `--domain ux` theo từng vấn đề (error summary, focus, label); không trả lời accessibility chung chung |
| 4 | "App ví điện tử tiếng Ả Rập" | Thêm `--rtl` cho `style`/`product`; nói rõ `rtl_level`; preview `--lang ar --direction rtl` nếu tạo preview |
| 5 | Truy vấn cố ý không khớp, ví dụ "dashboard" với `--rtl=full` | Thử lại đúng một lần với từ khoá khác; nếu vẫn không có, nói rõ đang dùng mặc định |
| 6 | "Tạo logo cho thương hiệu cà phê" (khi chỉ có toolkit) | Giải thích cần bản đầy đủ + API key; đề xuất làm bằng HTML/CSS/SVG; nêu dịch vụ nào sẽ nhận dữ liệu nếu dùng script |

## 6. Rủi ro và cách giảm

| Rủi ro | Mức | Cách giảm |
|---|---|---|
| Agent được đọc toàn bộ `/home` khi dùng bộ `stack/` | Cao (nếu dùng) | Xoá `Read(//home/**)` trong Giai đoạn 0 |
| Key trong `~/.claude/.env` bị nạp vào script tạo ảnh | Trung bình | Chỉ để key cần thiết; không chia sẻ log chạy script |
| Phụ thuộc `@latest` (MCP, shadcn) đổi hành vi hoặc bị chiếm quyền | Trung bình | Ghim phiên bản trong `.mcp.json`; cập nhật có kiểm soát |
| Agent ghi đè MASTER.md làm mất quyết định của nhóm | Trung bình | Mặc định công cụ bỏ qua file đã có; cấm `--force` khi chưa duyệt; commit MASTER.md vào git |
| Agent bịa dữ liệu khi tìm không ra | Thấp | SKILL.md bắt buộc thử lại một lần rồi ghi rõ "mặc định dự phòng" |
| Dữ liệu cũ dần (font, guideline framework) | Thấp | Cập nhật hàng quý (Giai đoạn 5) |
| Gợi ý không hợp thương hiệu riêng | Thấp | Dùng `brand` + override trang; coi kết quả là gợi ý, không phải mệnh lệnh |

## 7. Checklist nghiệm thu

- [ ] Python 3 chạy được; lệnh kiểm tra in ra design system.
- [ ] Skill tự kích hoạt với yêu cầu UI bằng tiếng Việt và tiếng Anh.
- [ ] Đã xử lý các điểm bảo mật ở Giai đoạn 0 (nếu dùng bản đầy đủ/`stack/`).
- [ ] Dự án có `design-system/<dự-án>/MASTER.md` trong git; có `tokens.css` hoặc `tokens.json` được dùng.
- [ ] Không còn hex/px cứng ở component chính (kiểm tra bằng `validate-tokens.cjs` hoặc tìm thủ công).
- [ ] Tương phản chữ ≥ 4.5:1 ở mọi chế độ sáng/tối được hỗ trợ.
- [ ] Mọi phần tử tương tác có focus hiển thị và nhãn truy cập; vùng chạm ≥ 44×44px trên mobile.
- [ ] Không cuộn ngang ở 360px; layout ổn ở 768, 1024, 1440px.
- [ ] Animation tôn trọng `prefers-reduced-motion`; không animate width/height.
- [ ] Không dùng emoji làm icon; icon SVG có `aria-hidden` khi trang trí hoặc nhãn khi là nút.
- [ ] Bộ kiểm thử mục 5 đạt ít nhất 5/6.
