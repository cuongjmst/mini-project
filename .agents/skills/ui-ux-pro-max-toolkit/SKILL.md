---
name: ui-ux-pro-max-toolkit
description: "Bộ công cụ thiết kế UI/UX tự chứa từ mã nguồn UI UX Pro Max: tìm kiếm offline 80 style, 194 loại sản phẩm kèm bảng màu và luật suy luận, 74 cặp font, 1.934 Google Fonts, 141 UX guideline, icon, GSAP, biểu đồ và 23 stack (React, Next.js, Vue, Svelte, Angular, Laravel, SwiftUI, Flutter, React Native, Compose, Tailwind, shadcn, WPF, PySide6...). Sinh design system (pattern, style, màu, font, anti-pattern, checklist), xuất token DTCG/CSS, lưu MASTER.md, preview HTML, hỗ trợ RTL. Dùng bất cứ khi nào người dùng thiết kế, xây, sửa, review hoặc đổi theme giao diện (landing page, dashboard, app mobile, component, màu, font, accessibility, animation, responsive, dark mode) kể cả khi không nhắc tên skill; và khi hỏi về cài đặt CLI uipro, sub-skill logo/CIP/slides/banner/brand hay độ an toàn của bộ mã. Use for any UI/UX design, design system, palette, typography, UX review or retheme task."
license: MIT (dữ liệu và script gốc từ nextlevelbuilder/ui-ux-pro-max-skill, xem LICENSE-upstream.txt)
---

# UI/UX Pro Max Toolkit

Skill này gói phần lõi của UI UX Pro Max (công cụ tìm kiếm + toàn bộ dữ liệu) thành một thư mục tự chứa. Nó chạy bằng Python 3 thuần (chỉ thư viện chuẩn), không gọi mạng, không cần cài gì thêm. Phần còn lại của dự án gốc (CLI cài đặt, 6 sub-skill brand/design/design-system/ui-styling/slides/banner-design, bộ "stack" cho Claude Code) được mô tả trong `references/` để trả lời đúng khi người dùng hỏi.

## Bản đồ tài nguyên

| Cần gì | Đọc / chạy |
|---|---|
| Tra cứu, sinh design system | `scripts/search.py` (mục "Chạy công cụ" bên dưới) |
| Toàn bộ cờ dòng lệnh, domain, stack, định dạng output | `references/search-engine.md` |
| 141 luật UX đầy đủ theo 10 nhóm | `references/quick-reference.md` (đọc khi cần, đừng nạp hết mỗi lần) |
| Checklist trước khi giao UI app mobile/native | `references/pro-rules.md` |
| Logo, CIP, slides, banner, icon, social photo, brand, token, shadcn | `references/sub-skills.md` |
| Cài/cập nhật/gỡ bằng CLI `uipro`, đường dẫn từng AI agent, lỗi thường gặp | `references/cli-and-install.md` |
| Cảnh báo bảo mật, quyền, API key | `references/security.md` |
| Cấu trúc repo, số liệu dữ liệu, quy trình đóng góp | `references/repo-map.md` |

## Phạm vi

Dùng khi tác vụ thay đổi cách giao diện **trông, cảm nhận, chuyển động hoặc được tương tác**. Bỏ qua cho logic backend thuần, thiết kế API/database, hạ tầng, hay script không có giao diện.

Kết quả tìm kiếm là **khuyến nghị**, không phải mệnh lệnh: không được ghi đè yêu cầu của người dùng hay quy tắc của repo. Không đưa dữ liệu riêng của dự án (tên khách hàng, key, nội dung nội bộ) vào câu truy vấn hay file lưu ra.

Không tự cài phần mềm lên máy người dùng. Nếu thiếu Python, hãy nói cho họ biết và để họ tự cài.

## Chạy công cụ

Đường dẫn script là tương đối so với thư mục chứa SKILL.md này. Giữ thư mục làm việc ở gốc dự án của người dùng và gọi script bằng đường dẫn tuyệt đối có đặt trong ngoặc kép:

```bash
python3 "<SKILL_DIR>/scripts/search.py" "<truy vấn>" --domain <domain>
```

Nếu `python3` không có, thử `python`, rồi `py -3`. Khi dùng `--persist`, `--preview` hoặc `--output-dir`, luôn truyền **đường dẫn tuyệt đối tới gốc dự án**; nếu không, file sẽ bị ghi vào thư mục đang đứng.

## Chọn chế độ tìm kiếm (Query Contract)

Chọn chế độ nhỏ nhất đủ cho yêu cầu:

1. **Dự án/trang mới hoặc định hướng hình ảnh toàn hệ thống** → `--design-system`.
2. **Một vấn đề cụ thể hoặc lỗi một component** → một `--domain` rõ ràng.
3. **Đã biết stack triển khai** → `--stack`; chỉ thêm một lượt tìm domain riêng khi có mối quan tâm thiết kế tách biệt.

Mỗi truy vấn xoay quanh **một ý định chính, 2–5 từ có nghĩa** và một ràng buộc hữu ích (loại sản phẩm, nền tảng, tương tác). Kiểm tra domain trả về, kết quả đứng đầu và độ phù hợp trước khi áp dụng. Nếu rỗng hoặc lạc đề, **thử lại đúng một lần** với truy vấn hẹp hơn hoặc domain/stack rõ ràng. Nếu vẫn thất bại, nói thẳng là không tìm thấy kết quả trong cơ sở dữ liệu và gắn nhãn mọi gợi ý chung là "mặc định dự phòng". **Không bao giờ lưu (`--persist`) kết quả chưa xác minh** và không trình bày kết quả 0 dòng như thể có dữ liệu.

## Quy trình A — Dự án hoặc trang mới

**Bước 1. Phân tích yêu cầu.** Rút ra loại sản phẩm (SaaS, e-commerce, portfolio, dashboard, giải trí, công cụ…), đối tượng và bối cảnh sử dụng, từ khoá phong cách (tối giản, sống động, dark mode…), và **stack**. Phát hiện stack từ dự án: `package.json` (react/next/vue/svelte/nuxt/@angular), `pubspec.yaml` (Flutter), `*.xcodeproj`/`Package.swift` (SwiftUI), `composer.json` (Laravel), `app.json` + `react-native` (React Native). Không phát hiện được mà stack quan trọng thì hỏi. **Không bao giờ tự giả định stack.**

**Bước 2. Sinh design system.**

```bash
python3 "<SKILL_DIR>/scripts/search.py" "<loại sản phẩm> <ngành> <từ khoá>" --design-system -p "Tên dự án"
```

Kết quả gồm: pattern trang (các section, CTA), style, bảng màu đầy đủ theo vai trò (primary, on-primary, background, card, muted, border, destructive, ring…), cặp font kèm link Google Fonts, hiệu ứng chính, những thứ cần tránh, và checklist trước khi giao.

Tuỳ chỉnh bằng ba núm 1–10 (chỉ đi kèm `--design-system`):

| Núm | Thấp (1-3) | Giữa (4-7) | Cao (8-10) |
|---|---|---|---|
| `--variance` | Cân giữa, tối giản | Hiện đại cân bằng | Táo bạo, bất đối xứng (Brutalism, Bento) |
| `--motion` | Vi tương tác nhẹ | Scroll/stagger chuẩn | Biên đạo phức tạp (pin, Flip, SplitText), kèm snippet GSAP |
| `--density` | Thoáng (spacing 24–96px) | Chuẩn (16–64px) | Dày đặc kiểu dashboard (8–32px) |

**Bước 3. Lưu lại (khi người dùng muốn giữ qua nhiều phiên).** Trước tiên kiểm tra `design-system/<slug>/MASTER.md` đã tồn tại chưa và đọc nó. Lệnh lưu:

```bash
python3 "<SKILL_DIR>/scripts/search.py" "<truy vấn>" --design-system --persist -p "Tên dự án" --output-dir "<gốc dự án>" [--page "dashboard"] [--preview] [--tokens dtcg|css]
```

Tạo ra `design-system/<slug>/MASTER.md` (nguồn chân lý), `pages/<trang>.md` nếu có `--page`, `preview.html` nếu có `--preview`, `tokens.json` (và `tokens.css` nếu `--tokens css`). File đã có sẽ bị **bỏ qua**; chỉ dùng `--force` khi người dùng cho phép rõ ràng.

Khi dựng một trang cụ thể: đọc `MASTER.md`, rồi kiểm tra `pages/<trang>.md`; nếu có thì luật của trang **ghi đè** Master.

**Bước 4. Bổ sung theo domain** (chỉ khi cần):

| Nhu cầu | Domain | Ví dụ |
|---|---|---|
| Pattern theo loại sản phẩm | `product` | `"entertainment social"` |
| Thêm lựa chọn style | `style` | `"glassmorphism dark"` |
| Bảng màu | `color` | `"entertainment vibrant"` |
| Cặp font | `typography` | `"playful modern"` |
| Từng Google Font | `google-fonts` | `"sans serif popular variable"` |
| Biểu đồ | `chart` | `"real-time dashboard"` |
| UX best practice | `ux` | `"error summary validation"` |
| Cấu trúc landing | `landing` | `"hero social-proof"` |
| Icon | `icons` | `"decorative icon aria hidden"` |
| Preset GSAP | `gsap` | `"scroll reveal stagger"` |
| Hiệu năng React/Next | `react` | `"rerender memo list"` |
| Guideline app/native | `web` | `"accessibilityLabel touch safe-areas"` |

Bỏ `--domain` thì công cụ tự đoán, nhưng có thể nhầm (ví dụ "font" khớp cả `typography` lẫn `google-fonts`). Kết quả lạc đề thì truyền domain rõ ràng.

**Bước 5. Hướng dẫn theo stack:**

```bash
python3 "<SKILL_DIR>/scripts/search.py" "<từ khoá>" --stack <stack>
```

Stack: `react`, `nextjs`, `vue`, `svelte`, `astro`, `nuxtjs`, `nuxt-ui`, `angular`, `laravel`, `swiftui`, `react-native`, `flutter`, `jetpack-compose`, `html-tailwind`, `shadcn`, `threejs`, `javafx`, `wpf`, `winui`, `avalonia`, `uno`, `uwp`, `pyside6-qss`.

**Bước 6. Triển khai, rồi kiểm tra trước khi giao.** Tổng hợp design system + các lượt tìm bổ sung rồi mới viết code. Trước khi giao, rà theo bảng ưu tiên bên dưới và checklist trong output design system; với app mobile/native, đọc `references/pro-rules.md` và chạy hết Pre-Delivery Checklist trong đó.

## Quy trình B — Sửa hoặc review giao diện có sẵn

Tìm theo **kết quả UX quan sát được trước, stack sau**. Ví dụ với lỗi bố cục chữ và component gọn: `"orphan heading line balance" --domain ux`, `"badge chip label wraps" --domain ux`, `"live badge count screen reader" --domain ux`, `"rapid chip animation interrupted" --domain ux`; sau khi chọn được guideline UX, mới tìm riêng phần triển khai như `"chip badge overflow nowrap" --stack html-tailwind`. Không thay lượt tìm kết quả UX bằng từ khoá framework.

Bảng tra nhanh vấn đề → mục trong `references/quick-reference.md`:

| Vấn đề | Mục và luật |
|---|---|
| Tương phản dark mode | §6 `color-dark-mode`, `color-accessible-pairs` |
| Animation không tự nhiên | §7 `spring-physics`, `easing`, `exit-faster-than-enter` |
| Form khó dùng | §8 `inline-validation`, `error-clarity`, `focus-management` |
| Điều hướng rối | §9 `nav-hierarchy`, `bottom-nav-limit`, `back-behavior` |
| Vỡ layout màn nhỏ | §5 `mobile-first`, `breakpoint-consistency` |
| Giật, chậm | §3 `virtualize-lists`, `main-thread-budget`, `debounce-throttle` |
| Không chốt được style/màu | Chạy lại `--design-system` với từ khoá khác |

## Quy trình C — Đổi theme cho app đang chạy

1. **Kiểm kê:** phiên bản framework và thư viện style, route, component, file style, token theme hiện có; tìm giá trị cứng như `bg-blue-600`, `text-[#1e293b]`, style inline.
2. **Ánh xạ:** dùng lại vai trò ngữ nghĩa có sẵn (`background`, `surface`, `foreground`, `primary`, `border`, `ring`…); thêm vai trò thiếu theo quy ước của đúng phiên bản thư viện đang cài, không dựng hệ theme song song.
3. **Chuyển đổi:** thay giá trị cứng bằng token theo từng lô component nhỏ. Chỉ đổi token sẽ không ảnh hưởng tới chỗ không dùng token.
4. **Xác minh sau mỗi lô:** tương phản chữ/UI, trạng thái hover/focus/disabled, responsive, và mọi chế độ sáng/tối được hỗ trợ.
5. **Báo cáo:** liệt kê file đã sửa và chỗ còn giá trị cứng. Giữ nguyên cấu trúc component, hành vi và logic nghiệp vụ.

## Quy trình D — Accessibility và RTL

**Accessibility:** tìm từng kết quả quan sát được một, bằng thuật ngữ rõ ràng. Tìm kết quả ngữ nghĩa trước (`"error summary validation" --domain ux`), rồi domain component nếu cần (`"icon button accessible label" --domain icons`), cuối cùng mới tới stack. Truy vấn hữu ích khác: `"focus not obscured"`, `"dragging movements"`, `"accessible authentication"` (đều `--domain ux`). Không chấp nhận kết quả accessibility chung chung cho một tương tác hay tiêu chí WCAG cụ thể.

**RTL** (tiếng Ả Rập, Do Thái, Ba Tư, Urdu, hoặc khi có `dir="rtl"`): thêm `--rtl` vào lượt tìm `style` và `product`, rồi tôn trọng `rtl_level` trả về. `full` không cần làm lại hướng; `partial` lật được nhưng phải kiểm tra từng component (icon, carousel, đường chuyển động, biểu đồ); `caveats` nghĩa là style/sản phẩm mã hoá hướng đọc, phải nói rõ trước khi đề xuất và đưa phương án lật được nếu cần RTL nghiêm ngặt. `--rtl=full` chỉ giữ dòng an toàn nhất (ví dụ `"swiss grid" --domain style --rtl=full`); `--rtl` trơn giữ mọi mức. Với preview, thêm `--lang ar --direction rtl`.

## Bảng ưu tiên 10 nhóm luật

Làm theo thứ tự 1→10. Chi tiết từng luật nằm ở `references/quick-reference.md`.

| # | Nhóm | Mức | Domain | Bắt buộc có | Tránh |
|---|---|---|---|---|---|
| 1 | Accessibility | CRITICAL | `ux` | Tương phản 4.5:1, alt text, điều hướng bàn phím, aria-label | Bỏ focus ring, nút chỉ có icon mà không có nhãn |
| 2 | Chạm & tương tác | CRITICAL | `ux` | Vùng chạm ≥44×44px, cách nhau ≥8px, phản hồi khi tải | Chỉ dựa vào hover, đổi trạng thái tức thì 0ms |
| 3 | Hiệu năng | HIGH | `ux` | WebP/AVIF, lazy load, giữ chỗ (CLS < 0.1) | Layout thrashing, dịch chuyển bố cục |
| 4 | Chọn style | HIGH | `style`, `product` | Hợp loại sản phẩm, nhất quán, icon SVG (không emoji) | Trộn flat và skeuomorphic tuỳ tiện, emoji làm icon |
| 5 | Layout & responsive | HIGH | `ux` | Breakpoint mobile-first, viewport meta, không cuộn ngang | Container px cố định, chặn zoom |
| 6 | Chữ & màu | MEDIUM | `typography`, `color` | Cỡ gốc 16px, line-height 1.5, token màu ngữ nghĩa | Chữ thân < 12px, xám trên xám, hex cứng trong component |
| 7 | Animation | MEDIUM | `ux`, `gsap` | Thời lượng theo ngữ cảnh, chuyển động có ý nghĩa | Một thời lượng cho mọi thứ, animate width/height, bỏ qua reduced-motion |
| 8 | Form & phản hồi | MEDIUM | `ux` | Nhãn hiển thị, lỗi cạnh ô nhập, helper text | Chỉ dùng placeholder làm nhãn, gom lỗi lên đầu |
| 9 | Điều hướng | HIGH | `ux` | Back dự đoán được, bottom nav ≤5 mục, deep link | Nav quá tải, back hỏng |
| 10 | Biểu đồ & dữ liệu | LOW | `chart` | Chú giải, tooltip, màu dễ phân biệt | Chỉ dùng màu để truyền nghĩa |

## Định dạng output

`--design-system` hỗ trợ `-f ascii` (mặc định), `-f markdown`, `--json` (đầy đủ, gồm trạng thái lưu) và `--tokens dtcg|css`. Output dạng chữ cắt trường dài ở 300 ký tự; cần đầy đủ thì dùng `--json` hoặc `--full`. Số kết quả cho `--domain`/`--stack`: `-n 1..20`.

## Các yêu cầu ngoài lõi tìm kiếm

- **Logo, CIP, slides, banner, icon, ảnh social, brand guideline, token CSS, shadcn/Tailwind:** đọc `references/sub-skills.md`. Các script tạo ảnh bằng AI không nằm trong gói này; chúng cần bản cài đầy đủ của dự án gốc và API key của người dùng. Khi không có, vẫn làm được bằng HTML/CSS và dữ liệu style/màu/font của gói này.
- **Cài đặt, cập nhật, gỡ, lỗi CLI:** đọc `references/cli-and-install.md`.
- **Hỏi về an toàn, quyền truy cập, API key:** đọc `references/security.md` và nói rõ các điểm cần lưu ý.
- **Đóng góp, cấu trúc repo, số liệu:** đọc `references/repo-map.md`.
