# Nhận xét và việc tiếp theo — Trí Tâm · v1.1

- **Ngày:** 2026-11-18 · **Người nhận xét:** Bá Thành · **Căn cứ:** D01 v1.1 (`20261116_DECISION_AND_DEVIATION_v1.1.md`)
  QĐ10, QĐ11, QĐ13, QĐ13b.
- **Thay v1.0 (16/11, chưa gửi).** Khác v1.0: thêm trạng thái kiểm lại ngày 18/11. Việc và hạn giữ nguyên.

## 1. Nhận xét

- **WP3 đạt.** `DECISION_WP3` v2.1 và D06 v1.1 được duyệt. Đề xuất DEV của em thành **DEV-052**. `docs/DECISION_WP3.md`
  đã có ghi chú hiệu đính dẫn về tệp v2.1 của em; câu gốc giữ lại.
- **Registry v2.2 khoá** (DEV-053): 726 bản ghi, 719 eligible. Ba điểm còn mở đã quyết: bản ghi không rõ ngày giữ
  `eligible=false`; 9 `legacy_seed` giữ, tính vào «nguồn khác» của PRISMA; ACM chờ thư viện tới 23/11.
- **Guideline:** Bá Thành đã chốt ba quy tắc và một bảng mã trong **v2.2** (DEV-054), dựa trên v2.1 của em. Đọc kỹ
  mục «Quy tắc đã chốt 16/11/2026».
- **Baseline v1.6 chưa đạt — trả lại.** Hai tệp metadata ghi `git_dirty=true`; không có fingerprint dataset; kiểm tra
  (d) «cùng input» vẫn PENDING.

## 2. Kiểm lại ngày 18/11

| Hạng mục | Kết quả 18/11 |
|---|---|
| Bài nộp mới từ 13/11 | Chưa có |
| Registry v2.2 | 726 dòng; SHA-256 `6916916c…65adf` khớp DEV-053 → chưa bị sửa, tốt |
| `20261109_WP3B_V1_6_CHECK_v1.0.json` | Vẫn `"git_dirty": true` → việc 2 chưa làm |
| Tệp abstract 9 `legacy_seed` | Chưa có → việc 1 chưa làm |
| `CHANGELOG.md` | Chưa có mục nào ngày 13–18/11 → việc 5 chưa làm |
| B1 | Chờ Minh Hiền rà hình thức guideline v2.2 (hạn mới 19/11) |

## 3. Việc làm tiếp

| # | Việc | Xong khi | Hạn |
|---|---|---|---|
| 1 | **Tệp bổ sung abstract cho 9 `legacy_seed`** — tệp mới trong `BaoCao/TriTam/du_lieu/`, mỗi dòng: `record_id`, nguồn abstract, ngày lấy. **Không sửa registry v2.2** (đã khoá, SHA-256 trong DEV-053). | Đủ 9 dòng; SHA-256 registry không đổi | 20/11 |
| 2 | **Baseline v1.7:** chạy lại trên cây git sạch (`git status` rỗng), `PYTHONHASHSEED=0`; ghi commit, fingerprint (SHA-256) từng dataset đầu vào; đóng kiểm tra (d) bằng cách so fingerprint hai phía. | Metadata `git_dirty=false`; có bảng fingerprint; (d) PASS hoặc FAIL kèm số | 20/11 |
| 3 | **B1 — đọc kép (người đọc A)** theo guideline v2.2, mẫu rút từ registry v2.2. Chỉ bắt đầu sau khi Minh Hiền rà xong hình thức v2.2. Dùng **chỉ** bảng `MA_LOAI_E v1.0`; survey liên quan ghi include với `[survey]` + định danh bài gốc. | Phiếu khoá SHA-256 trước khi so với người đọc B | theo lịch B1 |
| 4 | **PRISMA mới (D04)**, tách «nguồn khác» (9 `legacy_seed`, bài gốc từ survey chưa có trong registry) và hạn chế ACM nếu quá 23/11. | Có tệp có phiên bản; số khớp registry v2.2 | 26/11 |
| 5 | **`CHANGELOG.md`:** thêm mục 16/11 tách bốn phần mã · dữ liệu · protocol · kết quả (registry v2.2, guideline v2.2, DEV-052). | Có mục mới | 20/11 |

## 4. Cách kiểm

```bash
sha256sum BaoCao/TriTam/du_lieu/20261113_WP2_MASTER_REGISTRY_v2.2.csv
```

Kết quả phải bắt đầu `6916916c` như DEV-053. Baseline v1.7: chạy `git status --porcelain` ngay trước lượt chạy, phải
rỗng; ghi cả lệnh này vào metadata.

## 5. Lưu ý

- Registry, phiếu đã khoá và raw annotation **bất biến**: sửa thì ra tệp mới, phiên bản mới, dòng DEV mới.
- `MA_LY_DO v0.1` ngừng dùng từ 16/11; giữ tệp, không xoá.
- Không tuyên bố tính mới (cấm «first», «novel», «đầu tiên») cho tới khi WP2 xong.
- Không ghi pilot «đã được Hội đồng Đạo đức thẩm định / chấp thuận / miễn» (DEV-057, `docs/KNOWN_LIMITATIONS.md` mục 12).
- Chạy mọi script qua `.venv/Scripts/python.exe` với `PYTHONIOENCODING=utf-8`.
