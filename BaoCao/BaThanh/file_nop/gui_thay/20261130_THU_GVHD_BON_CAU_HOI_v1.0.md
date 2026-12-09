# Thư gửi GVHD · bốn câu cần thầy/cô quyết · v1.0

- **Ngày soạn:** 2026-11-30 · **Người gửi:** Bá Thành · **Người soạn:** trợ lý AI. **Chưa gửi.** Bá Thành đọc, sửa
  lời xưng hô, tự gửi qua email; gửi xong lưu bản đã gửi vào `BaoCao/BaThanh/du_lieu/`.
- Bốn câu lấy nguyên từ D01 v1.1 mục 5; câu 4 có thêm phát hiện 30/11 (D01 v1.3 QĐ27).

---

**Tiêu đề:** [DART-ICD-10] Bốn câu cần thầy/cô quyết — báo cáo tuần 17/11–30/11

Kính gửi thầy/cô,

Em là Bá Thành, trưởng nhóm DART-ICD-10. Em gửi kèm báo cáo tuần 17/11–30/11 (`20261130_WEEKLY_REPORT_v1.1`) và xin
thầy/cô quyết bốn việc dưới đây. Nhóm chưa làm gì trái với các lựa chọn còn mở.

**1. Người phân xử WP2.** Nhóm đề xuất Bá Thành làm người phân xử, có gắn cờ `prior_exposure` (em đã đọc một phần bài
trước đó). Thầy/cô chấp nhận, hay chỉ định một người ngoài nhóm?

**2. 30 bài đọc mù ngày 13/10.** Nhóm muốn dùng 30 bài này làm tập huấn và loại khỏi phép tính kappa chính. Thầy/cô
đồng ý không?

**3. Nguồn thay Scopus/WoS.** Nếu thư viện UTH xác nhận không có quyền truy cập Scopus/WoS, nhóm xin sửa protocol để
dùng OpenAlex / Semantic Scholar kèm truy trích dẫn. Thầy/cô duyệt không?

**4. γ phụ thuộc hash seed của Python.** Thủ tục chọn γ chỉ tái lập được khi đặt `PYTHONHASHSEED=0`. Ngày 30/11 em
đã khoanh được nguyên nhân:

- Hàm sinh nhãn chuyên gia mô phỏng (`dart_icd_v2/simulation.py`, dòng 146) duyệt một tập (`frozenset`) theo thứ tự
  phụ thuộc hash, và rút một số ngẫu nhiên cho từng nhãn. Đổi hash seed thì nhãn rút ra đổi, nên dữ liệu mô phỏng đổi.
- Ba cách dựng tập (phẳng, HNCS, CRSVP) **không** phụ thuộc hash.
- Thử 200 ca với hash seed 0, 1, 2: dữ liệu ra ba bản khác nhau. Sắp thứ tự tập trước khi duyệt (`sorted`) thì ba bản
  giống nhau — nhưng cũng **khác** dữ liệu hiện có, kể cả dưới seed 0. Nghĩa là vá mã sẽ đổi kết quả đã khoá.

Em xin thầy/cô chọn:

- **(a)** Giữ nguyên mã và kết quả đã khoá; khai rõ hạn chế: kết quả tái lập được dưới `PYTHONHASHSEED=0`, nguyên
  nhân ở dòng trên.
- **(b)** Vá mã, ghi một dòng điểm lệch mới, chạy lại chọn γ và khối xác nhận như một lượt mới; kết quả cũ giữ làm
  bản lưu.

Em chưa sửa mã trong lúc chờ thầy/cô quyết. Script kiểm: `BaoCao/BaThanh/du_lieu/20261130_WP1_hash_seed_probe_v1.0.py`.

Em cảm ơn thầy/cô.

Bá Thành
