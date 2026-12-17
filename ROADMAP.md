# Lộ trình học Full-stack → Tech Lead (12 tháng, 2h/ngày)

**Stack đã chốt (không đổi trong 8 tháng tới):**
`HTML/CSS/JS/TS` → `Vue 3` → `Java Spring Boot` → `PostgreSQL` → `Redis` → `Docker` → `AWS` → `Kubernetes (cơ bản)`

*(Ăn khớp trực tiếp với công việc thực tế để học tới đâu đọc hiểu & áp dụng ngay tới đó.)*

## 3 quy tắc cứng

1. **Đóng băng cài tool:** Không cài thêm skill, plugin hay script tối ưu token cho tới khi xong Tháng 3.
2. **Đóng băng format học (AI thực chiến):** Lý thuyết gọn + So sánh trade-off + Code mẫu chuẩn + Tình huống *"Nếu... thì sao?"* → áp dụng vào `mini-project` → **bắt buộc trả lời 2–3 câu hỏi kiểm tra** trước khi mở bài mới.
3. **Đều hơn nhiều:** 1 tiếng × 5 ngày/tuần tốt hơn dồn 5 tiếng rồi nghỉ dài.

## Tiến độ 12 tháng

### Tháng 1 — HTML, CSS & Tailwind
- [x] Bài 1: `display: none` / `visibility: hidden` / `opacity: 0`, `z-index`, type-safe DOM (`getEl`), CI/CD cơ bản
- [x] Bài 2: HTML Semantic, SEO cơ bản & Accessibility (A11y)
- [/] Bài 3: HTML Forms, Validation & Bảng dữ liệu
- [ ] Bài 4: CSS Box Model, Flexbox & Grid
- [ ] Bài 5: Responsive Design & Tailwind CSS

### Tháng 2–3 — JavaScript sâu & TypeScript *(trọng tâm)*
- [ ] Scope (`var`/`let`/`const`), hoisting, TDZ, `===` vs `==`, kiểu dữ liệu & tham chiếu
- [ ] Hàm xử lý mảng (`map`, `filter`, `find`, `reduce`), destructuring, spread/rest
- [ ] Closure, `this`, ES Modules
- [ ] Bất đồng bộ: Callback, Promise, `async/await`, `fetch`, `Promise.all` / `allSettled`, Event Loop
- [ ] DOM, Event Delegation, `localStorage` / `sessionStorage` / Cookie
- [ ] TypeScript cơ bản: type/interface, union, narrowing (`null`), generic cơ bản

### Tháng 4–5 — Vue 3 & Testing
- [ ] Vue 3 Composition API (`ref`, `reactive`, `computed`, `watch`, lifecycle)
- [ ] Component: `props`, `emits`, `v-model`, `slot`, tái sử dụng component (composable)
- [ ] Vue Router, Pinia (state management), gọi API với Axios (interceptor, error handling)
- [ ] Unit test (Vitest) & E2E test cơ bản (Playwright)

### Tháng 6–7 — Java Spring Boot & PostgreSQL
- [ ] REST API chuẩn (Controller → Service → Repository, DTO, Mapper, Validation, Exception Handler, Pagination, Swagger)
- [ ] PostgreSQL: thiết kế bảng, khóa chính/ngoại, `JOIN`, `GROUP BY`, `Index`, `Transaction` / `ACID`
- [ ] Spring Data JPA / Hibernate (tránh lỗi `N+1` query), Migration (Flyway/Liquibase)

### Tháng 8 — Auth, Redis, Security & Ghép Full-stack
- [ ] Hash mật khẩu (`bcrypt`), Session vs JWT (Access/Refresh token), Spring Security & RBAC
- [ ] Redis Caching (cache-aside, TTL, invalidation)
- [ ] Bảo mật Web cơ bản (CORS, XSS, CSRF, SQL Injection, IDOR, `.env`)
- [ ] Ghép hoàn chỉnh Frontend (Vue 3) + Backend (Spring Boot) + DB (PostgreSQL)

### Tháng 9–10 — Linux, Docker, Nginx, CI/CD & AWS
- [ ] Linux & Terminal cơ bản (SSH, quyền file, xem log, port)
- [ ] Docker & Docker Compose (multi-stage Dockerfile, volume, network)
- [ ] Nginx cơ bản (reverse proxy, HTTPS/SSL)
- [ ] GitHub Actions CI/CD (test, build, deploy)
- [ ] AWS lõi: IAM, EC2/ECS, S3, RDS, VPC/Security Group cơ bản, CloudWatch

### Tháng 11 — Kubernetes cơ bản & Kiến trúc phần mềm
- [ ] Kubernetes (20% lõi): Pod, Deployment, Service, Ingress, ConfigMap/Secret, HPA, Rolling Update, Liveness/Readiness probe
- [ ] Clean Code, SOLID (S, O, D), DRY/KISS/YAGNI, 6 Design Pattern hay gặp (Factory, Strategy, Repository, Singleton, Observer, Decorator)
- [ ] Modular Monolith vs Microservices

### Tháng 12 — System Design & Tư duy Tech Lead
- [ ] Khái niệm cốt lõi: Scaling, Load Balancing, Replication vs Sharding, CAP, Latency vs Throughput, Idempotency, Retry / Circuit Breaker, Observability
- [ ] Giải 4 bài toán System Design thực chiến (rút gọn link, thông báo, tìm kiếm, giao dịch/chứng từ chống trùng lặp)
- [ ] Kỹ năng Tech Lead: review PR (đặc biệt code AI), viết ADR/mô tả thiết kế ngắn, ước lượng task, debug theo log & Network

## Ghi chú mục tiêu thực tế
- **Năm 1:** Vững **Mid-level Full-stack** (tự làm trọn luồng FE–BE–DB–Deploy, đọc hiểu & bắt bug code AI).
- **Năm 2–3+ (kèm va chạm dự án thật):** **Senior → Tech Lead**.
