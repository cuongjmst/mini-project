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
│   ├── counter.js        # Module xử lý logic mẫu
│   └── style.css         # Stylesheet chính
├── index.html            # Giao diện HTML gốc
├── package.json          # Khai báo dependencies và scripts
└── vite.config.js        # Cấu hình Vite (base path cho GitHub Pages)