# Quyết định và điểm lệch · v1.6 (D01)

- **Ngày:** 2026-12-26 · **Người quyết:** Bá Thành (trưởng nhóm) · **Người soạn:** trợ lý AI, theo uỷ quyền trong phiên.
  **Bá Thành ký 26/12/2026** (duyệt trong phiên). QĐ39–QĐ46 có hiệu lực từ ngày ký.
- **Thay cho:** `20261222_DECISION_AND_DEVIATION_v1.5.md` (giữ nguyên). v1.6 thêm QĐ39–QĐ46, cập nhật trạng thái WP.
  QĐ1–QĐ38 giữ như v1.5, **trừ QĐ33 và QĐ35(d)** do QĐ45 thay. Thêm một dòng DEV: DEV-060.
- **Quy tắc giữ nguyên** (GVHD mục 8): mỗi dòng «xong» dẫn tệp có phiên bản, ngày, người kiểm và PASS / FAIL / PENDING.
- **Giới hạn của bản soạn:** khi rà bài 23–26/12 trợ lý chỉ kiểm cấu trúc, băm, chạy lại lệnh và rà nguồn gốc. Trợ lý **không** đọc
  hay đánh giá lời kể, sổ mã, đáp án của Văn Hoàng, nhãn, lý do sàng lọc, mục 2–3 báo cáo B1.

## 1. Quyết định ngày 26/12

| QĐ | Nội dung | Bằng chứng | DEV | Trạng thái |
|---|---|---|---|---|
| QĐ39 | **Nhận bài Trí Tâm và Minh Hiền 23–26/12.** Tâm: so cột PASS (`reader_id` 50, `prior_exposure` 50, 12 cột còn lại 0); bảng tiếp xúc R_A PASS. Hiền: báo cáo B1 v1.1 PASS hình thức (mục 1 trùng từng chữ v1.0, 4 mục, 0 tên công cụ AI ở mục 2–3, 8 bài lệch ở cả hai mục); bảng tiếp xúc R_B PASS; script kappa v1.1 PASS (10/10 test, chỉ khác dòng 146); rà bài Tâm v1.4 đạt. Cả hai nộp trước hạn. | `f5cc968`, `93e3b41`, `b8092bb`, `5a9ee03`, `d32572c`, `e664e66`; chạy lại 26/12 | — | Ký 26/12 |
| QĐ40 | **WP2: Trí Tâm và Minh Hiền đọc cả 669 bài ở lượt chính**, đúng phân công của thầy (05/11 mục 2.3). Con số `DUOC DOC 0` ở hai bảng tiếp xúc (R_A: 334 `co`, 335 `khong_nho`; R_B: 632 `co`, 37 `khong_nho`) là do luật cũ QĐ35(d), nay bỏ. Mọi bài ghi `prior_exposure = true` cho cả hai người, kể cả `khong_nho`. Hai người không xem quyết định AI, lý do AI, danh sách 191 bài hay phiếu của nhau. Không sửa bảng đã khoá. Điều kiện mở: xem mục 2. | `BaoCao/TriTam/du_lieu/20261223_WP2_BANG_TIEP_XUC_KHOA_LOG_v1.0.csv`; `BaoCao/MinhHien/du_lieu/20261223_WP2_BANG_TIEP_XUC_KHOA_LOG_v1.0.csv`; `BaoCao/TriTam/file_nop/20261223_WP2_NHAT_KY_DUNG_AI_v1.1.md` | DEV-060 | Ký 26/12 |
| QĐ41 | **Văn Hoàng 24/12 (`40065ed`): diễn tập chưa đạt, làm lại.** Phiếu 1, 2 điền chữ thật thay vì chữ giả; dừng ở bước 3 vì mở hai tệp «xem trước» tưởng là phiếu 3, 4; chưa có tệp diễn tập. Hai phiếu này **không nhận làm dữ liệu**: sổ mã đã có bản v1.1, chỉ bác sĩ được sửa phần y khoa; 11/15 mã dài hơn ba ký tự và 15 mã trải khoảng 10 chương (hướng dẫn 31/07 mục 6.2–6.3: mã ba ký tự, 2–3 chương); phiếu 1 chưa chọn cam kết; cột mã của phiếu 2 ghi chữ, không ghi mã; ca phải do bác sĩ viết (05/11 mục 4.2). Tệp giữ nguyên trong repo làm lịch sử, không xoá. Một phần lỗi do phiếu v1.0: bản xem trước trông như phiếu điền được. | `BaoCao/VanHoang/du_lieu/20261224_WP5_DIEN_TAP_PHIEU_TRONG_v1.0/`; `gan-nhan` từ chối: «ô cam kết … chưa chọn «Có»» | — | Ký 26/12 |
| QĐ42 | **Bộ phiếu trống v1.1 thay v1.0.** Bản xem trước ghi «KHÔNG ĐIỀN», khoá mọi ô, `doc` từ chối; phiếu 1, 2 tự báo thiếu cam kết, mã sai dạng, tên thật; `gan-nhan` in mọi lỗi một lần. Thử trọn vòng bằng chữ giả, công thức kiểm bằng Excel thật. | `BaoCao/BaThanh/file_nop/20261226_MAU_GAN_NHAN_v1.1/`; `BaoCao/BaThanh/du_lieu/20261226_WP5_mau_gan_nhan_v1.1.py` | — (công cụ, không đổi protocol) | Ký 26/12 |
| QĐ43 | **Đính chính PRISMA: không còn truy vấn arXiv nào thiếu.** Hướng dẫn v1.4 (dòng 269) và v1.5 (dòng 276) của Bá Thành viết «26 truy vấn chưa chạy xong». Sai: 26 là số **lượt thử** hỏng trong nhật ký; mọi truy vấn đều có lượt `complete` sau đó (v0.3: 12/12; v0.4: 15/15, ngày 16/09). 804 là tổng đủ, không phải số tối thiểu. Trí Tâm ra PRISMA v1.3. Lỗi của hướng dẫn, không phải của Tâm. | `BaoCao/TriTam/du_lieu/20260917_WP2_DATABASE_EXPORTS_v0.4/search_log.json` | — | Ký 26/12 |
| QĐ44 | **Hạn mới.** Văn Hoàng: khai nguồn gốc phiếu 24/12 **28/12**, diễn tập lại **30/12** (thay hạn 29/12). Trí Tâm: PRISMA v1.3 **29/12**. Minh Hiền: bộ test phiếu v1.1 **31/12**; rà PRISMA v1.3 **31/12**. | Ba tệp `20261226_NHAN_XET_*` | — | Ký 26/12 |
| QĐ45 | **Luật dùng AI trở về đúng hướng dẫn của thầy**, thay luật «không AI» 19/12 (QĐ33, DEV-059). Người quyết định, bác sĩ duyệt phần y khoa, chỗ nào có AI thì khai. AI không được gợi ý giữ/loại, không gán nhãn, không tự sửa kết luận y khoa, không tạo nhận định ma trận từ tóm tắt AI. Được dịch, tóm tắt abstract có nhật ký. **Hệ quả:** sổ mã v1.1 dùng tiếp, bác sĩ duyệt từng mã; 20 ca cũ giữ làm ca đào tạo; 640 quyết định AI vẫn chỉ là lịch sử; mã do AI viết dùng được khi có test và người khác kiểm. | `rules/DUNG_AI.md`; hướng dẫn 05/11 mục 2.1–2.5, 3.1, 4.2; 31/07 mục 8.1, 9.1 | **DEV-060** | Ký 26/12 |
| QĐ46 | **Luật chung của cả nhóm nằm ở thư mục `rules/`, lên git:** `LUAT_CHUNG.md`, `DUNG_AI.md` và một tệp cho mỗi gói việc, đều dẫn mục hướng dẫn của thầy. Chỉ Bá Thành sửa. `AGENTS.md` trên máy mỗi người vẫn là sổ riêng, không lên git, được làm chặt thêm nhưng không nới luật. | `rules/` | — | Ký 26/12 |

## 2. QĐ40 — điều kiện mở lượt chính WP2

| Điều kiện | Trạng thái |
|---|---|
| Hai bảng tiếp xúc đã khoá | Đạt (23/12) |
| Báo cáo tập huấn B1 v1.1 | Đạt hình thức (QĐ39) |
| Guideline v2.4 chốt và khoá: sửa theo nguyên nhân 8 bài lệch của B1, ghi quy tắc `prior_exposure` của QĐ40 | **Còn thiếu.** Bá Thành chốt nội dung; Minh Hiền rà hình thức |
| Phiếu đọc lượt chính, 669 bài, khoá mẫu trước khi đọc | Tạo sau khi guideline khoá |

Bài báo phải khai: cả hai người đọc đều từng tiếp xúc kết quả AI, không có bài nào chắc chắn chưa tiếp xúc, nên kappa không
tách được nhóm «chưa tiếp xúc». Người phân xử là Bá Thành, cũng gắn cờ (05/11 mục 2.3 cho phép). 30 bài tập huấn và nguồn
OpenAlex/Semantic Scholar thay Scopus/WoS: đã có trả lời ở mục 2.2, 2.4. Căn cứ đầy đủ:
`20261226_TONG_HOP_HUONG_DAN_GVHD_v1.0.md`.

## 3. Trả lời bốn câu của Văn Hoàng (kế hoạch thử ca mới v0.1, mục 7)

Bá Thành duyệt 26/12. Riêng việc gửi ca giả định cho bác sĩ gán (câu 3) chờ thầy trả lời. Căn cứ: hướng dẫn 31/07 mục 6.4, 7.1, 7.2; hướng dẫn 05/11 mục 3.2, 4.2, 4.3, 9; DEV-057.

| Câu | Đề xuất |
|---|---|
| 1. Số ca, cơ cấu | **15 ca mới** như em đề xuất (thầy cho 10–20), không trùng 20 ca đào tạo và chưa xuất hiện trong buổi trao đổi. Đủ mọi loại ở bảng 7.1 và có ca ngoài sổ mã. 20 ca cũ không làm lại |
| 2. Bác sĩ | Ba bác sĩ, dùng lại D01–D03 được vì ca mới. Không cho xem đáp án hay nhãn của nhau |
| 3. Văn bản phòng khám | Không chặn sổ mã, viết ca, diễn tập: hướng dẫn 05/11 mục 9 cho làm tiếp «thử vignette mới trong phạm vi được phép», văn bản là điều kiện của **WP7** (mục 4.3). Gửi ca giả định cho bác sĩ gán: hỏi thầy một câu trước, và có giấy đồng ý của từng bác sĩ. Ca bệnh án thật vẫn cấm |
| 4. Người ký, gán lại | Bá Thành ký mở vòng thử, báo thầy. Một lượt gán là đủ; gán lại sau ≥ 14 ngày để dành cho pilot (05/11 mục 3.2) |

**Còn mở:** bác sĩ nào duyệt 15 mã, và bác sĩ nào viết ca. Người viết ca nên **khác** ba bác sĩ gán, không tự phân xử ca của mình
(05/11 mục 3.2, 4.2); không đủ người thì đánh dấu người viết cũng là người gán. Phiếu 2 còn thiếu một số trường nguồn gốc ca
(05/11 mục 4.2): bổ sung trước khi viết ca thật.

## 4. Trạng thái từng WP

| WP | Trạng thái | Bằng chứng / còn thiếu | Cổng |
|---|---|---|---|
| WP1 | Đã khoanh nguyên nhân hash seed | QĐ27; đã hỏi thầy ở báo cáo tuần 2, chưa trả lời. Tạm giữ hướng (a) như đã chốt 16/09 (DEV-012), không sửa mã | PENDING |
| WP2 | B1 xong (tập huấn). Lượt chính: Tâm, Hiền đọc 669 bài, gắn cờ | Guideline v2.4 (mục 2); PRISMA v1.3 (QĐ43); thư hỏi thư viện | PENDING |
| WP3 | Kết luận đã hiệu đính | Baseline v1.7 PASS (QĐ29). Mã do AI viết: dùng được, khai trong bài (QĐ45) | PASS (baseline) |
| WP4 | Sổ mã v1.1 dùng tiếp; hội đồng đã chọn 15/23 mã (DEV-032) | Bác sĩ duyệt từng mã: rà 22/11 còn 12 mã PENDING, 3 mã cần sửa | PENDING |
| WP5 | 20 ca đào tạo xong; 17 bất đồng đã có quyết định | Thử lại trên 10–20 ca mới do bác sĩ viết | PENDING |
| WP6 | Phòng khám thay HĐĐĐ (QĐ16) | Chưa có văn bản phòng khám | Đóng |
| WP7 | NO-GO / pending | 7 điều kiện GVHD 4.3; pilot chưa thu ca nào | Đóng |
| WP8 | Rules v1.1 ký đủ | QĐ34 | PASS (rules) |
| WP9–WP11 | Chưa bắt đầu | Mở sau WP7/WP8 | Đóng |

Mười tệp nộp: như D01 v1.5 mục 3, trừ D01 (tệp này) và D04 (v1.3 theo QĐ43).

## 5. Việc riêng của Bá Thành

Đã làm trong phiên 26/12: rà bài 23–26/12 · bộ phiếu v1.1 và script · tệp này · ba hướng dẫn `20261226_NHAN_XET_*`.

Còn lại, chỉ Bá Thành làm được:

1. Đã ký tệp này và đẩy lên `main` 26/12. Báo nhóm `git pull`.
2. Hỏi thầy qua Zalo; nội dung và dẫn chứng ở `gui_thay/20261226_HUONG_DI_VA_DE_XUAT_NGHIEM_THU_v1.0.md`. Báo cáo tuần 2 đã gửi, thầy chưa phản hồi. Gửi thư thư viện UTH (bảng bằng chứng gửi còn trống).
3. Nhờ bác sĩ (hỏi phòng khám) duyệt 15 mã và viết 15 ca mới.
4. Chốt guideline WP2 v2.4 để mở lượt chính (mục 2).
5. Vẫn treo: thư GVHD 30/11 (thay bằng việc 2), văn bản phòng khám.
