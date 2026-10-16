# Thư gửi D01 — gán lại lần 2, đúng luật 14 ngày (bản dán vào email)

- **Ngày soạn:** 2026-10-16 · **Người gửi:** Bá Thành · **Chưa gửi:** gửi từ 28/10/2026 trở đi.
- **Việc này là gì:** lần gán lại hợp lệ của D01 (cách vòng 1 ít nhất 14 ngày, DEV-011), để đo độ ổn định.
  Lần gán lại ngày 14/10 (DEV-029) cùng ngày với vòng 1 nên chỉ đo trí nhớ.
- **Phiếu:** cùng phiếu vòng 1 (phiếu v1.2), dựng bằng `20261014_WP5_phieu_bac_si_v1.5.py tao --gan-lai`
  từ `danh_sach_gan_lai.json`: cùng 17 ca, cùng thứ tự với lần ngày 14/10. Bá Thành duyệt cách làm này
  ngày 16/10. Phiếu giống từng phần với phiếu ngày 14/10, trừ `docProps/core.xml` (ngày tạo tệp).
- **Dùng sổ mã v1.2 và hướng dẫn v1.4, không dùng bản v1.3/v1.5 đã khoá ngày 16/10 (DEV-031):** đổi bản thì
  lần này không còn đo ổn định thuần.
- Mọi ca là ca tổng hợp. Không có tuyên bố lâm sàng hay tính mới.

## Cách gửi (cho người gửi, không dán vào email)

1. **Gửi từ 28/10/2026 trở đi.** Vòng 1 là 14/10, cộng 14 ngày. Không gửi sớm hơn, kể cả khi bác sĩ xin.
2. **Một email riêng, chỉ gửi D01** (M13: chỉ bác sĩ chính gán lại). Không CC D02, D03.
3. **Đính kèm đúng một tệp:** `20261016_WP5_PHIEU_GAN_LAI_D01_v1.1.xlsx` (cùng thư mục với thư này). Script v1.5 đặt tên
   `20261014_WP5_PHIEU_GAN_LAI_D01_v1.0.xlsx`, trùng tệp D01 nhận hôm 14/10, nên đã đổi tên tệp; nội dung giữ nguyên.
   Tên tệp có ngày 14/10 và số v1.0 vì script gán cứng tên; ruột tệp là phiếu trắng mới. Không đổi ruột
   tệp, không mở rồi lưu bằng công cụ khác.
4. Dán tiêu đề và thân thư dưới đây, điền `[tên]`, `[số điện thoại]`. Gửi xong: ghi ngày gửi vào nhật ký
   phiên (`history/`). Không ghi tên bác sĩ vào repo (QĐ12).
5. **Nhận về, thứ tự bắt buộc.** `<YYYYMMDD>` là ngày nhận. Chạy trong Git Bash (không dùng PowerShell,
   vì `>` của PowerShell chèn BOM).

   a. Đọc ra CSV vào thư mục mới (lệnh từ chối nếu thư mục đã có):

```bash
.venv/Scripts/python.exe BaoCao/VanHoang/du_lieu/20261014_WP5_phieu_bac_si_v1.5.py doc --ra BaoCao/VanHoang/du_lieu/<YYYYMMDD>_WP5_VONG2_LAN2_v1.0 <tệp D01 nhận về>
```

   b. Chép tệp nhận về, nguyên vẹn, vào `BaoCao/VanHoang/du_lieu/<YYYYMMDD>_WP5_VONG2_LAN2_v1.0/phieu_goc/`
   (bất biến, như vòng 1 và vòng 2 cũ).

   c. Kiểm trên **bản gộp** vòng 1 và dữ liệu mới, đặt ở thư mục tạm **ngoài repo**. Không kiểm riêng
   thư mục mới: `workbook_check` báo 17 lần «có vòng 2 mà không có vòng 1» (đã thử), vì nó cần vòng 1 để
   tính khoảng cách 14 ngày. Cách gộp giống lần kiểm DEV-029:

```bash
D1=BaoCao/VanHoang/du_lieu/20261014_WP5_VONG1_v1.0
D2=BaoCao/VanHoang/du_lieu/<YYYYMMDD>_WP5_VONG2_LAN2_v1.0
GOP=<thư mục tạm mới, ngoài repo>
mkdir -p "$GOP"
for t in annotations plausibility wp5_ngoai_so_ma; do { cat $D1/$t.csv; tail -n +2 $D2/$t.csv; } > "$GOP/$t.csv"; done
cp $D1/debrief.csv $D1/adjudication.csv "$GOP/"
.venv/Scripts/python.exe BaoCao/VanHoang/du_lieu/20260921_WP5_workbook_check_v1.2.py --du-lieu "$GOP"
```

   d. **Chỉ nhận dữ liệu khi dòng cuối là «DAT - 0 vi pham» (mã trả về 0).** Lưu kết quả vào
   `$D2/KIEM_TRA_workbook_check.txt`, dòng đầu ghi «bản gộp VONG1_v1.0 + thư mục này». Nếu «KHONG DAT»:
   không sửa dữ liệu, không sửa công cụ kiểm; báo Bá Thành. Ngày gán do D01 tự gõ, nên đối chiếu với
   ngày D01 trả lời email; lệch thì hỏi lại D01, không tự sửa.
6. Khi Bá Thành duyệt nháp DEV-xxx (ở cuối tệp này) và có thư mục dữ liệu: ghi vào
   `governance/DEVIATION_LOG.csv`, điền `approved_by` và `applied_on`. Số của lần này chỉ để mô tả
   (xem nháp). Dữ liệu này để riêng, không trộn với `20261014_WP5_VONG2_v1.0/`.

---

## Tiêu đề

[DART-ICD] Nhờ anh/chị gán lại 17 ca — lần cuối, tối đa 2 giờ

## Thân thư

Kính gửi anh/chị [tên],

Cảm ơn anh/chị đã làm vòng 1 và dự buổi trao đổi hôm 15/10. Như đã hẹn từ đầu, nhóm DART-ICD xin
nhờ anh/chị gán lại 17 ca, lần này cách vòng 1 đủ 14 ngày. Khoảng cách 14 ngày là cố định, để kết
quả không bị ảnh hưởng bởi trí nhớ về lần trước. Đây **không phải đánh giá anh/chị**. Cả 17 ca là ca
tự dựng, không phải bệnh nhân thật.

**Tóm tắt — mọi thứ nằm trong một tệp Excel đính kèm**

1. Mở tệp bằng Excel trên máy tính. Mã của anh/chị đã ghi sẵn. Xin điền và lưu bằng Excel: công cụ
   khác không tính được ô KIỂM TRA, chúng tôi sẽ phải kiểm tay.
2. Làm đúng như vòng 1. Mỗi ca một trang: đọc lời kể, trả lời 2 câu hỏi, chọn nhận định cho những mã
   anh/chị nghĩ tới, chia 100 điểm cho các mã «Ủng hộ», chọn mã chính.
3. Ô **KIỂM TRA** cuối trang hiện «✓ Xong» màu xanh là xong ca đó.
4. Xong 17 ca: lưu tệp, trả lời email này kèm tệp.

**Thời gian.** Tối đa 2 giờ cho cả 17 ca. Làm nhiều lần cũng được, tệp giữ nguyên phần đã điền. Xin
gửi lại trong vòng **7 ngày** kể từ khi nhận thư. Nếu thấy sắp vượt 2 giờ, xin dừng và báo chúng tôi:
đó là dấu hiệu hướng dẫn cần sửa, không phải lỗi của anh/chị.

**Bốn điều xin anh/chị lưu ý**

- **Phiếu giống hệt vòng 1.** Cùng trang «Bắt đầu», cùng sổ mã, cùng cách điền. Phiếu này chưa áp dụng
  chỗ sửa nào đã bàn ở buổi trao đổi 15/10. Xin cứ điền theo phiếu. Chỗ nào thấy phiếu nói khác điều đã
  bàn, anh/chị cứ làm theo phiếu và ghi vào ô «Câu hỏi hoặc chỗ khó».
- **Làm độc lập, không mở lại.** Xin không mở lại phiếu vòng 1, các phiếu anh/chị đã điền hôm 14/10 và
  15/10, và tài liệu buổi trao đổi. Xin điền theo cách anh/chị đọc lời kể hôm nay. Thứ tự ca khác vòng 1.
- **Tên tệp.** Tệp đính kèm là phiếu trắng mới, tên khác tệp anh/chị nhận hôm 14/10. Xin điền, lưu và gửi
  lại đúng tệp này.
- **Ngày gán.** Xin gõ đúng ngày anh/chị làm, dạng ngày/tháng/năm. Nhóm dùng ngày này để kiểm khoảng
  cách 14 ngày với vòng 1.

Nếu anh/chị cần xem lại cách điền (các ô có danh sách, ô KIỂM TRA, cách chia điểm), trang «Bắt đầu»
của tệp có đủ hướng dẫn, giống vòng 1. Tên anh/chị không xuất hiện trong tệp hay dữ liệu nào; chỉ
trưởng nhóm giữ bảng đối chiếu mã với tên.

Nếu anh/chị chưa làm được trong thời gian này, xin trả lời một dòng để chúng tôi hẹn lại.

Trân trọng,
Bá Thành — trưởng nhóm nghiên cứu DART-ICD
[số điện thoại]

---

## Nháp dòng sai lệch DEV-xxx — chờ Bá Thành duyệt

Nháp bằng tiếng Anh, theo văn phong DEV-029 và DEV-030. Chưa ghi vào `governance/DEVIATION_LOG.csv`.
`DEV-031` là dòng cuối hiện có, nên số kế tiếp là DEV-xxx. Điền các ô `[...]` lúc ghi.

- **id:** DEV-xxx · **date:** [date of sending] · **work_package:** WP5 · **category:** protocol
- **description:** Second retest of the physician rehearsal for D01 on [date], at least 14 days after
  round 1 (2026-10-14), so the minimum of DEV-011 is met. Same 17 cases in the same order as the retest of
  DEV-029 (list BaoCao/VanHoang/du_lieu/20261014_WP5_VONG1_v1.0/danh_sach_gan_lai.json, from
  experiments/select_retest.py, locked rule). Ballot: form v1.2, built by
  BaoCao/VanHoang/du_lieu/20261014_WP5_phieu_bac_si_v1.5.py (tao --gan-lai); it equals the DEV-029 ballot
  part by part except docProps/core.xml. Codebook v1.2 and guideline v1.4, not the v1.3/v1.5 of DEV-031.
  Data in BaoCao/VanHoang/du_lieu/[YYYYMMDD]_WP5_VONG2_LAN2_v1.0/, kept apart from the DEV-029 data;
  workbook_check v1.2 on round 1 plus this data reads [DAT, 0 violations].
- **reason:** Ba Thanh 2026-10-16: the DEV-029 retest was run 0 days after round 1 and measures recall of
  round 1, not stability; a retest with a valid gap is wanted, on the same form so that it measures
  stability only.
- **impact:** Numbers are descriptive only. D01 has already seen these cases several times: round 1, the
  retest of DEV-029 (2026-10-14), and the debrief document of 2026-10-15, which showed D01's round-1 labels
  in full for 8 of the 17 cases (TR01, TR02, TR05, TR06, TR08, TR15, TR16, TR18) and for single codes or
  codes in a general statement for 4 more (TR10, TR11, TR13, TR14); TR01, TR02, TR05, TR08 and TR16 were
  also re-annotated on 2026-10-15 with the draft form v1.3 (DEV-030). D01 also took part in the debrief
  discussion of the guideline and is asked to follow form v1.2 as in round 1. Results are not read
  against any threshold and cannot support a claim that the guideline or the annotator is stable. No
  data, checker or rule is changed. DEV-011 still holds for the pilot.
- **approved_by:** [...] · **applied_on:** [...]
