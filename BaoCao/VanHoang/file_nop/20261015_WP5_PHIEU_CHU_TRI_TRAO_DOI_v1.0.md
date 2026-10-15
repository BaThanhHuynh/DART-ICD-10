# Phiếu chủ trì buổi trao đổi sau vòng 1 — KHÔNG gửi bác sĩ

Ngày soạn 15/10/2026. Người chủ trì: Văn Hoàng (hoặc Bá Thành làm thay, DEV-027). Phiếu này chứa nguyên
nhân nhóm đề xuất và câu hỏi về đáp án, nên **không gửi bác sĩ, không chiếu trong buổi**. Tài liệu bác
sĩ có trong tay: `20261015_WP5_GOI_TRAO_DOI_v1.0/20261015_WP5_TAI_LIEU_TRAO_DOI_v1.0.docx`.

Căn cứ: hướng dẫn v1.4 mục 7; báo cáo vòng 1 mục 2–3 (`20261014_WP5_BAO_CAO_VONG1_v1.0.md`); tệp bìa
năm sửa đổi mục 2 và 4 (`20261014_WP5_DE_XUAT_SUA_SAU_VONG2_v1.0.md`).

## 1. Ba luật trong buổi

1. **Không nói nguyên nhân đề xuất trước.** Để bác sĩ nói lý do, rồi mới hỏi ba bác sĩ chọn một
   nguyên nhân. Cột «Đề xuất của nhóm» dưới đây chỉ để người chủ trì đối chiếu.
2. **Không nói đáp án thiết kế.** Ba bác sĩ gán lại 5–10 ca ngay sau buổi; biết đáp án là hỏng lần gán đó.
3. **Không sửa nhãn gốc.** Ai nhận mình nhầm thì ghi vào cột «Ghi chú», không sửa CSV vòng 1.

Mỗi ca chốt **đúng một** nguyên nhân chính. Không thống nhất được thì chọn
`substantive_clinical_disagreement` và ghi ý từng người vào «Ghi chú».

| Bác sĩ nói | Ghi vào `cause` |
|---|---|
| Hướng dẫn chưa rõ | `guideline_error` |
| Sổ mã chưa đúng | `taxonomy_error` |
| Khác biệt chuyên môn thật | `substantive_clinical_disagreement` |

## 2. Thứ tự gợi ý

Câu 1 (luật giới) trước, vì nó giải thích phần lớn mục «Loại trừ» ngoài ý muốn. Rồi 10 ca. Rồi câu 2–5.

## 3. Mười ca — ghi ngay trong buổi

| Ca | Chỗ khác nhau | Đề xuất của nhóm | Nguyên nhân chính chốt | Phụ | Ghi chú |
|---|---|---|---|---|---|
| TR01 | N20: D03 «Cần thêm», D01 D02 trống | `guideline_error` (ghi mã nào) | | | |
| TR02 | K29: D01 D03 «Cần thêm», D02 trống | `guideline_error` (ghi mã nào) | | | |
| TR04 | Ca «Không đủ»: D01 D03 ghi A09, K35; D02 ghi K29 | `guideline_error` (ca «Không đủ» ghi mã nào) | | | |
| TR05 | K85/K80: D01 80/20, D02 D03 70/30 | `guideline_error` (chia điểm nguyên nhân–biến chứng) | | | |
| TR06 | N83 (D01 D03) và O00 (D02) «Cần thêm» | `substantive_clinical_disagreement` | | | |
| TR08 | N94 «Loại trừ»: D03 ở vòng 1, D01 ở vòng 2 | `guideline_error` (luật mã gộp) | | | |
| TR15 | K29: D01 D02 «Ủng hộ» 30, D03 «Cần thêm»; K27: D02 D03 «Cần thêm» | `substantive_clinical_disagreement` | | | |
| TR16 | K27 «Cần thêm»: chỉ D03 | `guideline_error` (ghi mã nào) | | | |
| TR17 | N10 «Cần thêm»: chỉ D01 | `guideline_error` (ghi mã nào) | | | |
| TR18 | N10 «Cần thêm»: D02 D03 | `substantive_clinical_disagreement` | | | |

## 4. Năm câu hỏi chung — ghi ý bác sĩ, nhóm quyết sau

| Câu | Hỏi (đúng như tài liệu bác sĩ) | Nhóm quyết gì sau đó (tệp bìa) | Ý bác sĩ |
|---|---|---|---|
| 1 | Giữ luật «để trống» với mã giới tính không gợi tới, hay ghi «Loại trừ»? Phiếu nên nói thế nào? | Mục 1–2: trang «Bắt đầu» phiếu v1.3, cột «Loại trừ khi» sổ mã v1.3 | |
| 2 | TR11: lời kể thiếu gì để K35 lên «Ủng hộ»? | 5a: A sửa đáp án / B sửa lời kể / C giữ, ghi phát hiện | |
| 3 | TR08: «cắt tử cung và hai buồng trứng» đủ để «Loại trừ» N70, N83, O00, N94 chưa? | 5b: A sửa lời kể / B sửa đáp án / C nới luật sổ mã | |
| 4 | Bảy mục «Cần thêm» ở mã «Dễ nhầm với»: có dữ kiện cụ thể không? | 5c: A thêm vào `design_A_cond` / B giữ, sửa phiếu / C từng mục | |
| 5 | TR05: chia điểm nguyên nhân–biến chứng thế nào? | Câu ở hướng dẫn v1.5 mục 3 | |

Phương án A ở 5a, B ở 5b, A ở 5c đều làm vượt hạn mức loại ca hoặc vướng công cụ kiểm (`verify_v0.2`
còn kiểm theo sổ mã nháp v0.1) — xem tệp bìa mục 2 trước khi chọn.

## 5. Sau buổi — ghi `debrief.csv` và kiểm

Dữ liệu vòng 1 là bất biến, nên ghi vào thư mục mới:

1. Chép `BaoCao/VanHoang/du_lieu/20261014_WP5_VONG1_v1.0/` sang
   `BaoCao/VanHoang/du_lieu/<YYYYMMDD>_WP5_DEBRIEF_v1.0/` (ngày của buổi trao đổi), bỏ thư mục
   `phieu_goc/` ở bản chép.
2. Điền `debrief.csv` của bản chép: mỗi ca một dòng, cột `case_id,cause,cause_secondary,debriefed_at`.
   `cause_secondary` để trống hoặc một trong ba giá trị; `debriefed_at` dạng `2026-10-20`. TR08 chỉ một
   dòng, dù chỗ khác nhau nằm ở cả vòng 1 và vòng 2.
3. Kiểm (bắt buộc «DAT»):

```bash
.venv/Scripts/python.exe BaoCao/VanHoang/du_lieu/20260921_WP5_workbook_check_v1.2.py --du-lieu BaoCao/VanHoang/du_lieu/<YYYYMMDD>_WP5_DEBRIEF_v1.0
```

   Đã thử 15/10 trên bản chép ở scratchpad: 10 dòng hợp lệ ra «DAT - 0 vi pham»; một dòng ghi
   `cause = khac_biet` ra «KHONG DAT - 1 vi pham».
4. Viết biên bản ngắn: ngày, người dự (theo mã), bảng mục 3–4 đã điền.

**Luật chọn ca gán lại — chốt 15/10, trước buổi trao đổi.** Lấy mọi ca mà `debrief.csv` ghi
`guideline_error` hoặc `taxonomy_error` (lỗi do tài liệu — thứ bản sửa nhắm tới), xáo thứ tự bằng seed
`retest_selection_seed`. Ca `substantive_clinical_disagreement` không lấy. Ra ngoài khoảng 5–10 thì
báo cáo, không thêm bớt tay. Cả ba bác sĩ cùng gán, để đo chỗ khác nhau giữa bác sĩ có giảm không.

## 6. Ngay sau buổi, trong hôm nay — gán lại

Thứ tự bắt buộc; `<D>` là thư mục `du_lieu/<YYYYMMDD>_WP5_DEBRIEF_v1.0` ở mục 5.

1. **Chọn ca** (sau khi `debrief.csv` đạt «DAT»):

```bash
.venv/Scripts/python.exe BaoCao/VanHoang/du_lieu/20261015_WP5_chon_ca_kiem_sau_trao_doi_v1.0.py --debrief BaoCao/VanHoang/du_lieu/<D>/debrief.csv --ra BaoCao/VanHoang/du_lieu/<D>/danh_sach_kiem_sau_trao_doi.json
```

2. **Chốt phiếu và sổ mã theo câu 1 và câu 5.** Phiếu v1.3 (`20261014_WP5_phieu_bac_si_v1.6.py`) và sổ mã
   v1.3 đã soạn theo hướng «để trống» ở câu 1. Bác sĩ chọn khác thì sửa hai tệp này **trước** bước 3. Đổi
   đáp án (câu 2–4) không đụng phiếu, làm sau được.
3. **Dựng phiếu** cho cả ba (thư mục ra phải chưa có):

```bash
uv run --no-project --with openpyxl python BaoCao/VanHoang/du_lieu/20261014_WP5_phieu_bac_si_v1.6.py tao --kiem-sau-trao-doi BaoCao/VanHoang/du_lieu/<D>/danh_sach_kiem_sau_trao_doi.json --ra BaoCao/VanHoang/file_nop/<YYYYMMDD>_WP5_GOI_GAN_LAI_SAU_TRAO_DOI_v1.0 D01 D02 D03
```

4. **Gửi** ba email riêng, mỗi email đúng một tệp Excel mang mã người đó, thân thư:

> **Tiêu đề:** [DART-ICD] Phiếu gán lại sau buổi trao đổi — [số ca] ca
>
> Kính gửi anh/chị [tên], cảm ơn anh/chị đã dự buổi trao đổi. Đính kèm là phiếu gán lại [số ca] ca,
> đã sửa theo những gì buổi trao đổi thống nhất. Xin anh/chị làm như vòng 1: mở bằng Excel, điền, lưu
> bằng Excel, rồi trả lời thư này kèm tệp. Xin làm độc lập, không mở lại phiếu vòng 1 và tài liệu buổi
> trao đổi. Thứ tự ca đã đổi. Trân trọng, [tên người gửi] — [số điện thoại]

5. **Nhận về:** đọc ra CSV vào thư mục mới, rồi kiểm; chỉ nhận khi «DAT»:

```bash
.venv/Scripts/python.exe BaoCao/VanHoang/du_lieu/20261014_WP5_phieu_bac_si_v1.6.py doc --ra BaoCao/VanHoang/du_lieu/<YYYYMMDD>_WP5_GAN_LAI_SAU_TRAO_DOI_v1.0 <tệp D01> <tệp D02> <tệp D03>
```

```bash
.venv/Scripts/python.exe BaoCao/VanHoang/du_lieu/20260921_WP5_workbook_check_v1.2.py --du-lieu BaoCao/VanHoang/du_lieu/<YYYYMMDD>_WP5_GAN_LAI_SAU_TRAO_DOI_v1.0
```

   Dữ liệu ghi `round = 1`: đây là lần gán đầu tiên theo phiếu và sổ mã mới, không phải vòng 2
   test–retest (M13). So với vòng 1 trên cùng các ca: chỗ khác nhau giữa ba bác sĩ có giảm không.
6. Sau đó: khoá năm sửa đổi theo tệp bìa mục 3 (ngày khoá, dòng sai lệch, `CHANGELOG.md`).

Đã thử cả chuỗi 15/10 trên bản chép ở scratchpad, với `debrief.csv` giả 7 `guideline_error` + 3
`substantive`: chọn ra 7 ca; lệnh chọn lần hai từ chối ghi đè; dựng 3 phiếu × 7 ca; điền giả, `doc` ra
21 phiếu `round = 1`; `workbook_check` «DAT».

## 7. Dòng sai lệch DEV-030 — Bá Thành ĐÃ DUYỆT nguyên văn 15/10; ghi vào `DEVIATION_LOG.csv` khi gán
lại xong và có thư mục dữ liệu (điền hai ô `[...]`, không đổi câu chữ khác)

- **category:** protocol · **work_package:** WP5
- **description:** Re-annotation of the cases whose debrief cause was guideline_error or taxonomy_error
  (guideline v1.4 section 7), by D01, D02 and D03 on 2026-10-15, 1 day after round 1, against the 14-day
  minimum of DEV-011. Case list from 20261015_WP5_chon_ca_kiem_sau_trao_doi_v1.0.py, rule fixed before the
  debrief. Ballots built with the draft form v1.3 and draft codebook v1.3 [as locked on …]. Data in [folder].
- **reason:** Ba Thanh 2026-10-15: the physicians asked to finish today; little time left.
- **impact:** Re-annotation labels are real physician data, kept and analysed as the guideline section 7
  check of whether documentation-caused disagreement fell under the revised form and codebook. The
  physicians saw the round-1 labels of these cases in the debrief document earlier the same day. DEV-011
  still holds for the pilot.
- **approved_by:** Ba Thanh 2026-10-15 · **applied_on:** [ngày, thư mục dữ liệu]
