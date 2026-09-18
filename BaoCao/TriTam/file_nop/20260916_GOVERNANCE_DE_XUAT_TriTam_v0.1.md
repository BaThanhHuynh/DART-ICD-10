# Đề xuất governance — Trí Tâm — 16/09/2026

## 1. Đã làm

Đối chiếu impact DEV-006/DEV-008 trước commit e16ecaa với hiện tại. Bản e16ecaa đã thay nội dung trường được Bá Thành duyệt bằng cập nhật của Trí Tâm; cần bảo toàn lịch sử phê duyệt thay vì ghi đè. Phiên này chỉ đề xuất, không sửa CSV trong governance.

Đã so bản Word báo cáo 31/07 tại 894ab6c và 0a42c37: chuỗi văn bản chính giống nhau nhưng bytes và nhiều phần XML khác nhau. Đây là dấu hiệu lưu lại bằng trình soạn thảo, chưa chứng minh động cơ lưu nhầm hoặc bố cục tương đương.

## 2. Cách kiểm chứng

Script: `../du_lieu/20260916_governance_docx_audit_v0.1.py`. Output: `../du_lieu/20260916_GOVERNANCE_DOCX_AUDIT_v0.1.json`, chứa hash ba bản, danh sách phần ZIP đổi, so văn bản/header/footer/media và nguyên impact cũ/mới. Dùng Git lấy blob trực tiếp; không mở rồi lưu lại DOCX để so.

## 3. Chưa làm được

Chưa sửa impact hay thêm dòng trạng thái trong governance. Chưa có xác nhận thay đổi Word là vô ý; vì vậy giữ tệp hiện hành và nộp giải thích/đối chiếu, theo lựa chọn “khôi phục hoặc có giải thích” trong phiếu giao việc. Kiểm text/XML không đủ chứng minh mọi trang giữ bố cục cũ. Chưa commit, chưa gửi đề xuất thay người dùng.

## 4. Giả định và phương án trình Bá Thành

Đề nghị khôi phục nguyên impact đã duyệt từ bản trước e16ecaa (nội dung chính xác trong JSON), sau đó chọn một cách cập nhật có lịch sử:

- Ưu tiên sổ cập nhật append-only riêng, khóa liên kết DEV-006/DEV-008, ngày, người ghi, trạng thái, bằng chứng và người duyệt; không đổi ID deviation để chỉ ghi trạng thái.
- Nếu giữ một CSV: thêm cột status_update có ngày/người ghi và bảo toàn các cập nhật cũ trong log; không sửa impact đã duyệt. Bá Thành quyết schema trước khi thực hiện.

Nội dung đề nghị ghi mới: DEV-006 đã kiểm metadata cho lưới bổ sung, đóng phần sửa về sau, dữ liệu cũ vẫn thiếu provenance; DEV-008 đã chạy lưới đúng cấu hình nhưng kết quả phải đọc theo điều kiện CP, các vấn đề DEV-012/randomized-U còn cần quyết định. Đây là đề xuất trạng thái, không tự duyệt.

Với DOCX: nếu người dùng/Bá Thành xác nhận lưu nhầm, khôi phục **nguyên blob** 894ab6c trong thay đổi riêng. Người dùng tự commit riêng, gợi ý `docs: restore original July 31 report from 894ab6c`. Không restore toàn checkout hoặc lẫn pyproject/uv.lock của commit 0a42c37.

## 5. Kết quả âm

Impact được cập nhật ở phiên trước đã làm mất nội dung trường phê duyệt trên phiên bản mới dù Git còn lịch sử. Có hash/metadata đầy đủ không tự cấp quyền đổi bản ghi phê duyệt. DOCX văn bản giống không đồng nghĩa bytes hay bố cục giống.

## 6. Đề xuất việc tiếp theo

Bá Thành chọn cách lưu cập nhật trạng thái, duyệt nội dung và thực hiện governance. Người dùng xác định việc lưu DOCX; sau đó mới khôi phục riêng nếu phù hợp. Không tái sinh manifest để che sai lệch.
