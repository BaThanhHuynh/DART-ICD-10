# TRẠNG THÁI 11 GÓI CÔNG VIỆC (§8 của `AGENTS.md`)

> Tách từ `AGENTS.md` ngày 19/09/2026 để `AGENTS.md` về dưới trần ~200 dòng (`CLAUDE.md` §12).
> Nội dung giữ nguyên byte, không sửa chữ nào. Đọc on-demand khi chạm việc.

> Đây là trạng thái, đổi thường xuyên. Cập nhật ở ĐÂY, `AGENTS.md` chỉ giữ một dòng trỏ.

---

| WP | Nội dung | Trạng thái |
|---|---|---|
| WP1 | Khoá phiên bản, quản trị tái lập | ✅ Xong |
| WP2 | Rà soát tính mới, ma trận đối sánh | 🟡 Đang làm — vẫn **3/7 nguồn**. Danh sách có 670 mã; sàng lọc tiêu đề/abstract đã kín trên 668 mã (191 giữ / 477 loại), hai mã 669, 670 (từ ACL) chưa sàng lọc, **nhưng 640 quyết định do AI làm theo ủy quyền, không phải hai người đọc độc lập — DEV-017**. 18 bài đọc toàn văn, ma trận chính thức vẫn **v0.3** (bản nháp v0.4 ngày 23/09, 18 dòng; phiếu tuần 03 đòi v0.5 ≥ 24 dòng, hạn 03/10). **Chưa đủ để tuyên bố tính mới** |
| WP3 | Baseline + Simulation v2 quy mô công bố | ✅ Xong. Phần bổ sung (lưới 200 seed, 4 họ CP) nghiệm thu 16/09 — DEV-008. DEV-018 (U theo dataset seed): Bá Thành ký nghiệm thu bản vá ứng viên 26/09, đã áp vào production (PR #11, gộp vào `main` 04/10) và chạy bổ sung 12 ô × 200 seed ở `results/wp3b_dev018_supplementary_20260929/`; 12/10 (biên bản v1.6 QĐ2–3): đã nghiệm thu, cả bản áp lẫn kết quả bổ sung. Rà độc lập do trợ lý AI làm thay Bá Thành, chạy lại một ô khớp 400/400 dòng. Phát hiện: U cũ là một vectơ dùng chung cho mọi ô, nên số APS/RAPS ngẫu nhiên trên lưới cũ dời quá 3 MCSE ở 89/96 cặp. Bảng quyết định không đổi. Ba câu sửa tài liệu (QĐ4) đã áp 13/10, kèm hai điểm sửa (giữ kết quả âm OOD; nói rõ số cũ là của một lần rút U). 29/09 (biên bản v1.5): bỏ mặc định `dataset_seed = 0` là bắt buộc; môi trường chuẩn Python 3.13 + numpy 2.5.3. Kiểm 04/10 trên môi trường chuẩn: 263 test xanh, 1 bỏ qua (kiểm mốc đóng băng chỉ chạy trên đúng 3.13.0) |
| WP4 | Khoá sổ mã 12–15 nhóm ICD | 🟡 Đang làm — 23 mã ứng viên + bảng kiểm độ phủ. Bản đề xuất shortlist 15 mã đã **đổi tên 23/09** thành `20260916_WP4_SO_MA_UNG_VIEN_v0.1/v0.2` (CSV sang `du_lieu/`, MD ở `file_nop/`), trả lại tên `WP4_CODEBOOK_v1.0.*` cho bản khoá như §3.6 quy định. Bản hợp nhất `20260923_WP4_SO_MA_UNG_VIEN_v0.3.csv` (23/09) có **đủ 10 trường bắt buộc** của §3.6 cộng số liệu audit — hội đồng quyết được trên một bảng. Sổ mã **chưa khoá**: `committee_decision` trống cả 23 dòng, và `review_status` cả 23 dòng vẫn là bản nháp trợ lý AI soạn, chưa bác sĩ nào duyệt. Bản `20260926_WP4_SO_MA_UNG_VIEN_v0.4.csv` (26/09) thêm 7 cột rà lâm sàng do **trợ lý AI đóng vai bác sĩ — chưa phải bác sĩ thật**; đề xuất 17 mã (thêm N83, O00), vượt trần 15 → hội đồng phải cắt |
| WP5 | 20 ca đào tạo, hiệu chỉnh guideline | 🟡 Đang làm — 20 ca đã dựng, **chưa bác sĩ nào duyệt**. Chặn cũ đã mở (21/09): workbook v1.1 và protocol v1.1 vẫn không tồn tại (DEV-016), nhưng đã có bản dựng mới `20260921_WP5_WORKBOOK_v1.2/` + `20260921_WP5_ANNOTATION_PROTOCOL_v1.2.md`. **Còn thiếu đúng một thứ: 3 bác sĩ.** Cổng WP6 không chặn buổi thử: Bá Thành xác nhận 26/09 20 ca là ca tổng hợp, nằm ngoài cổng (biên bản v1.4). Pilot 100 ca vẫn phải qua cổng. 29/09: thư mời 3 bác sĩ và thư hội đồng đã điền đủ (buổi thử 06/10–17/10, hạn hội đồng 10/10), chưa gửi. 12/10: gói gửi bác sĩ `BaoCao/VanHoang/file_nop/20261012_WP5_GOI_GUI_BAC_SI_v1.0/` — 3 phiếu Excel (D01–D03) tự kiểm luật hướng dẫn v1.2, email dán sẵn hạn 7 ngày; phiếu điền xong đọc ngược ra CSV đạt `workbook_check`. Chưa gửi. 13/10: diễn tập AI01 (nhãn do AI gán, dữ liệu giả) dẫn tới hướng dẫn v1.3, sổ mã v1.1, khoá v0.2 (DEV-024); sổ mã v1.2 rà cột «Loại trừ» của 23 mã theo QĐ-E (DEV-025); hướng dẫn v1.4 đổi ví dụ «Loại trừ» từ N83 sang K35 (DEV-026); gói `20261013_WP5_GOI_GUI_BAC_SI_v1.2/` gồm phiếu D01–D03 và thư v1.2. Trợ lý rà, **chờ Văn Hoàng duyệt**. Chưa gửi |
| WP6 | Dữ liệu, đạo đức, quản trị thông tin | 🟡 Đang làm — hồ sơ bản nháp đủ 6 mục, **chưa nộp hội đồng đạo đức**. 29/09 (biên bản v1.5 QĐ13–14): đã chốt danh sách người truy cập và vai `ADJ01` (bác sĩ độc lập, chưa mời); còn 4 thông tin của đơn vị |
| WP7 | Pilot 100 ca với bác sĩ | ❌ Chưa bắt đầu — chặn bởi WP4 và WP5 |
| WP8 | Phân tích pilot, quyết định go/no-go | 🟡 Đang làm — SAP **v1.0 khoá**, go/no-go **v1.0 khoá**, script chạy được trên dữ liệu giả. 26/09: sửa lỗi M09 = 0 lặng lẽ, dữ liệu giả v0.3, power v1.1. 29/09: `--retest-list` bắt buộc trên dữ liệu thật (biên bản v1.5, DEV-023): Minh Hiền đã cài 02/10 (PR #12) cùng `q_vote` và cách xử G5b; Bá Thành ký DEV-023 ngày 12/10 (biên bản v1.6 QĐ1). KQ-11 chọn (b), giữ 20 ca test–retest; `q_vote` được duyệt; đổi nhãn debrief ghi DEV-022. Chưa có một ca thật nào |
| WP9 | Mở rộng benchmark 1.500–1.800 ca | ❌ Chưa bắt đầu |
| WP10 | Tích hợp mô hình thực, thí nghiệm cuối | ❌ Chưa bắt đầu |
| WP11 | Viết và nộp bài | ❌ Chưa bắt đầu |

**Hai nút thắt phải chạy SONG SONG, không nối tiếp:**
- Nhánh A — định vị phương pháp: WP2 + baseline còn thiếu
- Nhánh B — chuẩn bị pilot: WP4 + WP5 + WP6

---
