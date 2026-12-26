# LUẬT CHUNG CỦA NHÓM DART-ICD-10

> Cập nhật: 26/12/2026 (QĐ46). Áp dụng cho cả nhóm và mọi công cụ AI chạy trong repo. `git pull` là có bản mới.
> Chỉ Bá Thành sửa. Thấy sai hoặc thiếu thì nhắn Bá Thành.
> HD05 = hướng dẫn của thầy 05/11/2026. HD31 = hướng dẫn 31/07/2026.

## 1. Năm câu phải nhớ

1. Người quyết định, bác sĩ duyệt phần y khoa, chỗ nào có AI thì khai (`rules/DUNG_AI.md`).
2. Không sửa, không xoá thứ đã khoá hay đã nộp. Sửa = tệp mới, phiên bản mới.
3. «Xong» phải có tệp, phiên bản, ngày, người kiểm. Thiếu thì ghi PENDING.
4. Pilot 100 ca đang **đóng**. Chỉ mở khi đủ bảy điều kiện và có biên bản GO của thầy (`rules/WP6_WP7.md`).
5. Không đưa bệnh án thật vào đề tài.

## 2. Đọc tệp nào

| Bạn đang làm | Đọc |
|---|---|
| Việc gì cũng vậy | Tệp này và `rules/DUNG_AI.md` |
| Tìm, sàng lọc tài liệu | `rules/WP2.md` |
| Mô phỏng, baseline | `rules/WP3.md` |
| Sổ mã, ca bệnh, phiếu gán nhãn | `rules/WP4_WP5.md` |
| Nguồn ca, đạo đức, pilot | `rules/WP6_WP7.md` |
| Thống kê, go/no-go | `rules/WP8.md` |
| Việc tuần này của mình | Bản mới nhất mang tên mình trong `BaoCao/BaThanh/file_nop/huong_dan_thanh_vien/` |

## 3. Khi các bản lệch nhau

1. **Hướng dẫn của thầy**, bản mới thắng bản cũ: HD05, rồi HD31 (trong `docs/document/`). Bản tóm tắt:
   `BaoCao/BaThanh/file_nop/quyet_dinh/20261226_TONG_HOP_HUONG_DAN_GVHD_v1.0.md`.
2. **Biên bản đã ký** của Bá Thành và `governance/DEVIATION_LOG.csv`.
3. **Thư mục `rules/`.**
4. **Hướng dẫn riêng** từng người.
5. **`AGENTS.md` trên máy mỗi người**: sổ riêng, được làm chặt thêm, không được nới luật ở trên.

Thấy trái nhau thì dừng và hỏi, không tự chọn. Thầy chưa trả lời thì ghi «đã báo thầy, chờ», không ghi «thầy duyệt».

## 4. Sáu nguyên tắc bắt buộc (HD31 mục 1.1)

1. **Không đổi** `A_sup`, `A_cond`, `q_vote`, `q_sup` trong pilot nếu chưa có biên bản sửa protocol.
2. **Không dùng cùng một tập** để chọn mô hình, chọn γ, hiệu chỉnh conformal và đánh giá cuối.
3. **Không tuyên bố guarantee trên OOD**; chỉ báo coverage thực nghiệm hoặc kết quả sau tái hiệu chỉnh.
4. **Không gọi nhiệm vụ này là clinical coding hay chẩn đoán tự động.**
5. **Không chọn lọc kịch bản HNCS có lợi**; báo cả kết quả âm.
6. **Mọi thay đổi** mã, guideline, sổ mã, dữ liệu có phiên bản, ngày khoá, log sai lệch.

## 5. Được nói gì, không được nói gì (HD31 mục 13.3)

| Được | Không được |
|---|---|
| Dự đoán tập khi chuyên gia bất đồng | Chẩn đoán tự động |
| Kiểm soát rủi ro khi dữ liệu exchangeable | Đáng tin dưới OOD |
| ICD là không gian chuẩn hoá nhãn | Clinical coding chính thức |
| Đóng góp benchmark, thực nghiệm; có kết quả âm | «first», «novel», «đầu tiên» (WP2 chưa xong) |
| Mô phỏng trên dữ liệu tổng hợp | Hiệu quả lâm sàng; gọi ca giả định là «dữ liệu bệnh nhân thật» |

## 6. Thế nào là «xong» (HD05 mục 2–7)

- Có đủ: tệp trong repo, phiên bản, ngày, người làm, **người khác kiểm**, lệnh đã chạy và kết quả thật.
- Không viết «chắc là chạy được», «về cơ bản đã xong». Chưa kiểm thì nói chưa kiểm.
- Kết quả âm và việc chưa làm phải ghi ra. Không bỏ mẫu, không gộp nhãn để số đẹp hơn.

## 7. Quy ước làm việc

- **Tên tệp mới:** `YYYYMMDD_<workpackage>_<artifact>_vX.Y.ext`, không «final» trước khi khoá release.
- **Chỗ nộp:** `BaoCao/<TÊN>/file_nop/` (báo cáo), `BaoCao/<TÊN>/du_lieu/` (dữ liệu, script). Không sửa tệp trong thư mục người khác.
- **Phiếu gốc bất biến.** Phiếu đọc, phiếu gán nhãn khoá bằng SHA-256; phân xử ghi ở tệp riêng.
- **Kết quả** kèm config, seed, commit hash, thời gian chạy.
- **`governance/DEVIATION_LOG.csv`:** quyết định đổi thì thêm dòng mới, không sửa dòng cũ. Chỉ người được Bá Thành giao mới thêm.
- **Git:** `git pull` trước khi làm; `git add` đúng tệp của mình, không `git add .`; không `git push --force`; không tải tệp qua trang
  GitHub.
- **Không lên git:** mật khẩu, khoá, email, danh tính bác sĩ, bệnh án. Bác sĩ chỉ ghi bằng mã (`D01`…).
- **Không tự liên hệ** bác sĩ, phòng khám khi Bá Thành chưa báo.

## 8. Phân công

| Người | Phụ trách |
|---|---|
| Bá Thành | Quyết định, điều phối, liên hệ thầy, bác sĩ, phòng khám, thư viện; phân xử WP2; WP11 |
| Trí Tâm | WP2 tìm kiếm, danh mục, người đọc A; WP3 baseline |
| Minh Hiền | WP2 người đọc B, kappa; WP8 thống kê, test |
| Văn Hoàng | WP4 sổ mã, WP5 phiếu và điều phối, WP6 hồ sơ |

## 9. Để công cụ AI trên máy mình đọc được luật

Thêm một dòng vào đầu `AGENTS.md` riêng của mình (tệp này không lên git):

```
Trước khi làm, đọc rules/LUAT_CHUNG.md, rules/DUNG_AI.md và tệp rules/ của gói việc đang làm.
```
