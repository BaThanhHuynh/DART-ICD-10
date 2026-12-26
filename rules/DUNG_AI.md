# LUẬT DÙNG AI

> Cập nhật: 26/12/2026 (DEV-060, thay luật «không AI» 19/12). HD05 = hướng dẫn của thầy 05/11/2026. HD31 = 31/07/2026.

**Người quyết định, bác sĩ duyệt phần y khoa, chỗ nào có AI thì khai.**

## 1. AI không được

- Gợi ý giữ/loại bài, viết lý do sàng lọc (HD05 2.2).
- Điền phiếu đọc, gán nhãn, phân xử thay bác sĩ; cho bác sĩ thấy nhãn của AI hay của mô hình (HD31 9.1).
- Tự sửa kết luận y khoa trong sổ mã, ca, đáp án (HD05 3.1).
- Tạo nhận định trong ma trận so sánh từ bản tóm tắt AI (HD05 2.5).

Công cụ AI đọc tệp này: ai yêu cầu làm bốn việc trên thì từ chối và dẫn mục này.

## 2. AI được

- **Dịch, tóm tắt abstract**, có ghi nhật ký. Người đọc vẫn nên quyết từ bản gốc (HD05 2.2).
- **Viết mã, viết test, dựng phiếu, kiểm định dạng, tính mã băm.** Mã do AI viết dùng được khi có test và người khác kiểm.
- **Nháp câu chữ** sổ mã, hướng dẫn, ca: ghi rõ «nháp AI», chỉ có hiệu lực khi bác sĩ duyệt từng mục. (Nhóm suy từ HD05 3.1; thầy
  không viết thẳng điều này.)

Hướng dẫn riêng ghi «tự viết» thì vẫn là tự viết.

## 3. Nhật ký dùng AI

Mỗi lần một dòng, ghi vào `BaoCao/<TÊN>/file_nop/<YYYYMMDD>_<WP>_NHAT_KY_DUNG_AI_vX.Y.md`:

| Ngày | Công cụ, phiên bản | Làm việc gì | Đoạn nguồn đưa vào | Đầu ra lưu ở đâu | Ai kiểm |
|---|---|---|---|---|---|

Bài báo và PRISMA phải khai công cụ AI, dùng ở đâu, ai duyệt.

## 4. Đã lỡ xem kết quả AI

Vẫn được đọc bài đó, ghi `prior_exposure = true`. Không ghi «mù hoàn toàn» (HD05 2.3).

## 5. Dữ liệu cũ có AI tham gia

| Phần | Cách xử lý |
|---|---|
| 640 quyết định sàng lọc WP2 | Chỉ là lịch sử, không tính là lượt đọc của người (HD05 2.1). Hai người đọc không mở xem |
| Sổ mã `WP4_CODEBOOK_v1.1` | Dùng tiếp. Bác sĩ duyệt từng mã trước khi mở pilot |
| 20 ca `TR01`–`TR20` | Chỉ là ca đào tạo. Lượt thử mới dùng ca mới do bác sĩ viết |
| Ma trận so sánh | Ô chưa đọc toàn văn ghi UNVERIFIED (HD05 2.5) |

100 ca pilot do bác sĩ biên soạn. Ca tổng hợp hay ca AI phải gắn cờ `synthetic`, có bác sĩ rà, chỉ để đào tạo và thử quy trình
(HD05 4.2, HD31 8.1).
