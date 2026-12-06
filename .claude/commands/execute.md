---
description: Chỉ thực thi sửa code mini-project sau khi đã có Plan được user xác nhận
---

Ghi chú bổ sung từ user (nếu có): $ARGUMENTS

Quy tắc thực thi bắt buộc:
1. **Kiểm tra cổng xác nhận:** Đọc `.claude/cache/CURRENT_PLAN.md`. Nếu chưa có file này hoặc user chưa xác nhận đồng ý trong hội thoại, DỪNG LẠI và yêu cầu chạy `/plan` trước.
2. **Sửa chính xác & Đầy đủ:** Thực hiện lần lượt từng hạng mục trong Plan bằng tool `Edit`. Nếu phát hiện thêm file ngoài dự kiến cần sửa, phải dừng lại báo cáo bổ sung vào Plan chứ không tự ý sửa chui.
3. **Đảm bảo chuẩn của mini-project:**
   - Xử lý an toàn giá trị `null` từ DOM (`getEl(id)` hoặc `if` narrowing) và ghi đủ JSDoc `@param` / `@returns` để qua `tsc --noEmit` (`checkJs` + `strict`).
   - Giữ đồng bộ `id` / `class` giữa `index.html`, `src/style.css` và `src/*.js`.
4. **Kiểm chứng tự động (lọc gọn log):**
   - Chạy kiểm tra chất lượng code: `npm run lint && npm run format:check && npm test -- --run`
   - Chạy kiểm tra build: `npm run build`
   - Nếu có lỗi, chỉ trích xuất 30 dòng lỗi cuối cùng để sửa, không in toàn bộ log.
5. **Nghiệm thu & Khóa cổng:** Báo cáo ngắn gọn các file đã sửa, kết quả lint/test/build, và xóa `.claude/cache/CURRENT_PLAN.md` bằng lệnh `del .claude\cache\CURRENT_PLAN.md` (hoặc `rm -f .claude/cache/CURRENT_PLAN.md`) để reset trạng thái an toàn.
