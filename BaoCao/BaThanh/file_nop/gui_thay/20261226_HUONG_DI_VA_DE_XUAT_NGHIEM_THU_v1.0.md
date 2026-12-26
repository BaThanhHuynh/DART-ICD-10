# DART-ICD-10 · Hướng đi tiếp theo và đề xuất nghiệm thu

- **Ngày:** 26/12/2026 · **Người gửi:** Bá Thành (trưởng nhóm) · **Bổ sung cho** báo cáo tuần 2 gửi ngày 09/12.
- **Căn cứ:** hướng dẫn của thầy ngày 31/07 và 05/11.

Thưa thầy, em gửi thầy bản tóm tắt để chốt hướng đi. Em xin thầy xem **mục 1** (ba câu cần thầy quyết) và **mục 3** (ba gói
đề nghị nghiệm thu). Các phần còn lại là thông tin kèm theo.

## 1. Ba câu xin thầy quyết

| Câu hỏi | Nhóm đề xuất | Trong lúc chờ | Ý kiến thầy |
|---|---|---|---|
| **Câu 1.** Giấy xác nhận có chữ ký của phòng khám Saigon Healthcare có đủ thay quyết định của hội đồng đạo đức để mở pilot không? | Nhóm xin giấy ngay. Nếu thầy thấy chưa đủ, nhóm liên hệ hội đồng đạo đức như mục 4.1 thầy hướng dẫn | Pilot vẫn đóng | |
| **Câu 2.** Trước khi có giấy, nhóm có được gửi 15 ca **giả định** cho bác sĩ gán thử không? | Được, vì không có dữ liệu người bệnh; từng bác sĩ ký giấy đồng ý trước | Chỉ chuẩn bị, chưa gửi ca | |
| **Câu 3.** Kết quả mô phỏng phụ thuộc hash seed của Python: giữ kết quả đã khóa và ghi hạn chế, hay sửa mã rồi chạy lại? | Giữ kết quả đã khóa, ghi rõ hạn chế, không mở thêm lượt xác nhận | Không sửa mã | |

Các câu khác trong báo cáo tuần 2 (người phân xử, bài tập huấn, nguồn thay Scopus/WoS, cách thử ca mới), em đọc lại thì thấy
hướng dẫn 05/11 đã có trả lời nên nhóm làm theo.

## 2. Thay đổi và đính chính từ 09/12

**Đính chính báo cáo tuần 2:**

- **Sổ mã (WP4) chưa xong.** Báo cáo ghi «Xong» là sai: 12 mã chưa có bác sĩ duyệt, 3 mã cần sửa. Trong 11 gói, hiện chỉ WP3 được
  nhóm coi là xong, và vẫn chờ thầy nghiệm thu.
- **PRISMA bản 1.2 ghi còn 26 truy vấn arXiv chưa chạy xong là sai.** Đó là 26 lượt thử bị lỗi rồi chạy lại; mọi truy vấn arXiv đều
  đã xong. Trí Tâm sửa ở bản 1.3 (hạn 29/12).

**Những chỗ có AI tham gia, em xin khai rõ:**

| Phần | AI đã làm gì | Cách xử lý |
|---|---|---|
| Sàng lọc tài liệu cũ | 640 quyết định giữ/loại do AI làm | Chỉ giữ làm lịch sử. Trí Tâm và Minh Hiền đọc lại cả 669 bài |
| Hai người đọc | Cả hai đã từng tiếp xúc kết quả AI; không có bài nào chắc chắn chưa tiếp xúc | Gắn cờ `prior_exposure` cho mọi bài, khai trong bài báo, không gọi là «đọc mù» |
| Sổ mã 15 mã | Câu chữ lấy từ bản nháp AI, có chỉnh theo ý kiến bác sĩ | Bác sĩ duyệt từng mã trước pilot |
| 20 ca đào tạo | AI soạn, ba bác sĩ đã gán nhãn | Chỉ dùng đào tạo. Lượt thử mới dùng 15 ca do bác sĩ viết |
| Ma trận so sánh công trình | Có cột tóm tắt của AI | Ô chưa đọc toàn văn ghi UNVERIFIED; điền lại từ toàn văn, có số trang |
| Mã chương trình | Có phần do AI viết | Có test và người khác kiểm; khai trong bài báo |

Nhóm đã ghi các quy tắc này vào sổ điểm lệch (DEV-060), dựa theo hướng dẫn 05/11 mục 2.1–2.5, 3.1 và 4.2.

**Kết quả mới:** lượt tập huấn 50 bài đã xong. Hai người đồng ý 42/50 bài, kappa 0,71 (khoảng tin cậy 95 %: 0,53–0,88). Số này
**chỉ để tập huấn**: người đọc A đã từng thấy nhãn AI của cả 50 bài, nên không dùng làm bằng chứng về độ nhất trí.

## 3. Đề xuất nghiệm thu

Nhóm chỉ đề nghị ba gói đã có đủ tệp dẫn chứng. Mỗi gói ghi cả phần chưa đạt.

| Gói | Đã có | Chưa đạt / giới hạn | Nhóm đề nghị | Kết luận của thầy |
|---|---|---|---|---|
| **WP1** Quản lý phiên bản | Bản phát hành v1.0 và tag trên GitHub; danh mục tệp có mã băm; nhật ký thay đổi; sổ điểm lệch 60 dòng | Còn câu hash seed (câu 3 mục 1) | **Đạt có điều kiện** | |
| **WP3** Mô phỏng HNCS và baseline | 12 ô, 200 lần lặp mỗi ô. HNCS tốt hơn baseline phẳng ở 2 ô, kém hơn 0 ô, không phân biệt được 10 ô. Bảng đủ 7 chỉ số so với hai đối chứng; đã bỏ câu «trội Pareto»; giữ mọi kết quả âm | Chạy lại trên môi trường mới: kết luận không đổi, nhưng bảng quyết định chỉ khớp 10/12 ô và 5/12 giá trị γ chọn ra khác. Chưa chạy trên máy khác. Bảng 7 chỉ số chưa có người ngoài tác giả kiểm độc lập. Chưa chạy lưới rộng (cây 12 nhãn, 9 kịch bản, nhiều mức α, δ) | **Đạt trong phạm vi đã chạy**: HNCS là biến thể dùng có điều kiện, không phải phương pháp chính | |
| **WP8** Luật phân tích pilot | Luật go/no-go bản 1.1 đủ chữ ký nhóm; ngưỡng không đổi; 29 test logic và 267 test chung đều qua (1 test bỏ qua) | Mới chạy trên dữ liệu giả. Sổ mã đổi thì phải chạy lại | **Đạt phần trước pilot** | |

**Chưa đề nghị nghiệm thu:**

| Gói | Vì sao | Khi nào đề nghị |
|---|---|---|
| WP2 Tài liệu | Chưa đọc kép lượt chính; mới tìm 4/7 nguồn | Đủ hai lượt đọc 669 bài và bài mới, phân xử hết, PRISMA khớp, ma trận có số trang toàn văn |
| WP4 Sổ mã | Chưa có bác sĩ duyệt từng mã | Đủ 15 mã có mã bác sĩ, ngày, kết luận |
| WP5 Hướng dẫn gán nhãn | Chưa thử trên ca mới | Ba bác sĩ gán xong 15 ca mới; không còn lỗi hướng dẫn nghiêm trọng |
| WP6 Đạo đức | Chưa có văn bản phòng khám | Có giấy có số, ngày, chữ ký và thầy trả lời câu 1 |
| WP7, WP9, WP10 | Chưa được mở | Sau biên bản GO của thầy |
| WP11 Bài báo | Mới có dàn ý | Sau khi WP2 chốt được vị trí của bài |

## 4. Hướng đi tiếp theo

Hai nhánh chạy song song, không chờ nhau:

| Nhánh | Các bước | Việc gần nhất |
|---|---|---|
| **A. Tài liệu** | Chốt hướng dẫn sàng lọc 2.4 → Trí Tâm, Minh Hiền đọc 669 bài → phân xử → đọc toàn văn 5–10 bài gần nhất → định vị bài báo | Chốt hướng dẫn 2.4 trước 05/01/2027. Song song: hỏi thư viện về Scopus/WoS; không có thì dùng OpenAlex/Semantic Scholar |
| **B. Dữ liệu bác sĩ** | Bác sĩ duyệt 15 mã → bác sĩ viết 15 ca mới → ba bác sĩ khác gán độc lập → trao đổi → xét cổng WP5 | Xin giấy phòng khám và nhờ bác sĩ trước 05/01/2027 |

Khi cả hai nhánh và WP6 đạt, nhóm xin thầy họp xét **bảy điều kiện mở pilot** (hướng dẫn 05/11 mục 4.3). Trước đó pilot 100 ca
vẫn **NO-GO**.

**Tiến độ:** so với mốc đợt B của thầy (13–26/11), nhóm đang **trễ một tháng**. Lý do chính: phải đọc lại tài liệu từ đầu, chưa
có bác sĩ duyệt sổ mã, và chưa có giấy phòng khám.

**Phạm vi được nói tới lúc này:** mọi kết quả đều là mô phỏng trên dữ liệu tổng hợp. Nhóm không tuyên bố tính mới, không kết luận
lâm sàng, và không bảo đảm khi dữ liệu lệch phân phối (coverage chỉ khoảng 0,53 so với mục tiêu 0,90).

## 5. Nhờ thầy hỗ trợ, nếu tiện

- Giới thiệu một bác sĩ duyệt sổ mã hoặc viết ca.
- Cho nhóm một buổi gặp hoặc gọi khoảng 15 phút để chốt mục 1 và mục 3.

## 6. Tệp dẫn chứng

Tất cả nằm trong repo github.com/BaThanhHuynh/DART-ICD-10.

| Gói | Tệp |
|---|---|
| WP1 | `release/v1.0/`, `governance/MANIFEST.csv`, `governance/DEVIATION_LOG.csv`, `CHANGELOG.md`; tag `v1.0-wp3-confirmatory` |
| WP3 | `results/confirmatory/decision_table.csv`, `BaoCao/TriTam/file_nop/20261113_DECISION_WP3_v2.1.md`, `BaoCao/TriTam/file_nop/20261113_WP3_HNCS_RISK_TRADEOFF_REPRO_v1.1.md`, `BaoCao/TriTam/file_nop/20261201_WP3B_BASELINE_REPORT_v1.7.md`, `BaoCao/BaThanh/file_nop/wp_ky_thuat/20261105_WP3_TAI_LAP_MOI_TRUONG_SACH_v1.0.md`, `docs/KNOWN_LIMITATIONS.md` |
| WP8 | `BaoCao/BaThanh/file_nop/wp_ky_thuat/20261116_WP8_GO_NOGO_RULES_v1.1.md`, `governance/WP8_THRESHOLDS.json`, `BaoCao/MinhHien/file_nop/20261121_WP8_PREPILOT_VALIDATION_v1.0.md`, `BaoCao/MinhHien/du_lieu/20261127_WP8_logic_test_v1.2.py` |
| WP2 | `BaoCao/MinhHien/file_nop/20261225_WP2_B1_BAO_CAO_v1.1.md`, `BaoCao/MinhHien/du_lieu/20261221_WP2_B1_KAPPA_v1.0.json`, `BaoCao/TriTam/du_lieu/20261113_WP2_MASTER_REGISTRY_v2.2.csv` |
| WP4–WP6 | `BaoCao/VanHoang/du_lieu/20261122_WP4_CODEBOOK_REVIEW_v1.1.csv`, `BaoCao/VanHoang/file_nop/20261216_WP5_CLINICAL_REVIEW_AND_NEW_TRIAL_v1.3.md`, `BaoCao/VanHoang/file_nop/20261216_WP6_HO_SO_DU_LIEU_DAO_DUC_v1.5.md` |
