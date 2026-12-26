# Hướng dẫn việc tiếp theo — Minh Hiền · v1.9

- **Ngày:** 2026-12-26 · **Người viết:** Bá Thành · **Căn cứ:** D01 v1.6
  (`BaoCao/BaThanh/file_nop/quyet_dinh/20261226_DECISION_AND_DEVIATION_v1.6.md`) QĐ39, QĐ40, QĐ42–QĐ45; DEV-060.
- **Thay v1.8 (22/12).** Bốn việc của v1.8 đã xong. Bản này có hai việc mới. Mọi lệnh anh đã chạy thử; số ghi trong bản
  là số lệnh in ra.

## Nhận xét bài đã nộp

- **Nhiệm vụ 1 v1.8 (B1 v1.1, `b8092bb`) — PASS hình thức, sớm 2 ngày.** Mục 1 trùng từng chữ v1.0; mục 2–3 ra `0` tên công
  cụ AI; đủ 4 mục; hai mục cùng nói về 8 bài lệch (50 − 42). Trợ lý AI của anh không đọc nội dung mục 2–3, anh tự đọc.
- **Nhiệm vụ 2 v1.8 (bảng tiếp xúc R_B, `5a9ee03`) — PASS, sớm 3 ngày.** Chạy lại `dem`: `DEM: PASS`, `co 632`,
  `khong_nho 37`, `DUOC DOC 0`; sha256 `06064924…b573` khớp log.
- **Nhiệm vụ 3 v1.8 (rà bài Tâm v1.4, `e664e66`) — Đạt, sớm 3 ngày.** Mỗi bài một dòng, có lệnh và số. Em ghi cả điều chưa kiểm
  được (bản gốc ngoài repo, dòng «DA KHOA»).
- **Nhiệm vụ 4 v1.8 (kappa v1.1, `d32572c`) — PASS.** `Ran 10 tests`, `OK`; so với v1.0 chỉ khác đúng chỗ dòng 146.
- **Làm tốt:** em chỉ ra ngay cả hai bảng đều `DUOC DOC 0`. Nhờ vậy anh thấy luật cũ chặn cả WP2.
- **Trả lời câu em hỏi (rà v1.4, «thêm 26/12»):** em và Tâm **đọc cả 669 bài** ở lượt chính, đúng phân công của thầy (QĐ40). Con số 0
  là do luật «không AI» của anh chặt hơn thầy yêu cầu; anh đã sửa (QĐ45). Bài nào cũng ghi `prior_exposure = true`. Lượt chính
  mở khi anh khoá guideline v2.4. **Không sửa bảng đã khoá.**
- **Góp ý nhỏ:** tệp rà v1.4 còn giữ năm câu «Cần anh Thành quyết» đã trả lời. Bản sau bỏ câu đã xong, chỉ giữ câu còn mở.

## Tóm tắt 30 giây

- **Việc chính (31/12):** viết bộ test cho script phiếu v1.1. Anh viết script nên người khác phải kiểm.
- **Khi Tâm nộp (31/12):** rà PRISMA v1.3.
- **Test chỉ dùng chữ giả (`X01`, `BENH GIA 1`, `LOI KE GIA`). Không mở nội dung phiếu Văn Hoàng nộp 24/12.**

| # | Nhiệm vụ | v1.8 | Hạn |
|---|---|---|---|
| 1 | Bộ test script phiếu v1.1 | mới | **31/12** |
| 2 | Rà PRISMA v1.3 của Tâm | 3 | **31/12** |

**Luật chung của nhóm** nay nằm ở thư mục `rules/`. Đọc `rules/LUAT_CHUNG.md`, `rules/DUNG_AI.md`, `rules/WP2.md`, `rules/WP8.md` trước khi làm.
`AGENTS.md` trên máy em vẫn là sổ riêng, `git pull` không đụng tới.

Mọi lệnh chạy trong **Git Bash**, đứng ở gốc repo, sau `git pull`, bằng `python` hệ thống (openpyxl 3.1.5).

## Nhiệm vụ

### 1. Bộ test script phiếu v1.1 · hạn 31/12

**Để làm gì:** nhãn của bác sĩ sẽ đi qua script này để thành CSV cho phân tích của em. Script chép sai một ô mà không báo
là hỏng dữ liệu pilot. Đây là mã, nên dùng AI để viết được; ghi vào đầu tệp nếu có dùng.

**Làm thế nào:**

1. Script cần kiểm: `BaoCao/BaThanh/du_lieu/20261226_WP5_mau_gan_nhan_v1.1.py`. Bốn lệnh: `mau`, `gan-nhan`, `doc`,
   `phan-xu`. Xem trình tự ở `BaoCao/BaThanh/file_nop/20261226_MAU_GAN_NHAN_v1.1/README.md`.
2. Tạo `BaoCao/MinhHien/du_lieu/<YYYYMMDD>_WP5_mau_gan_nhan_test_v1.0.py`, dùng `unittest`, mọi tệp ghi vào thư mục tạm
   (`tempfile`). Điền phiếu bằng openpyxl, gọi script qua dòng lệnh. Đúng **tám** test:

| Test | Làm gì | Phải ra |
|---|---|---|
| T1 | Trọn vòng `mau` → điền → `gan-nhan` → điền → `doc` | 5 CSV; mã, lớp, điểm, phút × 60 trùng đúng thứ đã điền |
| T2 | Phiếu 1 chưa chọn cam kết | thoát ≠ 0, có «ô cam kết» |
| T3 | Phiếu 1 có mã `X02.1` | thoát ≠ 0, có «phải đúng 3 ký tự» |
| T4 | Phiếu 1 và phiếu 2 cùng có lỗi | một lần chạy in lỗi của **cả hai** phiếu |
| T5 | Phiếu 2, cột mã ghi `X01 BENH GIA 1`; ô người viết ghi `Ten_That` | in cả hai lỗi |
| T6 | Phiếu 3 tổng điểm 90 | thoát ≠ 0, có «cộng lại = 100» |
| T7 | `doc` bản xem trước | thoát ≠ 0, có «XEM TRƯỚC» |
| T8 | `phan-xu` từ CSV của T1 → điền → `doc` | `adjudication.csv` 2 dòng, đủ cột mà `experiments/analyze_pilot.py` đọc |

3. Chạy:

```bash
PYTHONIOENCODING=utf-8 python BaoCao/MinhHien/du_lieu/<YYYYMMDD>_WP5_mau_gan_nhan_test_v1.0.py
```

   Phải in `Ran 8 tests` và `OK`. Test nào đỏ vì script của anh sai thì **không sửa script**: để đỏ, nhắn anh tên test
   và dòng lỗi.

**Nộp:** commit `test(wp5): CLI tests for blank-form script v1.1 on placeholder text`, push, nhắn anh mã commit.

### 2. Rà PRISMA v1.3 của Tâm · hạn 31/12

**Để làm gì:** bản v1.2 khai thiếu 26 truy vấn arXiv, do hướng dẫn của anh đếm nhầm lượt thử thành truy vấn (QĐ43).

**Làm thế nào:** Tâm nộp 29/12. Chạy bốn ô nghiệm thu trong
`BaoCao/BaThanh/file_nop/huong_dan_thanh_vien/20261226_NHAN_XET_TRI_TAM_v1.9.md` và lệnh đếm ở bước 1 của tệp đó (phải in
`v0.3 12 truy van, xong 12` và `v0.4 15 truy van, xong 15`). Ghi vào
`BaoCao/MinhHien/file_nop/<YYYYMMDD>_RA_BAI_TRI_TAM_v1.5.md`, một dòng PASS/FAIL kèm lệnh.

**Nộp:** commit `docs(minhhien): review Tri Tam PRISMA v1.3`, push.

## Không được làm

- Không hỏi AI nhãn hay lý do giữ/loại, không để AI điền phiếu (DEV-060). AI viết mã test, chạy lệnh, kiểm định dạng thì được; dịch,
  tóm tắt abstract thì ghi nhật ký.
- Không dùng phiếu Văn Hoàng nộp 24/12 làm dữ liệu test. Không commit tệp `.xlsx`, `.csv` giả.
- Không sửa bảng tiếp xúc, log khoá, phiếu B, báo cáo B1 hay tệp đã nộp nào. Sửa = tệp mới, phiên bản mới.
- Không tạo phiếu đọc lượt chính trước khi anh mở (QĐ37, QĐ40).
- Không đổi ngưỡng (chỉ ở `governance/WP8_THRESHOLDS.json`); không sửa cột `impact` (hệ quả của một điểm lệch, đóng
  băng lúc duyệt) của `DEVIATION_LOG.csv`; không đổi nội dung quy tắc guideline.
- Không ghi «đã được Hội đồng Đạo đức thẩm định / chấp thuận / miễn» (DEV-057, `docs/KNOWN_LIMITATIONS.md` mục 12).
- Không dùng «first / novel / đầu tiên»; không gọi nhiệm vụ là «clinical coding» hay «chẩn đoán tự động».

## Khi vướng

Nhắn anh qua Zalo ba thứ: **nhiệm vụ số mấy**, **lệnh đã chạy**, **dòng lỗi cuối** (chép nguyên). Kẹt quá 30 phút thì
nhắn ngay, đừng đoán.

## Tiêu chí nghiệm thu

**Nhiệm vụ 1 — đạt khi:**

- ☐ Lệnh chạy test in `Ran 8 tests` và `OK` (hoặc test đỏ do lỗi script đã báo anh).
- ☐ Lệnh sau ra `8`:

```bash
grep -c "def test_" BaoCao/MinhHien/du_lieu/<tệp test>
```

- ☐ `git show --stat HEAD` chỉ có một tệp `.py`.

**Nhiệm vụ 2 — đạt khi:**

- ☐ Tệp rà v1.5 có một dòng PASS/FAIL cho PRISMA v1.3, kèm lệnh đã chạy.
