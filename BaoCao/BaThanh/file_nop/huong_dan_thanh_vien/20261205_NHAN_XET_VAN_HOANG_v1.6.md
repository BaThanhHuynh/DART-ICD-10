# Hướng dẫn việc tiếp theo — Văn Hoàng · v1.6

- **Ngày:** 2026-12-05 · **Người viết:** Bá Thành · **Căn cứ:** D01 v1.2
  (`BaoCao/BaThanh/file_nop/20261125_DECISION_AND_DEVIATION_v1.2.md`) QĐ17, QĐ20, QĐ24; D01 v1.3 (nháp) QĐ28;
  DEV-057.
- **Thay v1.5 (30/11).** Anh đã kiểm bốn lần nộp ngày 02/12 của em (`c0a9282`, `906fe1e`, `fe2e275`, `63deda0`).
  Việc 0 và việc 1 của v1.5 **đạt**. Việc 3, 4 **đạt phần lớn**, còn vài chỗ phải sửa. Việc 2 (ký WP8) **chưa làm**,
  đã trễ ba ngày. Bản này có ba việc sửa (ký WP8, hồ sơ WP6, D07 và D08) và một việc mới: soạn kế hoạch nháp thử
  10–20 ca mới cho WP5.

## Tóm tắt 30 giây

- **Bài 02/12 tốt hơn hẳn bài 26/11.** Hết đường dẫn ma, mọi số đếm khớp tệp nguồn, em ghi thật những gì còn thiếu.
- **Gấp nhất (08/12):** ký WP8 v1.1, hoặc nhắn anh lý do không ký. Minh Hiền và hội đồng đang chờ chữ ký này.
- **Việc chính (10/12):** hồ sơ WP6 v1.3 (tự mở hai URL luật, xoá chữ của công cụ AI); D07, D08 v1.2 (sửa BD017).
- **Việc mới (12/12):** kế hoạch **nháp** thử 10–20 ca mới. Chỉ viết kế hoạch: không sinh ca, không gửi bác sĩ.
- **Không ghi «bác sĩ đã duyệt / đã ký» khi không có tệp chứng minh. Không đổi `A_sup`, `A_cond`, `q_vote`, `q_sup`.**

| # | Việc | v1.5 | Hạn | Đạt khi |
|---|---|---|---|---|
| 1 | Ký WP8 v1.1 | việc 2 | **08/12** | Dòng 192 có ngày; `git diff` chỉ một dòng |
| 2 | Hồ sơ WP6 v1.3 | việc 3 | **10/12** | Hai URL có ngày truy cập; không còn chữ của công cụ AI |
| 3 | D07 và D08 v1.2 | việc 4 | **10/12** | BD017 ghi đúng QĐ20; D08 dẫn WP6 v1.3 |
| 4 | Kế hoạch nháp thử 10–20 ca mới | mới | **12/12** | Đủ bảy mục; mọi mã nằm trong sổ 15 mã |

## Nhận xét bài nộp 02/12

Anh mở từng tệp, chạy lại lệnh, đối chiếu từng dẫn chiếu tệp và số dòng.

| Việc v1.5 | Tệp (commit) | Kết quả | Ghi chú |
|---|---|---|---|
| 0 — rút năm tệp 26/11 | revert `c0a9282` | **Đạt** | Đúng 5 tệp, 72 dòng xoá, đúng lời commit. Không còn tệp `20261126_*`. |
| 1 — kiểm workbook ở HEAD | `BaoCao/VanHoang/du_lieu/20261122_WP5_GOP_VONG1_LAN2_v1.0/KIEM_TRA_workbook_check_v1.1.txt` (`906fe1e`) | **Đạt** | Anh chạy lại trên bản sao: thoát 1, 81 dòng, giống từng dòng tệp của em (trừ đường dẫn ở dòng cuối). 78 vi phạm: N41 32, O00 17, K81 12, K27 7, N94 6, K52 4. Tệp cũ giữ nguyên. |
| 2 — ký WP8 v1.1 | — | **Chưa làm** | Dòng 192 vẫn `*(chờ)*`. D07 dòng 57 có ghi em chưa ký, nhưng không nói lý do. |
| 3 — hồ sơ WP6 v1.2 | `BaoCao/VanHoang/file_nop/20261202_WP6_HO_SO_DU_LIEU_DAO_DUC_v1.2.md` (`63deda0`) | **Đạt phần lớn** | Không còn hai đường dẫn không có thật. Anh mở các dẫn chiếu QĐ2, QĐ12, QĐ13, QĐ14, protocol mục 1, 7, 9, SAP: đều đúng dòng, đúng ý. Dòng 82 cũ đã ghi «CHƯA CÓ TỆP». Còn bốn chỗ (việc 2). |
| 4 — D07 v1.1 | `BaoCao/VanHoang/file_nop/20261202_WP5_CLINICAL_REVIEW_AND_NEW_TRIAL_v1.1.md` (`63deda0`) | **Đạt phần lớn** | Hai dòng đếm khớp lệnh anh chạy. 3 phiếu ngoài sổ đúng là TR17 của D01, D02, D03. Sai một chỗ: BD017 (việc 3). |
| 4 — D08 v1.1 | `BaoCao/VanHoang/file_nop/20261202_WP6_ETHICS_AND_CASE_PROVENANCE_v1.1.md` (`fe2e275`) | **Đạt phần lớn** | Đúng ba mục, cổng WP6 «ĐÓNG», không có câu cấm. Còn dòng 16 (việc 3). |

**Cách nộp chưa đúng.** Ba trong bốn commit là «Add files via upload» (tải qua trang GitHub), không theo lời commit
anh giao. Commit revert ghi email tác giả thiếu dấu `@`. Từ bản này em nộp bằng Git Bash trên máy (mục «Trước khi
bắt đầu», bước 3).

**Về chữ của công cụ AI.** Hồ sơ WP6 v1.2 dòng 37–39 và dòng 177, D08 dòng 16 có câu kiểu «phiên làm việc đã thử
`curl.exe`… exit code 6», «Ghi chú nội bộ», «chờ Văn Hoàng trực tiếp mở». Đó là lời công cụ nói với em, không phải
nội dung hồ sơ. Hội đồng đọc thấy sẽ biết em chép nguyên mà chưa đọc lại. Dùng công cụ thì được, nhưng em phải tự
đọc lại từng câu trước khi nộp.

## Trước khi bắt đầu (5 phút)

1. Mở Git Bash ở gốc repo, kéo bản mới nhất:

```bash
git pull
```

2. Kiểm ba tệp em nộp 02/12 đã có:

```bash
ls BaoCao/VanHoang/file_nop/20261202_*.md
```

   Phải liệt kê đủ ba tệp: `…WP5_CLINICAL_REVIEW_AND_NEW_TRIAL_v1.1.md`, `…WP6_ETHICS_AND_CASE_PROVENANCE_v1.1.md`,
   `…WP6_HO_SO_DU_LIEU_DAO_DUC_v1.2.md`. Thiếu thì **dừng, nhắn anh**.

3. Kiểm email git của em:

```bash
git config user.email
```

   Kết quả phải có dấu `@`. Thiếu thì đặt lại bằng `git config user.email "<email của em>"` rồi chạy lại lệnh trên.
   Từ nay nộp bằng `git add`, `git commit -m "<lời commit anh ghi ở từng việc>"`, `git push`; không tải lên qua trang
   GitHub.

## Việc 1 — Ký WP8 v1.1 · hạn 08/12

**Để làm gì:** rules v1.1 còn thiếu chữ ký của em (người phụ trách Data + Annotation QC). Minh Hiền đã ký 25/11.
Báo cáo tuần và D01 vẫn ghi WP8 «còn chữ ký Văn Hoàng».

**Làm thế nào:**

1. Đọc ghi chú hiệu đính ở `BaoCao/BaThanh/file_nop/20261116_WP8_GO_NOGO_RULES_v1.1.md` dòng 120. Ghi chú chỉ sửa
   lời văn bước 2 và 6, không đổi quyết định, không đổi ngưỡng.
2. Kiểm điều em ký: mọi chỉ số đều đo được từ workbook (cột trong `annotations.csv`, `plausibility.csv`,
   `adjudication.csv`, `debrief.csv`).
3. Tìm dòng cần sửa:

```bash
grep -n "(chờ)" BaoCao/BaThanh/file_nop/20261116_WP8_GO_NOGO_RULES_v1.1.md
```

   Phải ra đúng một dòng, số 192. Thay `*(chờ)*` bằng ngày em ký thật (ví dụ `2026-12-07`).
4. Không đồng ý điều nào thì **không ký**: nhắn anh trước 08/12, ghi rõ chỉ số nào em thấy không đo được.

**Nghiệm thu — đạt khi:**

- ☐ `git diff` chỉ đổi đúng dòng 192.
- ☐ Hoặc anh đã nhận tin nhắn nêu lý do không ký.

**Nộp:** commit `docs(wp8): sign go/no-go rules v1.1 as data QC lead`, push, nhắn anh mã commit.

## Việc 2 — Hồ sơ WP6 v1.3 · hạn 10/12

**Để làm gì:** v1.2 gần xong. Còn hai câu luật chưa có ngày truy cập, và vài câu của công cụ AI lọt vào hồ sơ. Đây
là hồ sơ đưa phòng khám và hội đồng đọc.

**Làm thế nào:**

1. Chép `BaoCao/VanHoang/file_nop/20261202_WP6_HO_SO_DU_LIEU_DAO_DUC_v1.2.md` thành
   `BaoCao/VanHoang/file_nop/<YYYYMMDD>_WP6_HO_SO_DU_LIEU_DAO_DUC_v1.3.md`. Không sửa v1.2. Dòng 3 ghi «sửa từ v1.2
   theo nhận xét v1.6».
2. **Hai URL luật (dòng 36–39).** Mở từng URL bằng trình duyệt trên máy em (không nhờ công cụ AI mở hộ).
   - Trang hiện **đúng số hiệu và tên** (Luật 91/2025/QH15; Nghị định 356/2025/NĐ-CP) → giữ URL, ghi «truy cập
     DD/MM/YYYY».
   - Trang hiện văn bản khác hoặc báo lỗi → URL sai. Tìm theo số hiệu ở ô tìm kiếm của `vbpl.moj.gov.vn`, chép URL
     đúng. Anh chưa kiểm được hai mã `ItemID` em ghi, nên đừng coi là đúng sẵn.
   - Không mở được `vbpl.moj.gov.vn` → dùng Công báo (`congbao.chinhphu.vn`); trang thư viện luật tư nhân chỉ dùng
     khi không còn cách, và ghi rõ «nguồn phụ».
3. **Xoá câu của công cụ AI.** Dòng 37 (câu «Phiên làm việc ngày 2026-12-02 đã thử…»), hai ngoặc «Ghi chú nội bộ» ở
   dòng 38, 39, và cột hiện trạng dòng 177 (đoạn `curl` exit 6). Thay bằng kết quả em vừa mở ở bước 2.
4. **Tên đề tài (dòng 22).** Em dẫn `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md` dòng 1, 3, 19–22, nhưng các dòng đó
   không có câu tên đề tài (dòng 1 là tên tài liệu «Định hướng nhóm và phân công»). Anh đã tìm: ngoài các bản hồ sơ
   WP6 của em, câu này chỉ có ở `AGENTS_example.md` dòng 30. Tệp đó là mô tả dự án cho công cụ AI, không phải tên
   đề tài đã đăng ký. Đổi «ĐÃ XÁC NHẬN» ở ô này thành «CHƯA CÓ NGUỒN» (có thể ghi thêm «mô tả dự án:
   `AGENTS_example.md` dòng 30»), giữ phần lưu ý về đề cương. Kiểm lại bằng:

```bash
grep -rln "kiểm soát rủi ro, nhận biết bất đồng" --include=*.md --exclude="*NHAN_XET*" docs BaoCao/BaThanh BaoCao/MinhHien BaoCao/TriTam
```

   Lệnh phải không in gì. In ra tệp nào thì mở tệp đó: nếu đúng là tên đề tài đã duyệt thì dẫn tệp kèm số dòng,
   giữ «ĐÃ XÁC NHẬN».
5. **Dòng 26:** đổi hai chỗ `$\ge 14$` thành `≥ 14`. Bản Word không đọc được công thức.
6. **Dòng 177, «bốn thông tin đơn vị».** QĐ14 dòng 241–243 (biên bản v1.5) viết ngày 29/09, trước QĐ16. Hai trong
   bốn mục (tên hội đồng đạo đức, số văn bản hội đồng) gắn với Hội đồng Đạo đức, mà QĐ16 đã bỏ đường đó. Ghi đúng
   hai mục còn cần: **số năm lưu trữ sau công bố**, **nơi lưu trữ có kiểm soát truy cập**.
7. **Phòng khám Saigon Healthcare: giữ nguyên trạng thái như v1.2** (dòng 27, 100, 173, 175): «CHỜ VĂN BẢN», cổng
   WP6 «ĐÓNG». Anh đang chờ thầy hướng dẫn bước tiếp theo về thư phòng khám. Em không ghi «đã gửi thư», «đã nhận văn
   bản» hay ngày gửi nào cho đến khi anh báo.

**Nghiệm thu — đạt khi:**

- ☐ Lệnh sau ra `0`:

```bash
grep -c "curl\|Ghi chú nội bộ\|Phiên làm việc\|chờ Văn Hoàng\|ge 14" BaoCao/VanHoang/file_nop/<tệp v1.3>
```

  (Trên v1.2 lệnh này ra `5`.)
- ☐ Hai văn bản luật có URL và «truy cập DD/MM/YYYY» do em tự mở.
- ☐ Ô tên đề tài ghi «CHƯA CÓ NGUỒN» hoặc có tệp + số dòng thật.
- ☐ Không có câu «đã được Hội đồng Đạo đức thẩm định / chấp thuận / miễn».
- ☐ Trạng thái phòng khám vẫn «CHỜ VĂN BẢN», cổng WP6 vẫn «ĐÓNG».

**Nộp:** commit `docs(wp6): data and ethics dossier v1.3`, push.

## Việc 3 — D07 và D08 v1.2 · hạn 10/12 (làm sau việc 1, 2)

**Để làm gì:** D07, D08 là hai trong mười tệp nộp GVHD. Mỗi trạng thái trong đó phải khớp quyết định đã ký.

**Làm thế nào:**

1. Chép hai tệp 02/12 thành bản v1.2 cùng tên, đổi ngày đầu tên tệp. Không sửa v1.1. Dòng 3 mỗi tệp ghi «Thay v1.1
   (02/12) theo nhận xét v1.6».
2. **D07 dòng 38 — BD017 sai.** Em ghi «giữ `unresolved` theo QĐ20». QĐ20 (D01 v1.2, dòng 16) ghi ngược lại:
   **«Duyệt BD017 (đóng: K35 `conditional(0)`, nguồn `plausibility.csv` dòng 31)»**. Cột `cause` của sổ bất đồng
   v1.1 vẫn ghi `unresolved`: đó là dữ liệu, không sửa. Viết lại thành hai ý:
   - Sổ `20261122_WP5_DISAGREEMENT_REGISTER_v1.1.csv` dòng 18: cột `cause` = `unresolved`.
   - QĐ20 đã duyệt **đóng** BD017: D01 lượt 2 chọn K35 `conditional(0)`, trùng D02, D03 và đáp án.
   Giữ nguyên hai dòng đầu ra lệnh đếm ở mục 1, 2.
3. **D07 dòng 57.** Làm xong việc 1 thì ghi «Văn Hoàng ký ngày DD/MM, commit `<mã>`». Chưa ký thì ghi lý do em đã
   nhắn anh.
4. **D08 dòng 9, 11, 12, 16.** Dẫn hồ sơ WP6 **v1.3** (việc 2), không dẫn v1.2. Dòng 16: xoá đoạn «do phiên 2026-12-02 lỗi
   `curl` exit `6`…»; ghi kết quả mở URL ở việc 2; đổi «bốn thông tin đơn vị» thành hai mục như việc 2 bước 6.

**Nghiệm thu — đạt khi:**

- ☐ Lệnh sau in dòng BD017 có chữ «đóng» và «QĐ20»:

```bash
grep -n "BD017" BaoCao/VanHoang/file_nop/<tệp D07 v1.2>
```

- ☐ Lệnh sau ra `0` cho cả hai tệp:

```bash
grep -c "curl\|giữ \`unresolved\` theo QĐ20\|ĐÃ DUYỆT\|bác sĩ ký" BaoCao/VanHoang/file_nop/<tệp D07 v1.2> BaoCao/VanHoang/file_nop/<tệp D08 v1.2>
```

- ☐ D08 dẫn đúng tên tệp WP6 v1.3; anh `ls` từng đường dẫn, không dòng nào «No such file».

**Nộp:** commit `docs(wp5,wp6): D07 and D08 v1.2`, push, nhắn anh để cùng rà.

## Việc 4 — Kế hoạch nháp thử 10–20 ca mới (WP5) · hạn 12/12

**Để làm gì:** D01 v1.3 ghi WP5 «chưa thử 10–20 ca mới». Trước khi anh ra quyết định mở vòng thử, nhóm cần một bản
kế hoạch để anh và thầy đọc. Việc này **chỉ là viết kế hoạch**. Em không sinh ca, không làm phiếu, không liên hệ bác sĩ.

**Làm thế nào:**

1. Đọc mẫu: `BaoCao/VanHoang/file_nop/20261016_WP5_KE_HOACH_DUNG_LAI_15_MA_v1.0.md` (cách trình bày bảng tệp, mục
   «Cần quyết trước khi làm»). Đọc thêm protocol `BaoCao/VanHoang/file_nop/20261112_WP5_ANNOTATION_PROTOCOL_v1.8.md`
   dòng 108 (gán lại phải cách lần đầu ít nhất 14 ngày, DEV-011).
2. Tạo `BaoCao/VanHoang/file_nop/<YYYYMMDD>_WP5_KE_HOACH_THU_CA_MOI_v0.1.md`. Dòng 3 ghi rõ: **«NHÁP — chưa có quyết
   định mở vòng thử; chưa sinh ca; chưa gửi bác sĩ.»**
3. Viết đủ bảy mục, mỗi mục là một tiêu đề `##`:
   1. **Mục đích:** vòng thử này kiểm điều gì mà 20 ca đào tạo chưa kiểm được (gợi ý: phiếu v1.5 và sổ 15 mã trên ca
      chưa ai thấy).
   2. **Số ca và mã:** đề xuất số ca (trong khoảng 10–20) và chia theo mã nào. **Chỉ dùng 15 mã** trong
      `BaoCao/VanHoang/du_lieu/WP4_CODEBOOK_v1.1.csv`.
   3. **Cách tạo ca:** mọi ca là **ca tổng hợp** do nhóm viết, không lấy từ bệnh án thật. Ghi ai viết, ai giữ đáp án,
      đáp án để ở tệp `…KEY_RESEARCHER_ONLY…` riêng như bộ 20 ca cũ.
   4. **Phiếu và hướng dẫn dùng:** dùng lại bộ nào trong `BaoCao/VanHoang/file_nop/20261016_WP5_GOI_GUI_BAC_SI_v1.5/`;
      cần sửa gì thì liệt kê, chưa sửa.
   5. **Lịch:** các mốc theo tuần. Nếu có gán lại thì cách lần đầu ít nhất 14 ngày.
   6. **Cách kiểm:** chạy `BaoCao/VanHoang/du_lieu/20261112_WP5_workbook_check_v1.4.py` trên dữ liệu vòng thử; mục
      tiêu là «DAT» với 0 vi phạm vì mọi mã đều trong sổ 15 mã.
   7. **Cần anh / thầy quyết trước khi làm:** liệt kê câu hỏi (số ca, bác sĩ nào gán, có cần phòng khám đồng ý trước
      không).
4. Không ghi bác sĩ nào «đã đồng ý», «đã nhận lời». Chưa có tệp chứng minh thì ghi «chưa liên hệ».

**Nghiệm thu — đạt khi:**

- ☐ Lệnh sau ra `7`:

```bash
grep -c "^## " BaoCao/VanHoang/file_nop/<tệp kế hoạch v0.1>
```

- ☐ Lệnh sau **không in gì** (mọi mã bệnh trong kế hoạch đều thuộc sổ 15 mã):

```bash
comm -23 <(grep -oE "\b[A-CE-Z][0-9]{2}\b" BaoCao/VanHoang/file_nop/<tệp kế hoạch v0.1> | sort -u) <(cut -d, -f1 BaoCao/VanHoang/du_lieu/WP4_CODEBOOK_v1.1.csv | tail -n +2 | sort -u)
```

  In ra mã nào thì mã đó nằm ngoài sổ: bỏ khỏi kế hoạch, hoặc nhắn anh nếu em thấy cần.
- ☐ Lệnh sau ra `0`:

```bash
grep -c "đã đồng ý\|đã nhận lời\|đã gửi" BaoCao/VanHoang/file_nop/<tệp kế hoạch v0.1>
```

**Nộp:** commit `docs(wp5): draft plan for 10-20 new trial cases v0.1`, push, nhắn anh. Anh và thầy đọc rồi mới quyết
có mở vòng thử hay không.

## Chưa giao lần này

- **12 mã WP4 còn PENDING** (chưa có bác sĩ duyệt chữ lâm sàng): anh sẽ hỏi ý kiến thầy rồi giao ở lần nhận xét sau.
  Em không tự liên hệ bác sĩ về 12 mã này.
- **Thư phòng khám Saigon Healthcare:** chờ thầy hướng dẫn. Em giữ nguyên trạng thái như việc 2 bước 7.

## Không được làm

- **Không ghi ai đã duyệt, đã ký, đã xác nhận** khi repo không có tệp chứng minh (thư, phiếu, chữ ký).
- **Không nộp chữ của công cụ AI chưa đọc lại.** Mỗi câu trong hồ sơ là lời của em.
- Không sửa, không chép đè tệp đã nộp, raw annotation, gói đã gửi bác sĩ, tệp `KIEM_TRA` cũ. Sửa thì tệp mới, phiên
  bản mới.
- Không sửa cột `cause` hay dòng nào của sổ bất đồng v1.1 để khớp QĐ20.
- Không thêm mã vào sổ WP4 v1.1, không xoá mã ngoài sổ khỏi dữ liệu để kiểm ra «DAT».
- Việc 4: không sinh ca, không làm phiếu, không liên hệ bác sĩ hay phòng khám khi anh chưa ra quyết định.
- Không đổi `A_sup`, `A_cond`, `q_vote`, `q_sup` khi chưa có biên bản sửa protocol.
- Không tự ghi dòng vào `governance/DEVIATION_LOG.csv`; không sửa cột `impact`. Gửi dòng nháp cho anh.
- Không ghi pilot «đã được Hội đồng Đạo đức thẩm định / chấp thuận / miễn» ở bất kỳ tệp nào (DEV-057,
  `docs/KNOWN_LIMITATIONS.md` mục 12).
- Không dùng chữ «first», «novel», «đầu tiên»; không gọi nhiệm vụ là «clinical coding» hay «chẩn đoán tự động».

## Khi vướng

Nhắn anh qua Zalo, gồm ba thứ: **việc số mấy**, **lệnh đã chạy**, **dòng lỗi cuối** (chép nguyên). Kẹt quá 30 phút
ở một bước thì nhắn ngay, đừng đoán. Không mở được URL nào thì nhắn anh, đừng để công cụ AI điền hộ.

## Từ khó

| Từ | Nghĩa |
|---|---|
| HEAD | Commit mới nhất của nhánh em đang đứng, sau `git pull`. |
| Revert | Lệnh git tạo commit mới gỡ thay đổi của commit cũ; lịch sử cũ vẫn còn. |
| Upload qua trang GitHub | Kéo tệp vào trình duyệt; commit mang tên «Add files via upload», không có lời commit đúng mẫu. |
| `git config user.email` | Email git gắn vào mỗi commit của em; sai thì không biết commit là của ai. |
| `ItemID` | Số định danh văn bản trong đường dẫn `vbpl.moj.gov.vn`; sai số là mở ra văn bản khác. |
| BD017 | Dòng bất đồng thứ 17 trong sổ bất đồng WP5, ca TR11, mã K35. |
| `cause` | Cột nguyên nhân bất đồng trong sổ; là dữ liệu đã nộp, không sửa. |
| QĐ20 | Quyết định 25/11: nhận sổ bất đồng v1.1, duyệt đóng BD017, trả sửa hồ sơ WP6 v1.1. |
| QĐ16 | Không gửi thư Hội đồng Đạo đức; Phòng khám Đa khoa Saigon Healthcare thay vai, chờ văn bản. |
| «ĐÃ XÁC NHẬN» | Chỉ được ghi khi có tệp thật, số dòng, và dòng đó nói đúng điều em ghi. |
| «CHƯA CÓ NGUỒN» | Ghi khi điều đó đúng nhưng chưa có tệp nào trong repo chứng minh. |
| DEV-xxx | Một dòng trong `governance/DEVIATION_LOG.csv`, ghi một thay đổi so với kế hoạch đã khoá. |
| Dữ liệu thô | Phiếu bác sĩ trả về. Bất biến: không ai được sửa. |
| Ca tổng hợp | Ca bệnh nhóm tự viết để thử, không phải bệnh nhân thật. |
| DEV-011 | Quy định gán lại cùng ca phải cách lần đầu ít nhất 14 ngày. |
| `comm -23` | So hai danh sách đã sắp xếp, in dòng chỉ có ở danh sách thứ nhất. |
