# Hướng dẫn việc tiếp theo — Văn Hoàng · v1.2

- **Ngày:** 2026-11-18 · **Người viết:** Bá Thành · **Căn cứ:** D01 v1.1 (`20261116_DECISION_AND_DEVIATION_v1.1.md`)
  QĐ12, QĐ14, QĐ16.
- **Thay v1.1.** Hạn giữ nguyên. Bản này viết lại cho dễ làm: mỗi việc có «để làm gì», các bước, điều kiện đạt và chỗ
  nộp. Số việc đánh theo thứ tự nên làm; cột «v1.1» trong bảng cho biết số cũ.
- **Hai chỗ sửa so với v1.1** (Bá Thành đã chạy thử ngày 18/11):
  - `out_of_codebook_flag` **không phải cột CSV**, mà là một khoá trong tệp cấu hình. Annotations chỉ cần thêm **một**
    cột `out_of_codebook`; adjudication thêm cột `out_of_codebook_final`.
  - «3 phiếu không có mã chính» trong v1.1 là **đếm sai do thiếu cột**. Khi đủ cột, lượt kiểm ra 0 phiếu như vậy. Ba
    phiếu đó thật ra là ba phiếu **ngoài sổ mã**: TR17 của D01, D02, D03 (vòng 1), M54.5.

## Tóm tắt 30 giây

- **Làm trước (20/11), theo đúng thứ tự:** thêm cột còn thiếu vào dữ liệu gán lại D01 → gộp với vòng 1 và chạy kiểm
  → viết README. Đã có sẵn script và lệnh trong việc 1–2; Bá Thành chạy thử thì ra «DAT».
- **Cùng hạn 20/11:** sổ bất đồng v1.1 (đóng BD017), sổ mã review v1.1 (bỏ 12 chữ «DONG_Y» không có nguồn), hồ sơ WP6
  v1.1 (đổi sang Phòng khám Saigon Healthcare, bỏ chữ «ĐÃ XÁC NHẬN» không có bằng chứng).
- **Sau đó:** ký WP8 v1.1 (23/11); viết D07, D08 cùng Bá Thành (26/11).
- **Mọi việc đều tạo tệp mới, phiên bản mới.** Không sửa tệp v1.0 nào.

| # | Việc | v1.1 | Hạn | Đạt khi |
|---|---|---|---|---|
| 1 | Thêm cột vào dữ liệu gán lại D01 | 6 | 20/11 | Thư mục `VONG2_LAN2_v1.1` có 17 dòng annotations, đủ cột |
| 2 | Gộp vòng 1 + lượt 2, chạy `workbook_check` v1.4 | 7 | 20/11 | Kết quả «DAT - 0 vi pham», chạy trên đường dẫn trong repo |
| 3 | README cho hai thư mục mới | 8 | 20/11 | Có câu giải thích vì sao debrief, adjudication trống |
| 4 | Sổ bất đồng v1.1 | 3 | 20/11 | BD017 có kết luận, ngày, người quyết |
| 5 | Sổ mã review v1.1 | 1 | 20/11 | Không dòng nào có verdict mà thiếu nguồn |
| 6 | Hồ sơ WP6 v1.1 | 2 | 20/11 | Mọi chữ «đã …» có bằng chứng; cổng theo QĐ16 |
| 7 | Ký WP8 v1.1 | 4 | 23/11 | Hàng «Văn Hoàng» có ngày |
| 8 | D07 và D08 (cùng Bá Thành) | 5 | 26/11 | Có hai tệp, dẫn phiên bản và ngày |

## Trước khi bắt đầu (5 phút)

1. Kéo bản mới nhất về: `git pull`.
2. Kiểm hai thứ:

```bash
ls BaoCao/VanHoang/du_lieu/20261112_WP5_VONG2_LAN2_v1.0/ BaoCao/VanHoang/du_lieu/20261014_WP5_VONG1_v1.0/
```

```bash
grep -c "DEV-057" governance/DEVIATION_LOG.csv
```

3. Lệnh 1 phải liệt kê hai thư mục, mỗi thư mục có `annotations.csv`, `plausibility.csv`, `debrief.csv`,
   `adjudication.csv`, `wp5_ngoai_so_ma.csv`. Lệnh 2 phải ra `1`. Thiếu thì **dừng, nhắn Bá Thành**: bản trên máy em
   chưa có tệp mới.
4. Mọi lệnh Python chạy từ thư mục gốc repo, qua `.venv/Scripts/python.exe`, có `PYTHONIOENCODING=utf-8` đứng trước.
   Thiếu biến này thì in tiếng Việt ra màn hình sẽ lỗi.
5. Trong các lệnh dưới, `<YYYYMMDD>` là ngày em làm, ví dụ `20261119`. Dùng **cùng một ngày** cho mọi tệp của việc 1–3.

## Việc 1 — Thêm cột vào dữ liệu gán lại D01 · hạn 20/11

**Để làm gì:** protocol v1.8 (DEV-042, DEV-051) bắt buộc mỗi phiếu ghi «ca này có nằm ngoài sổ mã không». Dữ liệu gán
lại D01 (lượt 2) thiếu cột đó nên lượt kiểm báo «KHONG DAT». Thông tin đã có sẵn trong `wp5_ngoai_so_ma.csv` (cột
`la_ngoai_so_ma`, lấy từ câu 2 của phiếu); chỉ cần chép sang đúng chỗ.

**Làm thế nào:**

1. Tạo tệp `BaoCao/VanHoang/du_lieu/<YYYYMMDD>_WP5_them_cot_ngoai_so_v1.0.py`, chép nguyên đoạn mã dưới:

```python
"""Them cot out_of_codebook (annotations) va out_of_codebook_final (adjudication) theo DEV-042.
Gia tri out_of_codebook lay tu cot la_ngoai_so_ma cua wp5_ngoai_so_ma.csv cung thu muc
(cung nguon cau 2 cua phieu). Ghi xuong dong LF.
Dung: python <tep nay> <thu muc ra> <thu muc vao 1> [<thu muc vao 2> ...]
Nhieu thu muc vao thi gop noi tiep theo dung thu tu."""
import csv
import sys
from pathlib import Path

ra, vao = Path(sys.argv[1]), [Path(p) for p in sys.argv[2:]]
ra.mkdir(parents=True)  # da co thu muc thi dung, khong ghi de
TEP = ["annotations", "plausibility", "debrief", "adjudication", "wp5_ngoai_so_ma"]

def doc(p):
    with open(p, encoding="utf-8", newline="") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)

for ten in TEP:
    cot, dong = None, []
    for d in vao:
        c, rows = doc(d / f"{ten}.csv")
        if ten == "annotations" and "out_of_codebook" not in c:
            ngoai = {(x["case_id"], x["annotator_id"]): x["la_ngoai_so_ma"]
                     for x in doc(d / "wp5_ngoai_so_ma.csv")[1]}
            c = c + ["out_of_codebook"]
            for x in rows:
                x["out_of_codebook"] = ngoai[(x["case_id"], x["annotator_id"])]
        if ten == "adjudication" and "out_of_codebook_final" not in c:
            c = c + ["out_of_codebook_final"]
        if cot is None:
            cot = c
        elif c != cot:
            sys.exit(f"{d / ten}.csv: cot khac voi thu muc truoc")
        dong += rows
    with open(ra / f"{ten}.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, cot, lineterminator="\n")
        w.writeheader()
        w.writerows(dong)
    print(ten, len(dong), "dong")
```

2. Chạy (một dòng, thay `<YYYYMMDD>` ở cả hai chỗ):

```bash
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe BaoCao/VanHoang/du_lieu/<YYYYMMDD>_WP5_them_cot_ngoai_so_v1.0.py BaoCao/VanHoang/du_lieu/<YYYYMMDD>_WP5_VONG2_LAN2_v1.1 BaoCao/VanHoang/du_lieu/20261112_WP5_VONG2_LAN2_v1.0
```

3. Màn hình phải in năm dòng: `annotations 17 dong`, `plausibility 53 dong`, `debrief 0 dong`, `adjudication 0 dong`,
   `wp5_ngoai_so_ma 17 dong`.
4. Kiểm dòng tiêu đề:

```bash
head -1 BaoCao/VanHoang/du_lieu/<YYYYMMDD>_WP5_VONG2_LAN2_v1.1/annotations.csv
```

   Phải ra: `case_id,annotator_id,round,annotated_at,primary_code,insufficient,time_spent_sec,notes,out_of_codebook`.

**Nghiệm thu — đạt khi:**

- ☐ Thư mục `<YYYYMMDD>_WP5_VONG2_LAN2_v1.1` có năm tệp CSV; annotations 17 dòng (không tính tiêu đề).
- ☐ Cột cuối annotations là `out_of_codebook`; cả 17 dòng ghi `false` (D01 lượt 2 không đánh ca nào ngoài sổ).
- ☐ `adjudication.csv` có cột cuối `out_of_codebook_final`.
- ☐ Thư mục v1.0 **không đổi**: `git status BaoCao/VanHoang/du_lieu/20261112_WP5_VONG2_LAN2_v1.0` không báo sửa.

**Nộp:** cùng lượt với việc 2 và 3.

## Việc 2 — Gộp vòng 1 + lượt 2 và chạy kiểm · hạn 20/11

**Để làm gì:** chứng minh bộ dữ liệu đủ khuôn để phân tích. Lượt kiểm cũ chạy trên thư mục tạm trong `AppData` của
máy em, nên không ai chạy lại được. Lần này chạy trên đường dẫn trong repo.

**Làm thế nào:**

1. Gộp (một dòng):

```bash
PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe BaoCao/VanHoang/du_lieu/<YYYYMMDD>_WP5_them_cot_ngoai_so_v1.0.py BaoCao/VanHoang/du_lieu/<YYYYMMDD>_WP5_GOP_VONG1_LAN2_v1.0 BaoCao/VanHoang/du_lieu/20261014_WP5_VONG1_v1.0 BaoCao/VanHoang/du_lieu/<YYYYMMDD>_WP5_VONG2_LAN2_v1.1
```

   Màn hình phải in `annotations 77 dong` (60 vòng 1 + 17 lượt 2) và `plausibility 229 dong`.
2. Chạy kiểm và lưu kết quả kèm lệnh, ngày, commit vào đầu tệp (chép cả khối, thay `<YYYYMMDD>` ở dòng đầu):

```bash
D=BaoCao/VanHoang/du_lieu/<YYYYMMDD>_WP5_GOP_VONG1_LAN2_v1.0
{ echo "Lenh: .venv/Scripts/python.exe BaoCao/VanHoang/du_lieu/20261112_WP5_workbook_check_v1.4.py --du-lieu $D"
  echo "Ngay: $(date +%F) - Commit: $(git rev-parse --short HEAD)"
  PYTHONIOENCODING=utf-8 .venv/Scripts/python.exe BaoCao/VanHoang/du_lieu/20261112_WP5_workbook_check_v1.4.py --du-lieu $D
} > $D/KIEM_TRA_workbook_check.txt
```

3. Mở `KIEM_TRA_workbook_check.txt`, so với kết quả Bá Thành chạy thử ngày 18/11:
   - `DAT - 0 vi pham`
   - `Phieu khong co ma chinh …: 0`
   - `Phieu ngoai so ma: 3` — là TR17 của D01, D02, D03 (vòng 1), mã M54.5 («Đau thắt lưng cơ học…»).
4. Ra khác ba dòng trên thì **dừng**, gửi Bá Thành tệp kết quả. Đừng sửa script kiểm cho khớp.

**Nghiệm thu — đạt khi:**

- ☐ Tệp kết quả nằm trong thư mục gộp; hai dòng đầu ghi lệnh, ngày, commit.
- ☐ Kết quả «DAT - 0 vi pham».
- ☐ Đường dẫn trong tệp bắt đầu bằng `BaoCao/VanHoang/du_lieu/`, không có `AppData`.
- ☐ Ba phiếu ngoài sổ mã được ghi rõ ca, bác sĩ, vòng (ghi trong README ở việc 3).

**Nộp:** cùng lượt với việc 3.

## Việc 3 — README cho hai thư mục mới · hạn 20/11

**Để làm gì:** người đọc sau (và hội đồng chấm) phải hiểu thư mục này từ đâu ra, vì sao có tệp trống.

**Làm thế nào:** viết `README.txt` trong **mỗi** thư mục mới (`…_VONG2_LAN2_v1.1` và `…_GOP_VONG1_LAN2_v1.0`), mỗi tệp
khoảng 5–8 dòng, trả lời năm câu:

1. **Từ đâu ra:** thư mục vào nào, script nào (`<YYYYMMDD>_WP5_them_cot_ngoai_so_v1.0.py`), ngày chạy.
2. **Thêm gì:** cột `out_of_codebook` lấy từ `wp5_ngoai_so_ma.csv` (câu 2 của phiếu), theo DEV-042, DEV-051; cột
   `out_of_codebook_final` để trống vì chưa phân xử.
3. **Vì sao `debrief.csv`, `adjudication.csv` chỉ có tiêu đề:** Bá Thành hiểu là cả hai vòng chưa tới bước debrief và
   phân xử. Đúng thì ghi vậy; sai thì ghi lý do thật.
4. **Phiếu gốc ở đâu:** `20261112_WP5_VONG2_LAN2_v1.0/phieu_goc/` (không chép sang thư mục mới).
5. **Hạn chế:** script đọc phiếu v1.7–v1.9 không đọc được phiếu gán lại D01, vì phiếu này theo bố cục cũ (v1.6, mỗi ca
   22 dòng; script mới tính 14 dòng). Dữ liệu lượt 2 lấy từ CSV v1.0, không xuất lại từ phiếu.

   Riêng README thư mục gộp ghi thêm: ba phiếu ngoài sổ mã (TR17 · D01, D02, D03 · vòng 1 · M54.5).

**Nghiệm thu — đạt khi:**

- ☐ Hai README có đủ năm câu trên.
- ☐ Commit gồm: script, hai thư mục mới (CSV + README + tệp kết quả kiểm). Gợi ý lời commit:
  `data(wp5): add out_of_codebook column and rerun workbook_check v1.4 in repo`.
- ☐ Nhắn Bá Thành **một dòng DEV nháp**, ví dụ: «Thêm cột `out_of_codebook` cho lượt 2 D01 từ `wp5_ngoai_so_ma.csv`;
  không đổi nhãn; kiểm v1.4 DAT». Bá Thành cấp số DEV và ghi vào `DEVIATION_LOG.csv`, em không tự ghi.

**Nộp:** đẩy commit, nhắn Bá Thành mã commit (`git rev-parse --short HEAD`) và dòng DEV nháp.

## Việc 4 — Sổ bất đồng v1.1 · hạn 20/11

**Để làm gì:** BD017 (ca TR11) đang mở chỉ vì lúc đó D01 chưa nộp. Nay D01 đã nộp: lượt 2 ghi K35 `conditional`
(0 điểm), mã chính N70 — trùng D02, D03 và đáp án. Nên đóng dòng này.

**Làm thế nào:**

1. Chép `BaoCao/VanHoang/du_lieu/20261112_WP5_DISAGREEMENT_REGISTER_v1.0.csv` thành
   `BaoCao/VanHoang/du_lieu/<YYYYMMDD>_WP5_DISAGREEMENT_REGISTER_v1.1.csv`. Chỉ sửa tệp mới.
2. Tự kiểm bằng chứng:

```bash
grep "^TR11,D01,2" BaoCao/VanHoang/du_lieu/20261112_WP5_VONG2_LAN2_v1.0/plausibility.csv
```

   Phải thấy dòng `TR11,D01,2,K35,conditional,0`.
3. Sửa dòng BD017, **chỉ** các cột:
   - `label_D01`: `cho_phan_hoi` → `K35:conditional(0)`
   - `evidence`: `du_lieu/20261112_WP5_VONG2_LAN2_v1.0/plausibility.csv:line 31`
   - `date`: ngày em sửa
   - `decided_by`: tên người quyết (em đề xuất, Bá Thành duyệt)
   - `decision`: `dong: D01 luot 2 chon K35:conditional(0), trung D02/D03 va label_key`, rồi thêm một câu về email
     riêng 5a–5c của D01: đã trả lời (dẫn tên tệp) hoặc `chua tra loi email 5a-5c`.
4. Giữ nguyên cột `cause` (đó là lý do lúc mở dòng).
5. Có lỗi kỹ thuật của phiếu (ô khoá sai, công thức hỏng…) thì thêm dòng mới `BD018…` với `cause=technical_error`.
   Không có thì không thêm.

**Nghiệm thu — đạt khi:**

- ☐ Tệp v1.1 mới; v1.0 không đổi.
- ☐ BD017 có `label_D01`, bằng chứng, ngày, người quyết, kết luận.
- ☐ Ghi rõ email 5a–5c của D01: có hay chưa.

**Nộp:** đẩy tệp, nhắn Bá Thành duyệt dòng BD017.

## Việc 5 — Sổ mã review v1.1 · hạn 20/11

**Để làm gì:** tệp v1.0 ghi 12 mã «bác sĩ đồng ý» (`DONG_Y`) mà không có câu trả lời nào của bác sĩ làm nguồn. Chính
cột `review_status` của tệp đó ghi «chưa bác sĩ nào duyệt từng chữ». Ghi thừa như vậy là điểm yếu nặng khi bảo vệ.

**Làm thế nào:**

1. Chép `BaoCao/VanHoang/du_lieu/20261112_WP4_CODEBOOK_REVIEW_v1.0.csv` thành
   `BaoCao/VanHoang/du_lieu/<YYYYMMDD>_WP4_CODEBOOK_REVIEW_v1.1.csv`. Chỉ sửa tệp mới.
2. Ba dòng có nguồn thật — giữ `verdict=CAN_SUA`, `reviewer=D02; D03`, `review_date=2026-10-16`, và `doctor_comment`
   dẫn đúng câu:

| Mã | Dẫn câu | Ca |
|---|---|---|
| K35 | 5a | TR11 |
| N70 | 5b | TR08 |
| N83 | 5b | TR08 |

   Nguồn chung: `BaoCao/VanHoang/du_lieu/20261112_WP5_Y_KIEN_5A_5C_THO_v1.1.md`.
3. Mười hai dòng còn lại (A09, K21, K29, K30, K58, K59, K64, K80, K85, N10, N20, N30): `verdict=PENDING`; xoá trắng
   `reviewer`, `review_date`, `doctor_comment`.
4. Câu 5c hỏi về ca (TR02 với K29, TR17 với N20), không hỏi về dòng sổ mã, nên **không** dùng làm nguồn cho K29, N20.

**Nghiệm thu — đạt khi:**

- ☐ Đúng 3 dòng `CAN_SUA`, 12 dòng `PENDING`, 0 dòng `DONG_Y`.
- ☐ Ba dòng `CAN_SUA` đều có reviewer, ngày và câu dẫn.
- ☐ Các cột khác (tên mã, phạm vi, ghi chú…) không đổi so với v1.0.

**Nộp:** đẩy tệp, nhắn Bá Thành.

## Việc 6 — Hồ sơ WP6 v1.1 · hạn 20/11

**Để làm gì:** từ 18/11 hướng đã đổi (QĐ16, DEV-057): **không** gửi thư Hội đồng Đạo đức (HĐĐĐ) nữa; Phòng khám Đa khoa
Saigon Healthcare đồng ý **miệng** cho bác sĩ gán nhãn, làm đơn vị phối hợp, thay cho thẩm định HĐĐĐ. Cổng WP6 vẫn
**đóng** tới khi có văn bản phòng khám có số, ngày, chữ ký. Hồ sơ v1.0 còn viết theo hướng cũ và có chữ «ĐÃ XÁC NHẬN»
khi chưa có bằng chứng.

**Làm thế nào:**

1. Chép `BaoCao/VanHoang/file_nop/20261112_WP6_HO_SO_DU_LIEU_DAO_DUC_v1.0.md` thành
   `BaoCao/VanHoang/file_nop/<YYYYMMDD>_WP6_HO_SO_DU_LIEU_DAO_DUC_v1.1.md`. Chỉ sửa tệp mới.
2. **Chữ «đã …» không có bằng chứng.** Tìm hết:

```bash
grep -n -E "ĐÃ XÁC NHẬN|đã gửi|Đã gửi|đã đồng thuận" BaoCao/VanHoang/file_nop/<YYYYMMDD>_WP6_HO_SO_DU_LIEU_DAO_DUC_v1.1.md
```

   Bản v1.0 có ở các dòng 17–21, 91, 93, 101–106, 140–142, 165, 168. Với mỗi dòng: có bằng chứng (tên tệp trong repo,
   ngày) thì giữ và ghi bằng chứng ngay trong câu; không có thì đổi thành «CHƯA XÁC NHẬN» hoặc «chưa có bằng chứng».
3. **Đổi theo QĐ16** ở các chỗ còn nói thư gửi HĐĐĐ:
   - Dòng 5 («Thực tế tiếp cận HĐĐĐ…»): thay bằng một câu: theo hướng dẫn GVHD, nhóm không gửi thư HĐĐĐ; Phòng khám Đa
     khoa Saigon Healthcare đồng ý miệng ba điểm; cổng WP6 chờ văn bản.
   - Dòng 22–23 (đơn vị chủ trì, HĐĐĐ): ghi đơn vị phối hợp là phòng khám, trạng thái «chờ văn bản».
   - Dòng 80 (nút mermaid ở mục 4): đổi «Văn bản phê duyệt HĐĐĐ» thành «Văn bản đồng ý của Phòng khám Đa khoa Saigon
     Healthcare (số, ngày, chữ ký)». Giữ «(Hiện tại: ĐÓNG)».
   - Dòng 92: cổng mở khi có văn bản của phòng khám, không phải quyết định HĐĐĐ.
   - Bảng mục 9, hàng 1–3: đổi điều kiện sang văn bản phòng khám. Hàng 4 (cam kết bảo mật): ghi tên tệp thư trả lời
     của ADJ01 và D01–D03, hoặc «chưa có bằng chứng».
   - Mẫu để đối chiếu nội dung giấy: `BaoCao/BaThanh/file_nop/20261118_WP6_THU_XIN_VAN_BAN_SAIGON_HEALTHCARE_v1.0.md`
     mục B (dòng 65–67 và 73).
4. **Kiểm căn cứ pháp lý (mục 2).** Mở trang chính thức `vbpl.vn`, tra từng văn bản: Luật 91/2025/QH15,
   NĐ 356/2025/NĐ-CP, TT 4/2020/TT-BYT, TT 33/2025/TT-BYT, TT 43/2024/TT-BYT. Mỗi văn bản ghi: số hiệu đúng, ngày có
   hiệu lực, còn hiệu lực hay không, đường dẫn, ngày em kiểm. Không tra được thì ghi «chưa kiểm được», **không đoán**.

**Nghiệm thu — đạt khi:**

- ☐ Mỗi câu «đã …» còn lại có bằng chứng ngay trong câu.
- ☐ Lệnh dưới **không ra dòng nào**:

```bash
grep -n -i -E "đã được .*(thẩm định|chấp thuận|miễn)" BaoCao/VanHoang/file_nop/<YYYYMMDD>_WP6_HO_SO_DU_LIEU_DAO_DUC_v1.1.md
```

- ☐ Nút cổng ở mục 4 và bảng mục 9 nói văn bản phòng khám, không nói HĐĐĐ.
- ☐ Năm văn bản pháp lý đều có ngày kiểm và nguồn, hoặc ghi «chưa kiểm được».

**Nộp:** đẩy tệp, nhắn Bá Thành.

## Việc 7 — Ký WP8 v1.1 · hạn 23/11 (sau việc 1–2)

**Để làm gì:** luật go/no-go (quyết định dừng hay đi tiếp sau pilot) cần người phụ trách dữ liệu xác nhận mọi chỉ số
đều tính được từ workbook, trước khi có dữ liệu thật.

**Làm thế nào:**

1. Mở `BaoCao/BaThanh/file_nop/20261116_WP8_GO_NOGO_RULES_v1.1.md`.
2. Đọc §2 (thuật toán quyết định) và bốn ca biên Q-A, Q-B, Q-C, Q-D.
3. Với mỗi chỉ số, tìm cột workbook dùng để tính nó (trong thư mục gộp của việc 2). Chỉ số nào không có cột thì ghi
   lại.
4. Đến §5, hàng «Data + Annotation QC | Văn Hoàng» (dòng 186):
   - Đồng ý: thay «*(chờ)*» bằng ngày ký.
   - Không đồng ý: để trống ô ngày, cột ghi chú ghi chỉ số nào không đo được và vì sao.

**Nghiệm thu — đạt khi:**

- ☐ Hàng «Văn Hoàng» có ngày ký, hoặc có lý do không ký kèm tên chỉ số.

**Nộp:** đẩy tệp, nhắn Bá Thành.

## Việc 8 — D07 và D08 · hạn 26/11 (cùng Bá Thành)

**Để làm gì:** gom bằng chứng duyệt lâm sàng (D07) và nguồn gốc ca, đạo đức (D08) vào hai tệp, để hội đồng đọc một chỗ.

**Làm thế nào:**

1. **D07** `BaoCao/VanHoang/file_nop/<YYYYMMDD>_WP5_CLINICAL_REVIEW_AND_NEW_TRIAL_v1.0.md`, bốn mục ngắn:
   sổ mã review v1.1 (việc 5) · sổ bất đồng v1.1 (việc 4) · protocol v1.8 · kế hoạch thử 10–20 ca mới. Thử ca mới
   **chỉ sau khi** bác sĩ duyệt hướng dẫn; chưa duyệt thì ghi «chưa bắt đầu».
2. **D08** `BaoCao/VanHoang/file_nop/<YYYYMMDD>_WP6_ETHICS_AND_CASE_PROVENANCE_v1.0.md`, ba mục ngắn: hồ sơ WP6 v1.1
   (việc 6) · nguồn ca (vignette tổng hợp, khử định danh theo QĐ14) · trạng thái cổng WP6.
3. Dẫn tên tệp và phiên bản; không chép lại nội dung.

**Nghiệm thu — đạt khi:**

- ☐ Có hai tệp, đúng tên; mỗi tệp dẫn tên tệp, phiên bản, ngày.
- ☐ Không có câu cấm (xem mục «Không được làm»).

**Nộp:** đẩy tệp, nhắn Bá Thành để cùng rà.

## Không được làm

- **Không sửa, không chép đè** tệp v1.0, raw annotation, gói đã gửi bác sĩ. Sửa thì ra tệp mới, phiên bản mới.
- Phiếu bác sĩ trả về **chỉ** lưu vào `du_lieu/…/phieu_goc/`. Không chép vào `file_nop/` của gói đã gửi (lần trước
  gói trắng D01 đã bị ghi đè như vậy).
- Không đổi `A_sup`, `A_cond`, `q_vote`, `q_sup` khi chưa có biên bản sửa protocol.
- Không tự ghi dòng vào `governance/DEVIATION_LOG.csv`; gửi dòng nháp cho Bá Thành.
- Không ghi pilot «đã được Hội đồng Đạo đức thẩm định / chấp thuận / miễn» ở bất kỳ tệp nào (DEV-057,
  `docs/KNOWN_LIMITATIONS.md` mục 12). Giấy của phòng khám là văn bản đồng ý phối hợp, không phải quyết định HĐĐĐ.
- Chỉ ghi «đã có văn bản phòng khám» khi tệp đã ký nằm trong repo. Xin văn bản là việc của Bá Thành.
- Không gọi nhiệm vụ là «clinical coding» hay «chẩn đoán tự động»; không tuyên bố gì về lâm sàng.

## Khi vướng

Nhắn Bá Thành qua Zalo, gồm ba thứ: **việc số mấy**, **lệnh đã chạy**, **dòng lỗi cuối** (chép nguyên). Kẹt quá
30 phút ở một bước thì nhắn ngay, đừng đoán. Riêng việc 1–2: kết quả khác số trong hướng dẫn thì dừng và gửi kết quả,
đừng sửa dữ liệu cho khớp.

## Từ khó

| Từ | Nghĩa |
|---|---|
| Annotations | Bảng nhãn: mỗi dòng là một bác sĩ gán một ca. |
| Plausibility | Bảng điểm: mỗi dòng là một mã bác sĩ cho điểm trong một ca (`supported`, `conditional`, `contradicted`). |
| Debrief | Buổi trao đổi sau khi gán, để tìm vì sao bác sĩ khác nhau. |
| Adjudication (phân xử) | Người thứ tư độc lập chốt nhãn cuối cho ca bất đồng. |
| Ngoài sổ mã | Bác sĩ thấy chẩn đoán đúng không có trong 15 mã của sổ. |
| Sổ mã (codebook) | 15 mã kiểu ICD tổng hợp được phép dùng trong pilot (`WP4_CODEBOOK_v1.1.csv`). |
| DEV-xxx | Một dòng trong `governance/DEVIATION_LOG.csv`, ghi một thay đổi so với kế hoạch đã khoá. |
| Cổng WP6 | Điều kiện phải có trước khi đưa ca thật cho bác sĩ. Đang đóng. |
| HĐĐĐ | Hội đồng Đạo đức trong nghiên cứu y sinh học. |
| go/no-go | Quyết định đi tiếp hay dừng sau pilot, theo ngưỡng đã khoá trước. |
