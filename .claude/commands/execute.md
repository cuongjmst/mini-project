---
description: Chỉ thực thi sửa code sau khi đã có Plan được user xác nhận
---

Ghi chú bổ sung từ user (nếu có): $ARGUMENTS

Quy tắc thực thi bắt buộc:
1. **Kiểm tra cổng xác nhận:** Đọc `.claude/cache/CURRENT_PLAN.md`. Nếu chưa có file này hoặc user chưa xác nhận đồng ý trong hội thoại, DỪNG LẠI và yêu cầu chạy `/plan` trước.
2. **Sửa chính xác & Đầy đủ:** Thực hiện lần lượt từng hạng mục trong Plan bằng tool `Edit`. Nếu phát hiện thêm file ngoài dự kiến cần sửa, phải dừng lại báo cáo bổ sung vào Plan chứ không tự ý sửa chui.
3. **Đảm bảo chất lượng PFMIS:**
   - Kiểm tra chặt chẽ tên trường mapping giữa Vue 3 / TypeScript và Spring Boot DTO.
   - Bảo toàn các ràng buộc nghiệp vụ, validation bắt buộc, trạng thái hồ sơ/chứng từ và phân quyền.
4. **Kiểm chứng tự động (lọc gọn log):**
   - Frontend: chạy `npm run type-check` hoặc `npm run lint` (lọc lấy lỗi).
   - Backend: chạy `mvn test-compile -pl <module>` (chỉ in dòng `ERROR`).
5. **Báo cáo nghiệm thu:** Tóm tắt ngắn gọn các file đã sửa, kết quả kiểm tra build/lint, và các test case nghiệp vụ cần lưu ý.
