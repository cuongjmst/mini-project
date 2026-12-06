# Mini Project

Ứng dụng web front-end được xây dựng bằng **Vanilla JavaScript** và **Vite**, tích hợp quy trình **CI/CD tự động** kiểm tra build và triển khai lên **GitHub Pages** thông qua **GitHub Actions**.

## Demo trực tuyến

- **Live URL:** [https://cuongjmst.github.io/mini-project/](https://cuongjmst.github.io/mini-project/)

## Công nghệ sử dụng

- **Core:** HTML5, CSS3, Vanilla JavaScript (ES6+)
- **Build Tool:** [Vite](https://vite.dev/)
- **CI/CD & Hosting:** GitHub Actions, GitHub Pages

## Cấu trúc thư mục

```text
mini-project/
├── .github/
│   └── workflows/
│       └── deploy.yml    # Cấu hình CI/CD tự động build & deploy
├── public/               # Tài nguyên tĩnh (favicon, hình ảnh...)
├── src/
│   ├── main.js           # Điểm khởi chạy chính của ứng dụng
│   └── style.css         # Stylesheet chính
├── index.html            # Giao diện HTML gốc
├── package.json          # Khai báo dependencies và scripts
└── vite.config.js        # Cấu hình Vite (base path cho GitHub Pages)
```

---

## Nhật ký học tập & Kiến thức phỏng vấn Junior FE

### 1. CSS: `display: none` vs `visibility: hidden` vs `opacity: 0`

| Thuộc tính | Chiếm chỗ | Nhìn thấy | Click / Tương tác | Trình đọc màn hình | Animate (`transition`) |
| --- | --- | --- | --- | --- | --- |
| `display: none` | Không | Không | Không | Bỏ qua | Không |
| `visibility: hidden` | Có | Không | Không | Bỏ qua | Có (nhưng chuyển tức thì) |
| `opacity: 0` | Có | Không | **Có** | Vẫn đọc | Có, mượt |

- **Lưu ý quan trọng:** Phần tử có `opacity: 0` vẫn nhận sự kiện click và có thể chặn các phần tử bên dưới. Cần kết hợp `pointer-events: none` khi ẩn và `pointer-events: auto` khi hiện.
- **Best practice:** Không sửa style trực tiếp bằng JS, mà định nghĩa sẵn class trong CSS (`.is-open`, `.is-active`, `.is-visible`) rồi dùng `element.classList.add / remove / toggle`.

### 2. JavaScript: `var`, `let` và `const`

| Đặc điểm | `var` | `let` | `const` |
| --- | --- | --- | --- |
| Scope | Function scope | Block scope (`{}`) | Block scope (`{}`) |
| Hoisting | Có, khởi tạo `undefined` | Có, nhưng nằm trong TDZ | Có, nhưng nằm trong TDZ |
| Khai báo lại | Được | Không | Không |
| Gán lại giá trị | Được | Được | Không |

- **Temporal Dead Zone (TDZ):** Vùng từ đầu block đến dòng khai báo `let`/`const`; truy cập vào sẽ báo `ReferenceError` ngay thay vì trả về `undefined` như `var`.
- **`const` với Object / Array:** `const` chỉ khóa tham chiếu, không khóa nội dung bên trong (vẫn sửa được thuộc tính object hoặc `push` vào array). Muốn khóa cứng dùng `Object.freeze()`.
- **Vòng lặp với `setTimeout`:** `for (var i = 0; i < 3; i++)` dùng chung 1 biến `i` nên in `3 3 3`; dùng `let` tạo biến riêng cho mỗi vòng lặp nên in `0 1 2`.
- **Quy tắc thực tế:** Mặc định dùng `const`, chỉ dùng `let` khi cần gán lại, không dùng `var`.

### 3. JavaScript: `==` và `===`

- `===` (**strict equality**): So sánh cả kiểu dữ liệu và giá trị. Khác kiểu → `false` ngay.
- `==` (**loose equality**): Tự động ép kiểu (type coercion) trước khi so sánh (ví dụ `1 == "1"` → `true`, `0 == false` → `true`).
- **Trường hợp đặc biệt:** `null == undefined` là `true` (nhưng `null === undefined` là `false`). `NaN == NaN` và `NaN === NaN` đều là `false` (kiểm tra bằng `Number.isNaN(x)`).
- **Quy tắc thực tế:** Luôn dùng `===` / `!==`. Có thể dùng toán tử `??` (nullish coalescing) để fallback khi giá trị là `null` hoặc `undefined`.

### 4. JavaScript: Bất đồng bộ (Callback, Promise, `async/await`)

- JS chạy **đơn luồng (single-thread)** nên các tác vụ tốn thời gian (gọi API, timer) được xử lý bất đồng bộ để không làm đơ giao diện.
- **Callback:** Truyền hàm vào hàm khác để gọi lại khi xong; lồng nhiều tầng gây **callback hell**.
- **Promise:** Đại diện cho kết quả trong tương lai, gồm 3 trạng thái: `pending`, `fulfilled`, `rejected`. Dùng `.then()` và `.catch()` để nối chuỗi và bắt lỗi.
- **`async/await`:** Cú pháp viết Promise dễ đọc như code đồng bộ, bắt lỗi bằng `try / catch / finally`.
- **Lưu ý khi dùng `fetch`:** `fetch()` chỉ reject khi lỗi mạng (không tự báo lỗi khi HTTP 404/500), nên cần tự kiểm tra `if (!response.ok)`. Ngoài ra `response.json()` cũng trả về Promise nên cần `await`.
- **Chạy song song:** Với các API độc lập, dùng `Promise.all([...])` (dừng nếu 1 cái lỗi) hoặc `Promise.allSettled([...])` (lấy toàn bộ kết quả).

### 5. JavaScript: Xử lý mảng & DOM

- **`forEach` vs `map`:** `forEach` chỉ duyệt để thực hiện hành động và luôn trả về `undefined`. `map` trả về một **mảng mới** cùng độ dài mà không làm thay đổi mảng gốc — dùng `map(...).join("")` để biến mảng dữ liệu thành HTML.
- **`filter` & `find`:** `filter` trả về mảng mới các phần tử thỏa điều kiện (dùng cho tìm kiếm); `find` trả về phần tử đầu tiên thỏa điều kiện hoặc `undefined` (dùng cho xem chi tiết).
- **Bảo mật:** Hạn chế gán dữ liệu người dùng nhập trực tiếp vào `innerHTML` để tránh XSS; ưu tiên `textContent`.

### 6. Môi trường, Vite, Git & CI/CD (Bài 1 - Phần 0)

- **Node.js version (`node-version: 22`):** Tránh dùng bản đã hết hỗ trợ (EOL như Node 20) để có bản vá bảo mật, tương thích với thư viện mới và đồng nhất giữa máy local với CI (tránh lỗi *"works on my machine"*).
- **GitHub Actions `concurrency`:** Thêm `${{ github.ref }}` vào `group` (`pages-${{ github.ref }}`) để mỗi nhánh/PR có hàng đợi riêng; nếu dùng chung 1 tên `group` kết hợp `cancel-in-progress: true`, việc mở PR mới có thể hủy ngang quá trình deploy của nhánh `main`.
- **`.gitattributes` (`* text=auto eol=lf`):** Windows dùng ký tự xuống dòng **CRLF** (`\r\n`), trong khi Linux/CI dùng **LF** (`\n`). Cấu hình `.gitattributes` giúp tránh diff giả trong `git status` và tránh lỗi bước `npm run format:check` (Prettier) trên CI Linux.
- **ES Module trong HTML:** Thẻ `<script type="module" src="/src/main.js"></script>` bắt buộc giữ `type="module"` để trình duyệt hiểu cú pháp `import`/`export`.
