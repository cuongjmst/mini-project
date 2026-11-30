---
description: Phân tích toàn bộ phạm vi ảnh hưởng (không giới hạn số file) và lập Plan chờ xác nhận trước khi sửa code
---

Yêu cầu nhiệm vụ: $ARGUMENTS

**NGUYÊN TẮC TỐI THƯỢNG:** Tuyệt đối KHÔNG gọi tool `Edit`, `Write` (trừ file plan), hay sửa bất kỳ mã nguồn/cấu hình nào trong bước này.

Thực hiện quy trình 4 bước sau:

1. **Cập nhật & Tra cứu bản đồ (0 Token):**
   - Chạy `python3 .claude/tools/pfmis_graph.py`.
   - Đọc `.claude/cache/01_index.md` và dùng `Grep` trên `.claude/cache/02_graph.md` để tìm tất cả các file liên quan trực tiếp VÀ gián tiếp (components dùng chung, API endpoints, DTO mapping FE-BE, file cấu hình như `sys_feature.csv`, validation rules, luồng trạng thái).

2. **Đánh giá độ ảnh hưởng (Impact Analysis):**
   - **Tác vụ nhỏ/cục bộ:** Đọc trực tiếp các đoạn code liên quan bằng `Read` (dùng `offset` và `limit` hợp lý).
   - **Tác vụ ảnh hưởng rộng (liên quan > 4 file hoặc sửa component/service dùng chung):** Sử dụng `Task` (Subagent) để rà soát toàn bộ các file phụ thuộc nhằm đảm bảo không bỏ sót side-effect, sau đó tổng hợp kết quả.

3. **Xuất Plan chi tiết ra `.claude/cache/CURRENT_PLAN.md` và hiển thị cho user:**
   Trình bày rõ ràng theo cấu trúc:
   - **Mức độ ảnh hưởng:** (Thấp / Trung bình / Cao - giải thích rõ tại sao)
   - **Danh sách đầy đủ các file sẽ tác động:** (Liệt kê tất cả file FE, BE, SQL, CSV kèm số dòng và lý do sửa)
   - **Kiểm tra chéo (Cross-check):**
     - Mapping field giữa Frontend & Backend có khớp tên/kiểu dữ liệu không?
     - Các màn hình/chức năng khác dùng chung component/hàm này có bị phá vỡ (regression) không?
     - Luồng trạng thái chứng từ / phân quyền có bị ảnh hưởng không?
   - **Các bước thực hiện dự kiến:** (Từng bước cụ thể)

4. **Dừng lại & Xin xác nhận:**
   Kết thúc bằng câu hỏi: *"Bạn xác nhận triển khai theo Plan này (hoặc cần điều chỉnh điểm nào) để mình bắt đầu sửa code?"*
