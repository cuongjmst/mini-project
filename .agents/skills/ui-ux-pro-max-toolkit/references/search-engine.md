# Tham chiếu công cụ tìm kiếm `scripts/search.py`

## Mục lục
1. Cú pháp và toàn bộ cờ
2. Domain và file dữ liệu
3. Stack và số guideline
4. Design system: thành phần output
5. Lưu trữ (persist), preview, token
6. Cách công cụ xếp hạng
7. Ràng buộc và lỗi thường gặp

## 1. Cú pháp và toàn bộ cờ

```
python3 scripts/search.py "<query>" [cờ...]
```

| Cờ | Rút gọn | Giá trị | Ý nghĩa |
|---|---|---|---|
| `query` | | chuỗi | Truy vấn (bắt buộc) |
| `--domain` | `-d` | xem mục 2 | Tìm trong một domain; bỏ trống thì tự đoán |
| `--stack` | `-s` | xem mục 3 | Tìm guideline của một stack |
| `--max-results` | `-n` | 1–20 | Số kết quả cho domain/stack |
| `--rtl[=LEVEL]` | | `all` (mặc định khi không ghi), `full`, `partial`, `caveats` | Lọc theo mức tương thích RTL; dùng với `style`, `product` |
| `--json` | | | Output JSON đầy đủ |
| `--full` | | | Không cắt trường dài trong output dạng chữ |
| `--design-system` | `-ds` | | Sinh design system hoàn chỉnh |
| `--project-name` | `-p` | chuỗi | Tên dự án (dùng làm slug thư mục khi lưu) |
| `--format` | `-f` | `ascii`, `markdown` | Định dạng design system (bị bỏ qua khi `--json`) |
| `--persist` | | | Lưu `design-system/<slug>/MASTER.md` |
| `--page` | | chuỗi | Tạo thêm `pages/<trang>.md` |
| `--output-dir` | `-o` | đường dẫn | Thư mục gốc để ghi file; luôn truyền đường dẫn tuyệt đối tới gốc dự án |
| `--force` | | | Ghi đè file đã có (chỉ khi người dùng cho phép) |
| `--preview` | | | Ghi `preview.html` tự chứa (cần `--design-system`) |
| `--lang` | | ví dụ `ar`, `he` | Thẻ ngôn ngữ của preview |
| `--direction` | | `ltr`, `rtl` | Hướng chữ của preview |
| `--tokens` | | `dtcg`, `css` | Xuất design token (cần `--design-system`) |
| `--variance` | | 1–10 | Núm độ táo bạo của bố cục |
| `--motion` | | 1–10 | Núm cường độ chuyển động, kèm snippet GSAP |
| `--density` | | 1–10 | Núm mật độ, ghi đè thang `--space-*` |

## 2. Domain và file dữ liệu

| Domain | File | Số dòng | Nội dung |
|---|---|---|---|
| `style` | `styles.csv` | 89 (80 tìm được: 51 active, 29 supplemental; 9 deprecated) | Phong cách hình ảnh, từ khoá, best-for, hỗ trợ sáng/tối, chi phí hiệu năng, rủi ro accessibility, mức RTL |
| `product` | `products.csv` | 194 | Loại sản phẩm → style, pattern landing, gợi ý |
| `color` | `colors.csv` | 194 | Bảng màu theo vai trò, khớp 1:1 với loại sản phẩm |
| `typography` | `typography.csv` | 74 | Cặp font, mood, best-for, link Google Fonts, `@import` |
| `google-fonts` | `google-fonts.csv` | 1.934 | Từng font Google Fonts (license ở `google-font-licenses.json`) |
| `landing` | `landing.csv` | 34 | Cấu trúc landing page (section, CTA) |
| `chart` | `charts.csv` | 25 | Loại biểu đồ theo nhu cầu dữ liệu |
| `ux` | `ux-guidelines.csv` | 141 | Luật UX: Do/Don't, ví dụ code tốt/xấu, mức nghiêm trọng |
| `icons` | `icons.csv` | 105 | Icon tuyển chọn (Phosphor/Lucide), cách import, accessibility |
| `gsap` | `motion.csv` | 20 | Preset GSAP kèm ghi chú framework, Do/Don't, hiệu năng |
| `react` | `react-performance.csv` | 44 | Hiệu năng React/Next.js |
| `web` | `app-interface.csv` | 32 | Guideline giao diện app/native (accessibilityLabel, touch, safe area) |

File phụ trợ: `ui-reasoning.csv` (194 luật suy luận ngành dùng khi sinh design system), `catalog-summary.json` (số liệu đã xác minh ngày 2026-11-26), `data-provenance.json` (nguồn gốc dữ liệu).

## 3. Stack và số guideline (tổng 1.346)

| Stack | Dòng | Stack | Dòng | Stack | Dòng |
|---|---|---|---|---|---|
| `react` | 66 | `nextjs` | 60 | `vue` | 49 |
| `svelte` | 55 | `astro` | 53 | `nuxtjs` | 67 |
| `nuxt-ui` | 83 | `angular` | 50 | `laravel` | 50 |
| `swiftui` | 50 | `react-native` | 51 | `flutter` | 52 |
| `jetpack-compose` | 52 | `html-tailwind` | 59 | `shadcn` | 68 |
| `threejs` | 53 | `javafx` | 75 | `wpf` | 56 |
| `winui` | 59 | `avalonia` | 56 | `uno` | 59 |
| `uwp` | 55 | `pyside6-qss` | 68 | | |

Lưu ý: README gốc ghi "22 stack" vì chưa tính `pyside6-qss`; mã nguồn và `catalog-summary.json` xác nhận 23.

## 4. Design system: thành phần output

1. **TARGET** – tên dự án.
2. **PATTERN** – tên pattern, chiến lược chuyển đổi, CTA, danh sách section theo thứ tự.
3. **STYLE** – tên style, hỗ trợ sáng/tối, từ khoá, best-for, chi phí hiệu năng, yêu cầu accessibility.
4. **COLORS** – Primary, On Primary, Secondary, On Secondary, Accent/CTA, On Accent, Background, Foreground, Card, Card Foreground, Muted, Muted Foreground, Border, Destructive, On Destructive, Ring; mỗi màu kèm biến CSS (`--color-primary`…). Kết quả dark mode trả về giá trị tối đã phân giải.
5. **TYPOGRAPHY** – cặp font heading/body, mood, best-for, URL Google Fonts, `@import`.
6. **KEY EFFECTS** – thời lượng hover, kiểu chuyển cảnh, bóng đổ.
7. **AVOID** – anti-pattern của ngành.
8. **PRE-DELIVERY CHECKLIST** – ví dụ: không dùng emoji làm icon, `cursor-pointer` cho phần tử bấm được, hover 150–300ms…
9. Khi có núm: bảng `--space-*` theo `--density`, snippet GSAP theo `--motion`.

## 5. Lưu trữ, preview, token

```
<output-dir>/design-system/<project-slug>/
├── MASTER.md        # nguồn chân lý toàn cục
├── tokens.json      # khi --tokens (dtcg hoặc css)
├── tokens.css       # chỉ khi --tokens css
├── preview.html     # khi --preview
└── pages/
    └── <page>.md    # khi --page; ghi đè luật của MASTER cho trang đó
```

- MASTER đã tồn tại → `--persist` bỏ qua, không đụng vào; trang mới vẫn được tạo. File trang, preview, token đã có cũng bị bỏ qua nếu không có `--force`.
- Token chỉ ở cấp master; `--page` không sinh token riêng cho trang.
- `--preview` không kèm `--persist`: ghi vào `--output-dir` nếu có, nếu không thì ghi file tạm và in đường dẫn.
- `dtcg`: JSON chuẩn W3C Design Tokens Community Group (`$value`, `$type`, nhóm `color`, `font` và lớp `semantic` như `color.primary`, `color.on-primary`, `color.background`, `font.heading`).
- `css`: khối `:root` với biến cùng tên trình biên dịch token của sub-skill design-system (`--color-primary`, `--font-heading`…).

## 6. Cách công cụ xếp hạng

Mỗi domain là một file CSV với các cột được tìm và cột được trả về. Công cụ chuẩn hoá truy vấn (bỏ dấu phụ tiếng Ả Rập, thay từ đồng nghĩa theo domain), tách từ, xếp hạng bằng BM25 và khi cần thì mở rộng bằng so khớp gần đúng (difflib, ngưỡng tương đồng 0,72) để bắt lỗi chính tả. Với stack, công cụ chỉ trả guideline cho phiên bản hiện hành, trừ khi truy vấn nói rõ "legacy"/"deprecated"; riêng `shadcn` còn phân biệt nền Radix, Base UI và React Aria theo từ khoá. Style deprecated bị loại khỏi xếp hạng thường và tên cũ chuyển hướng sang style chuẩn. Style supplemental chỉ xuất hiện khi truy vấn nêu đích danh biến thể. `--design-system` gộp kết quả product, style, color, landing, typography rồi áp luật trong `ui-reasoning.csv` để chọn tổ hợp nhất quán.

## 7. Ràng buộc và lỗi thường gặp

- Chỉ cần Python 3, thư viện chuẩn, không gọi mạng.
- `--tokens`, `--preview`, `--lang`, `--direction`, các núm: chỉ hợp lệ cùng `--design-system`.
- 0 kết quả: công cụ in thông báo "No matches"; thử lại một lần với truy vấn rộng/hẹp khác, rồi mới dùng mặc định và nói rõ.
- Output bị cắt: dùng `--json` hoặc `--full`.
- `BrokenPipeError` khi pipe vào `head` là vô hại.
- Windows: dùng `python` hoặc `py -3` nếu không có `python3`.
