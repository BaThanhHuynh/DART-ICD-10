# WP2 — Báo cáo kappa gốc, việc 6.3

Ngày 19/10/2026. Trí Tâm; AI hỗ trợ đọc nguồn, tính toán và soạn báo cáo. Giữ nguyên kết quả gốc đã công bố ngày 16/10. Đây là phân tích trước hòa giải trên 20 bài đã khóa, không phải xác nhận hoàn tất consensus.

## 1. Kết quả và bảng đối chiếu

**κ ba nhãn không trọng số = 0.190751445; khoảng tin cậy 95% bootstrap [0.076923; 0.299611].** Đồng thuận quan sát = 6/20 = 30,0%, khoảng tin cậy 95% bootstrap [10.0%; 50.0%]. Cả hai lượt đọc khai `ai_assist = extraction`: AI dịch/tóm tắt, không gợi ý giữ/loại.

Hàng là **Trí Tâm**, cột là **Minh Hiền**. Cùng thứ tự nhãn giữ / loại / chưa chắc ở cả hai trục.

| Trí Tâm \ Minh Hiền | Giữ | Loại | Chưa chắc | Tổng hàng |
|---|---:|---:|---:|---:|
| giữ | 0 | 0 | 0 | 0 |
| loại | 3 | 6 | 0 | 9 |
| chưa chắc | 11 | 0 | 0 | 11 |
| **Tổng cột** | **14** | **6** | **0** | **20** |

“Chưa chắc” được tính là **nhãn thứ ba**, không ép thành giữ/loại, không coi là dữ liệu thiếu. Trí Tâm có 11/20, Hiền có 0/20 câu chưa chắc. Vì vậy κ phản ánh cả khác biệt về mức sẵn sàng quyết định, không chỉ khác biệt giữ/loại. Trong chín bài cả hai cùng quyết giữ/loại, sáu khớp và ba lệch: **WP2-610, WP2-141, WP2-589** (6/9 = 66,7%). Đây là tập con được chọn theo câu trả lời, không thay chỉ số trên 20 bài.

## 2. Cách tính và kiểm chứng

p_o = tổng đường chéo / 20 = 0,30. p_e = (0×14 + 9×6 + 11×0) / 20² = 0,135. κ = (p_o − p_e)/(1 − p_e) = 33/173. Đối chiếu số học phân số và kết quả trong BLIND_FOLLOWUP v1.0: khớp. Không đưa 11 quyết định giữ bổ sung sau công bố vào phép tính.

Khoảng tin cậy: bootstrap theo **bài**, lấy lại 20 bài có hoàn lại mỗi lần, giữ cặp câu trả lời của hai người cùng nhau; 100,000 lần, seed 20261019, NumPy PCG64. Dùng percentile 2,5% và 97,5%, nội suy `linear`. Có 0 lần κ không xác định (p_e = 1); quy tắc là báo số lần đó và chỉ loại khỏi phân vị κ, không gán bằng 0. Khoảng là xấp xỉ, có điều kiện trên mẫu này, không phải bảo đảm hữu hạn mẫu. Đối chiếu 100 lần lặp đầu bằng bảng đếm và phân số độc lập: đạt.

Đã kiểm 30/30 tiêu đề và abstract của phiếu Hiền khớp chính xác phiếu title/abstract gốc trước khi nối mã theo STT. Hai tập 20 đủ điều kiện và 10 loại trước không đổi. Bốn bài Hiền khai đã tiếp xúc là 261, 572, 166, 394; tất cả nằm trong 10 bài loại, không có ngoại lệ. Hash nguồn trước/sau tính không đổi.

Kiểm thử repo ngày 19/10 bằng `.venv/Scripts/python.exe -m unittest discover -s tests`: lần đầu trong sandbox gặp PermissionError ở TEMP; chạy lại ngoài sandbox đạt **264 tests, 19.572s, OK (skipped=1)**. Không sửa mã/test trong việc 6.3. Kiểm riêng `--check` của báo cáo đạt; đây là kiểm tính toán và dữ liệu, không thay lượt rà khoa học của Hiền/Thành.

Nguồn phương pháp: [định nghĩa Cohen κ](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.cohen_kappa_score.html), [bootstrap ghép cặp và percentile](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html). Mã trong gói tự thực hiện công thức và lấy mẫu NumPy; không khai đã dùng thư viện sklearn/SciPy để chạy kiểm.

## 3. Nguồn và chênh lệch mã băm

- Hiền: [phiếu gốc trong repo](../../MinhHien/du_lieu/20261013_WP2_DOC_MU_30_MinhHien.xlsx), sheet Phieu, dòng 2–31, STT 1–30. SHA-256 byte hiện có: `bf49f251a4c09a1469e137c8675b724c9b932bae7cc5e88d9219b37d1735ec27`.
- Tâm: [phản hồi gốc 23/09](../du_lieu/20260923_WP2_BLIND_RESPONSE_TriTam_v0.1.md); khai báo AI extraction bổ sung ngày 14/10 được giữ trong [BLIND_FOLLOWUP](../du_lieu/20261016_WP2_BLIND_FOLLOWUP_v1.0.json).
- Mapping: [mẫu nội bộ v0.2](../du_lieu/20260917_WP2_BLIND_SAMPLE_INTERNAL_v0.2.json); điều kiện loại đã chốt trong [eligibility v1.0](../du_lieu/20261005_WP2_KAPPA_ELIGIBILITY_INTERNAL_v1.0.json), trước khi nhận câu trả lời Hiền.

Phiếu tuần 06 ghi hash `c7c7b82af3e286ff4e20660988f0674a2ffaa353e040eb9aa7f2b4409d65737e`. Hash này khớp bản Downloads do Tâm gửi trước đây, không khớp byte XLSX trong repo. Kiểm ngày 19/10: cả 31×8 giá trị ô/công thức của hai bản giống nhau; ZIP khác ở docProps/core.xml, xl/workbook.xml và xl/worksheets/sheet1.xml. Vì vậy dùng bản repo cho kết quả có thể tái lập, ghi cả hai hash, không tuyên bố hai tệp đồng nhất byte và không sửa tệp của Hiền. So sánh bản Downloads là bằng chứng của phiên này; người rà có thể kiểm lại nếu còn bản gốc, còn phép tính chỉ cần các nguồn đã có trong repo.

## 4. Mười bài loại trước khỏi kappa

Các lý do dưới đây là lý do **loại khỏi phép đo đồng thuận**, không phải loại khỏi tổng quan tài liệu.

| Mã | Lý do và nguồn quyết định loại trước |
|---|---|
| WP2-002 | Trí Tâm đã xem trước và nhận ra bài trong phản hồi gốc 23/09. |
| WP2-010 | Trí Tâm đã xem trước và nhận ra bài trong phản hồi gốc 23/09. |
| WP2-020 | Trí Tâm đã xem trước và nhận ra bài trong phản hồi gốc 23/09. |
| WP2-128 | Nhận xét của Trí Tâm đã được nêu trong phiếu góp ý trước lượt Hiền đọc; loại trước theo phiếu tuần 04 ngày 04/10, việc 4.3. |
| WP2-177 | Nhận xét của Trí Tâm đã được nêu trong phiếu góp ý trước lượt Hiền đọc; loại trước theo phiếu tuần 04 ngày 04/10, việc 4.3. |
| WP2-137 | Nhận xét của Trí Tâm đã được nêu trong phiếu góp ý trước lượt Hiền đọc; loại trước theo phiếu tuần 04 ngày 04/10, việc 4.3. |
| WP2-572 | Nhận xét của Trí Tâm đã được nêu trong phiếu góp ý trước lượt Hiền đọc; loại trước theo phiếu tuần 04 ngày 04/10, việc 4.3. |
| WP2-261 | Nhận xét của Trí Tâm đã được nêu trong phiếu góp ý trước lượt Hiền đọc; loại trước theo phiếu tuần 04 ngày 04/10, việc 4.3. |
| WP2-394 | Nhận xét của Trí Tâm đã được nêu trong phiếu góp ý trước lượt Hiền đọc; loại trước theo phiếu tuần 04 ngày 04/10, việc 4.3. |
| WP2-166 | Nhận xét của Trí Tâm đã được nêu trong phiếu góp ý trước lượt Hiền đọc; loại trước theo phiếu tuần 04 ngày 04/10, việc 4.3. |

Nguồn chung: phiếu góp ý tuần 04 ngày 04/10, việc 4.3, được lưu dấu trong eligibility v1.0 ngày 05/10 và protocol v1.4 §4; phiếu tuần 06 ngày 17/10, việc 6.3 xác nhận lại hai nhóm lý do. Bản DOCX 02/10 và 04/10 không còn tại đường dẫn cũ trong phiên này: bảng dẫn **quyết định loại của phiếu 04/10**, không tự gán phiếu nào là lần đầu nêu tên từng bài trong bảy bài. Có thể bổ sung trang/mục của phiếu cũ khi nhóm cung cấp lại; danh sách loại và kết quả không thay đổi.

## 5. Giới hạn và việc chưa hoàn tất

> Trước khi đọc (13/10), Hiền đã biết tổng số câu trả lời của Trí Tâm (giữ / loại / để trống) qua phiếu góp ý 02/10 và 04/10, và đã đọc nhận xét của Trí Tâm về 7 bài được các phiếu trước nêu tên (đã loại khỏi kappa). Hiền không mở tệp sàng lọc v0.13/v0.14 trước khi đọc. AI chỉ dịch và tóm tắt, không gợi ý giữ/loại.

Mẫu nhỏ (20 bài), được chọn sau khi loại 10 bài có tiếp xúc trước. Bootstrap không khắc phục lịch sử tiếp xúc, hỗ trợ AI hay cách chọn mẫu. Không diễn giải đây là hai lượt đọc hoàn toàn độc lập hoặc dùng κ làm tỷ lệ sàng lọc đúng. Chênh lệch sử dụng “chưa chắc” và khoảng tin cậy phải đi cùng con số 0,19. Việc 6.2 còn ba bất đồng cần trao đổi trực tiếp giữa Tâm và Hiền; báo cáo này không hòa giải thay người đọc.

## 6. Sản phẩm và cách tái kiểm

- [KAPPA_REPORT v1.0 JSON](../du_lieu/20261019_WP2_KAPPA_REPORT_v1.0.json): bảng có trục, cặp gốc, khoảng tin cậy, hash và giới hạn.
- [KAPPA_ELIGIBILITY_INTERNAL v1.1](../du_lieu/20261019_WP2_KAPPA_ELIGIBILITY_INTERNAL_v1.1.json): đã nhận phiếu Hiền, κ và lý do loại; giữ nguyên 20/10 mã. Commit cùng báo cáo.
- [Mã tái lập](../du_lieu/20261019_WP2_kappa_report_v1.0.py): cần NumPy và openpyxl, đọc nguồn rồi kiểm bằng `python BaoCao/TriTam/du_lieu/20261019_WP2_kappa_report_v1.0.py --check`. `--output-dir <thư mục mới>` xuất bản tính để đối chiếu, không ghi đè sản phẩm.

Giữ nguyên BLIND_FOLLOWUP v1.0, eligibility v1.0, các phiếu nguồn và PRISMA v0.13. PRISMA sẽ cập nhật một lần ở việc 6.6 theo phiếu tuần 06. AI chỉ soạn/tính/kiểm trong gói này; chưa gửi hoặc được Hiền/Thành nghiệm thu.
