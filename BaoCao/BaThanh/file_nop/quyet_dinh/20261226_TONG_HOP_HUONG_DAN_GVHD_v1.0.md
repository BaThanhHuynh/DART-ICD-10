# Tổng hợp hướng dẫn của thầy và đề xuất bước tiếp theo · v1.0

- **Ngày:** 2026-12-26 · **Người soạn:** trợ lý AI, cho Bá Thành. **Đề xuất, chưa phải quyết định**; quyết định nằm ở D01 v1.6.
- **Đã đọc:** hướng dẫn 31/07 (HD31), báo cáo chi tiết 31/07 (BC31), hướng dẫn 05/11 sau báo cáo tuần 1 (HD05). HD05 là
  bản mới nhất nên được ưu tiên khi khác nhau. Email của thầy về phòng khám (DEV-057) chưa có trong repo, chưa đọc được.
- **Giới hạn:** chỉ bàn quy trình. Không đề xuất mã, ca, nhãn hay quy tắc y khoa nào.
- **Cập nhật cuối ngày 26/12:** Bá Thành đổi luật dùng AI về đúng hướng dẫn của thầy (DEV-060). Các mục dưới đã sửa theo.

## 1. Ý thầy, gom lại

1. **Không thêm kiến trúc.** Giá trị bài nằm ở bằng chứng: tài liệu gần nhất, dữ liệu bác sĩ, đánh đổi báo cáo đủ.
2. **Ba tiêu chí quyết định bước sau** (HD05 mục 9): WP2 có hai người đọc và bằng chứng về bài gần nhất · WP5/WP6 có quy
   trình gán nhãn đạt và văn bản đạo đức phù hợp · WP3/WP8 kết luận đúng phạm vi, tái lập được.
3. **Pilot chỉ mở khi đủ cả bảy điều kiện** (HD05 mục 4.3). Thiếu một là NO-GO.
4. **«Xong» phải có tệp, phiên bản, ngày, người kiểm.** PENDING không được ghi là DONE.
5. **Bất đồng giữa bác sĩ là dữ liệu**, không phải lỗi. Không ép giống nhau, không sửa nhãn gốc.
6. **Dữ liệu từ AI không thay được người**, nhưng thầy không cấm mọi tiếp xúc: thầy yêu cầu gắn cờ và khai rõ.

## 2. Những chỗ nhóm đã hiểu lệch hoặc chưa theo kịp

| # | Thầy viết | Nhóm đang làm | Cần sửa |
|---|---|---|---|
| 1 | HD05 2.3: Trí Tâm và Minh Hiền đọc; đã tiếp xúc AI thì gắn cờ `prior_exposure` | Luật «không AI» 19/12 (DEV-059) chặt hơn thầy, làm WP2 đứng ở 0/669 và bỏ cả sổ mã, 20 ca | **Đã sửa:** DEV-060. Tâm, Hiền đọc cả 669 bài, gắn cờ |
| 2 | HD05 2.2–2.4 | Ba câu treo từ 05/11 (người phân xử, 30 bài tập huấn, nguồn thay Scopus/WoS) **thầy đã trả lời trong chính tài liệu** | Thôi hỏi, làm luôn. Xem mục 3 |
| 3 | HD05 3.2: thử quy trình trên 10–20 ca mới, chưa xuất hiện trong buổi trao đổi | 20 ca đào tạo đã xong, ca mới chưa có | **15 ca mới** do bác sĩ viết |
| 4 | HD05 3: bác sĩ xác nhận **từng mã** trong sổ | Rà 22/11: 12 mã PENDING, 3 mã cần sửa. Bước 20–25 mã ứng viên và hội đồng chọn đã làm ngày 16/10 (DEV-032) | Nhờ bác sĩ duyệt 15 mã |
| 5 | HD05 4.2: mỗi ca có 12 trường nguồn gốc; tách người viết ca khỏi người gán; người viết không tự phân xử | Phiếu 2 v1.1 chưa có chuyên khoa, phiên bản, quyền sử dụng, trạng thái QC, ngày tạo, cờ người viết cũng là người gán | Bổ sung ở phiếu 2 bản sau, trước khi viết ca thật |

Báo cáo tuần 2 và gói số liệu đã gửi thầy (Bá Thành xác nhận 26/12); tới 26/12 thầy chưa phản hồi. Luật «không AI» chỉ tồn tại
19–26/12 và chưa báo cáo thầy, nay đã thu lại nên không còn việc «làm lại từ đầu» phải xin thầy.

### Năm câu đã hỏi trong báo cáo tuần 2, thầy chưa trả lời

| Câu | Có phải chờ không? | Làm gì |
|---|---|---|
| 1. Hash seed | Không | Giữ hướng (a). Nhóm đã chọn từ 16/09 (`docs/KNOWN_LIMITATIONS.md` mục 11). Báo thầy; thầy muốn (b) thì chạy thành lượt mới |
| 2. Giấy phòng khám | Chờ **một nửa** | Xin giấy ngay: HD05 mục 4.1 đã nói phải có văn bản. Còn «giấy này đủ thay hội đồng đạo đức chưa» thì **chỉ thầy trả lời được**; chưa có thì pilot vẫn đóng |
| 3. Bác sĩ rà 12 mã | Không | Hỏi luôn bác sĩ phòng khám khi xin giấy; thầy giới thiệu thêm thì tốt |
| 4. Bốn câu của kế hoạch thử ca | Gần như không | Tài liệu của thầy trả lời đủ (D01 v1.6 mục 3); chỉ còn hỏi việc gửi ca giả định cho bác sĩ trước khi có giấy |
| 5. Ba câu WP2 | Không | Đã có trả lời, xem mục 3 |

Thầy im lặng **không** phải là đồng ý. Việc làm trước thì ghi «Bá Thành quyết, đã báo thầy», không ghi «thầy duyệt».

## 3. Ba câu không cần hỏi thầy nữa

| Câu treo | Câu trả lời đã có trong HD05 |
|---|---|
| Ai phân xử WP2? | 2.3: người độc lập, đủ chuyên môn, «có thể là Bá Thành hoặc người được chỉ định». Bá Thành làm, gắn cờ `prior_exposure` |
| 30 bài ngày 13/10 làm tập huấn? | 2.2: 30–50 bài tập huấn, tách khỏi tập tính đồng thuận chính. B1 (50 bài) đúng khuôn |
| Không có Scopus/WoS thì sao? | 2.4: dùng OpenAlex/Semantic Scholar và truy trích dẫn, **ghi sửa protocol trước khi chạy**. Nhưng phải hỏi thư viện bằng văn bản trước; bảng bằng chứng gửi thư thư viện hiện còn trống |

## 4. Đề xuất theo từng gói

| Gói | Bước tiếp theo | Người | Xong khi |
|---|---|---|---|
| WP1/WP3 | Chọn hướng **(a)** cho hash seed: giữ kết quả đã khoá, khai `PYTHONHASHSEED=0`. Hợp với HD05 mục 5: «không tự mở thêm phép thử xác nhận». Ghi rõ lưới 12/30/40 nhãn, 9 kịch bản, nhiều α/δ chưa chạy | Bá Thành, báo thầy | Một dòng DEV và `KNOWN_LIMITATIONS.md` có đủ hai ý |
| WP2 lượt chính | Chốt guideline v2.4 → tạo phiếu → Tâm, Hiền đọc độc lập 669 bài, mọi bài `prior_exposure = true` | Bá Thành; Trí Tâm, Minh Hiền | Hai phiếu khoá SHA-256, đủ 669 bài, kappa tính trước phân xử |
| WP2 nguồn | Gửi thư thư viện; ghi sửa protocol; chạy OpenAlex/Semantic Scholar. ACM ghi «not searched / access limitation» nếu không vào được, không ghi 0 | Bá Thành, Trí Tâm | Ảnh thư đã gửi, `SEARCH_LOG`, registry bản mới. Bài mới cũng phải qua hai người đọc |
| WP2 bài gần nhất | Đọc toàn văn trước bốn công trình thầy tự nêu trong BC31 ([5] CRC, [6] partial-label, [7] ambiguous ground truth, [8] hierarchical/CRSVP). Không cần chờ sàng lọc | Trí Tâm, Minh Hiền | Mỗi ô có trang/định lý, `verified_by`, `verified_on`; ô chưa đọc ghi UNVERIFIED |
| WP4 | Bác sĩ duyệt sổ mã v1.1, bắt đầu từ 3 mã cần sửa rồi 12 mã chờ. Đối chiếu danh mục ICD-10 đang có hiệu lực | Bác sĩ; Văn Hoàng lo phiếu và biên bản | Mỗi mã có tên mã bác sĩ, ngày, kết luận |
| WP5 | Bác sĩ viết 15 ca mới → ba bác sĩ gán độc lập → trao đổi | Bác sĩ viết ca khác bác sĩ gán; Văn Hoàng điều phối | Cổng WP5 (HD05 3.2) đạt trên ca mới |
| WP6 | Lấy văn bản phòng khám có số, ngày, chữ ký; lưu bằng chứng email thầy; xin giấy đồng ý của từng bác sĩ | Bá Thành, Văn Hoàng | Thầy xác nhận bằng văn bản rằng giấy này đủ cho điều kiện 1 của mục 4.3 |
| WP7, WP9, WP10 | Không làm | — | Có biên bản GO của thầy |
| WP8 | Giữ ngưỡng. Khi có sổ mã mới thì đổi tệp sổ mã, chạy lại dữ liệu giả | Minh Hiền | Test xanh, có dòng DEV |

**WP5 có phải chờ văn bản phòng khám không?** HD05 mục 9 cho làm tiếp «thử vignette mới trong phạm vi được phép», còn văn bản
đạo đức là điều kiện của WP7. Vì vậy đề xuất không chặn sổ mã, viết ca và diễn tập. Riêng việc gửi ca giả định cho bác sĩ
gán thì hỏi thầy một câu cho chắc (mục 6). Ca bệnh án thật vẫn cấm.

## 5. Thứ tự làm

1. **Trước 28/12:** ký D01 v1.6, đẩy lên repo; hỏi thầy theo mục 6; gửi thư thư viện; gửi phòng khám thư xin giấy
   (`thu_ben_ngoai/20261118_WP6_THU_XIN_VAN_BAN_SAIGON_HEALTHCARE_v1.0.md`, sửa hạn 30/11 đã qua), hỏi luôn bác sĩ duyệt mã.
2. **Trước 05/01/2027:** chốt guideline v2.4; chốt bác sĩ duyệt mã, bác sĩ viết ca, bác sĩ gán.
3. **Hai nhánh song song** (HD31 mục 2: không chờ nhau):
   - Nhánh A: đọc kép 669 bài và nguồn bổ sung → phân xử → ma trận → định vị bài.
   - Nhánh B: duyệt 15 mã → 15 ca mới → gán → trao đổi → cổng WP5.
4. **Họp thầy xét bảy điều kiện mở pilot** khi hai nhánh và WP6 đạt.

Mốc của thầy cho đợt B là 13–26/11, nên nhóm đang trễ một tháng. Báo cáo tới nên ghi thẳng con số này.

## 6. Các ý hỏi thầy

Ba câu xin quyết, đề xuất nghiệm thu và tệp dẫn chứng: `../gui_thay/20261226_HUONG_DI_VA_DE_XUAT_NGHIEM_THU_v1.0.md`. Bá Thành hỏi
thầy qua Zalo.
