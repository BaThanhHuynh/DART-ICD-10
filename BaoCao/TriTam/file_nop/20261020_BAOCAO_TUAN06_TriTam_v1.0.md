1. **Đã làm:** 6.1
2. **Chưa xong va cho ra: 6.3 6.4 6.4b 6.5 6.6**
3. **Cần ai hỗ trợ:** 6.2 can thong nhat voi anh Hien

# Báo cáo tuần 06 — Trí Tâm — 20/10/2026

Ba dòng đầu giữ nguyên văn người dùng gửi ngày 20/10/2026. Phần dưới do AI tổng hợp từ hồ sơ, chờ Trí Tâm kiểm trước nộp. “Chưa xong và chờ rà” gồm sản phẩm đã lập nhưng chưa nghiệm thu và việc còn thiếu bằng chứng; không đồng nghĩa chưa thực hiện. Báo cáo cập nhật đến ngày lập, không phải biên nhận gửi hoặc xác nhận duyệt.

## 1. Đã làm

| Mục | Sản phẩm và trạng thái |
|---|---|
| 6.1 | Cập nhật [nhật ký gửi](20261019_NHAT_KY_GUI_TUAN06_v1.0.md), kiểm bản sao lưu và xóa 9 nhánh remote tuần 03 cùng 6 nhánh tuần 04 theo phê duyệt. Không xóa local/worktree hoặc nhánh người khác. Người dùng xác nhận đã làm. |
| 6.3 | Lập [báo cáo kappa](20261019_WP2_KAPPA_REPORT_v1.0.md), thêm CI bootstrap, bảng ba nhãn và lý do loại 10 bài. Giữ phản hồi gốc trên 20 bài. Chờ Hiền rà. |
| 6.4 | Sửa riêng test_6 để so Python major/minor; giữ NumPy, hash seed và fixture. [Báo cáo runtime](20261019_DEV018_RUNTIME_REVIEW_v1.0.md) có kiểm thử thực tế 3.13.0 và kiểm tra 3.10. Chưa đủ bằng chứng trên 3.13.15. |
| 6.4b | Hoàn thiện [WP3B v1.5](20261019_WP3B_BASELINE_REPORT_v1.5.md): bổ sung R4 về IC/MM và R5 cho high_ambiguity, q_mismatch; kiểm lại số liệu, không chạy lại mô phỏng. Chờ Thành rà. |
| 6.5 | Lập [ma trận v0.9](../du_lieu/20261019_WP2_NOVELTY_MATRIX_DRAFT_v0.9.csv) từ sáu xác nhận trang, tên Tam và ngày 19/10/2026 do người dùng tự gửi. Giữ các nghi vấn lý thuyết và WP2-334 chưa xác minh. Chờ Hiền rà. |
| 6.6 | Nhập 18 phản hồi người dùng; phát hành [audit v0.10](../du_lieu/20261019_WP2_EXCLUSION_AUDIT_v0.10.csv), [screening v0.16](../du_lieu/20261019_WP2_SCREENING_TriTam_v0.16.csv) và [PRISMA v0.14](../du_lieu/20261019_WP2_PRISMA_PARTIAL_v0.14.json). Ghi Claude extraction, giữ dấu vết tiếp xúc AI. Chờ Hiền rà. |

## 2. Cách kiểm chứng

- 6.1: đối chiếu 12 bản sao bằng SHA-256/blob; kiểm bundle và tip trước xóa, kiểm danh sách remote sau xóa. Bằng chứng trong nhật ký gửi nêu trên.
- 6.3: kappa = 0.1907514451, đồng thuận 6/20; bootstrap ghép theo bài 100000 lần, seed 20261019, CI95% kappa [0.0769230769, 0.2996108949]. Không thay 11 câu trả lời chưa chắc bằng quyết định giữ sau công bố. Dữ liệu và phép kiểm trong [KAPPA_REPORT JSON](../du_lieu/20261019_WP2_KAPPA_REPORT_v1.0.json).
- 6.4: log ghi nhận Python 3.13.0/NumPy 2.5.3/hash seed 0: 264 tests, OK, không skip; Python 3.10/NumPy 2.2.6: 8 tests DEV-018, OK, skipped=1. Bảy ca kiểm guard bằng mock đạt, không coi mock 3.13.15 là chạy runtime thật. Bằng chứng: [RUNTIME_CHECK](../du_lieu/20261019_DEV018_RUNTIME_CHECK_v1.0.json).
- 6.4b: kiểm 48 hash LF và 768 giá trị mean/MCSE/relative, sai khác lớn nhất khoảng 5.684e-14; giữ nguyên các dòng bảng v1.4. Bằng chứng: [V1_5_CHECK](../du_lieu/20261019_WP3B_V1_5_CHECK_v1.0.json).
- 6.5: 25 dòng, chỉ sáu dòng xác nhận được cập nhật; 19 dòng khác giữ nguyên. Bằng chứng: [6_5_CHECK](../du_lieu/20261019_WP2_6_5_CHECK_v1.0.json), [phản hồi người dùng](../du_lieu/20261019_WP2_6_5_USER_CONFIRMATION_v1.0.json).
- 6.6: 69 dòng audit, 670 dòng screening; chỉ 18 dòng mục tiêu thay trường được phép; lý do chép nguyên văn, SHA nguồn khớp. Audit 68 pass/1 reinstate; screening 11 include/79 exclude/580 trống không đổi. Các tổng screening là trạng thái cột, không phải tổng consensus cuối. Bằng chứng: [6_6_CHECK](../du_lieu/20261019_WP2_6_6_CHECK_v1.0.json), [phản hồi nguồn](../du_lieu/20261019_WP2_6_6_USER_RESPONSE_v1.0.json).

Các log kiểm thử trên thuộc gói ngày 19/10, không phải lần chạy mới cho báo cáo này. Cần chạy đủ unittest sau đồng bộ trước push theo quy trình.

## 3. Chưa làm được

6.2 còn ba bất đồng WP2-610, WP2-141, WP2-589 cần Trí Tâm thống nhất trực tiếp với Hiền; chưa có kết quả để ghi consensus. 6.4 thiếu full suite thực tế Python 3.13.15; thử cài bằng uv trả “No download found”, chưa đóng tiêu chí này. Các gói 6.3, 6.4b, 6.5, 6.6 đang chờ rà theo xác nhận người dùng.

WP2-334 chưa xác minh toàn văn. Các nghi vấn guarantee còn giữ nguyên. PRISMA vẫn partial: một số cơ sở dữ liệu chưa có dữ liệu xuất trực tiếp/quyền truy cập được xác nhận; không suy ra số không hoặc đã hoàn tất tìm kiếm. Không khẳng định UTH không có thuê bao.

## 4. Giả định đã dùng

AI extraction là khai báo của người đọc. 18 phản hồi mới có Claude hỗ trợ trích xuất/tóm tắt; AI chép và kiểm cấu trúc, không tự ra quyết định mới. Ngày “19/10” chuẩn hóa thành 2026-10-19 theo phiên làm việc và giữ chuỗi gốc trong nguồn. Sáu vị trí trang đã được AI gợi ý trước; người dùng tự gửi xác nhận sau kiểm, không gọi là kiểm mù độc lập.

WP3B là mô phỏng tổng hợp. Comparator CP chỉ đối chiếu cạnh nhau, luôn xem intersection_coverage và missed_expert_mass; không so tốt hơn/tệ hơn HNCS về kích thước tập, không đưa CP vào G2. Supplementary không thay kết quả of-record, không suy thành bảo đảm OOD hay hiệu quả lâm sàng.

## 5. Kết quả âm và giới hạn

Kappa thấp và CI không khắc phục tiếp xúc trước. Cả hai lượt đọc khai AI extraction; giữ nguyên giới hạn của Hiền trong báo cáo kappa. Bản XLSX trên repo khác hash bản Downloads nhưng 31x8 giá trị/công thức khớp; không gọi hai tệp giống byte.

Mẫu ngẫu nhiên 48 có 0 reinstate; cận trên nhị thức chính xác 95% hai phía khoảng 7.3973%, một phía khoảng 6.0503%, không chứng minh tỷ lệ dưới 5%. Đây là mô tả lượt rà có tiếp xúc AI, không phải xác nhận độc lập. Nhóm có chủ đích 21 không nhập vào mẫu số 48; thêm 18 phản hồi không làm hẹp CI này.

WP3B có đánh đổi: tập nhỏ/precision cao có thể bỏ sót thêm khối lượng chuyên gia. So ngẫu nhiên hóa với không ngẫu nhiên hóa không cô lập tác động bản vá DEV-018 cũ/mới. Kết quả âm và các giới hạn được giữ trong v1.5.

## 6. Đề xuất việc tiếp theo

Trí Tâm kiểm báo cáo, commit theo chủ đề, đồng bộ main và chạy unittest trước push; sau đó gửi Hiền/Thành, ghi ngày/kênh và xác nhận nhận khi có thực tế. Hiền cùng Trí Tâm giải quyết ba bất đồng 6.2, rà kappa, ma trận, audit và PRISMA. Nhờ Thành hỗ trợ kiểm thử thực tế Python 3.13.15 và rà WP3B v1.5. Chỉ cập nhật trạng thái nghiệm thu khi có bằng chứng; không tự sửa tài liệu của người khác hoặc tự hòa giải.
