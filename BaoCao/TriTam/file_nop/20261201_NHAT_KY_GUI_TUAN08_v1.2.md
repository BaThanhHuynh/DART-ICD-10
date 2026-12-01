# Nhật ký gửi tuần 08 và sản phẩm tuần 09 — v1.2 — 01/12/2026

Bản này thay [nhật ký v1.1](20261126_NHAT_KY_GUI_TUAN08_v1.1.md) cho việc theo dõi hiện tại, giữ nguyên các bản cũ. Tên TUAN08 giữ theo việc 0 của phiếu tuần 09 ngày 28/11; tuần 09 không có báo cáo tuần riêng.

Căn cứ: [hướng dẫn Bá Thành v1.4](../../BaThanh/file_nop/20261127_NHAN_XET_TRI_TAM_v1.4.md), [D01 v1.2](../../BaThanh/file_nop/20261125_DECISION_AND_DEVIATION_v1.2.md), và phiếu `PhieuGopY_20261128_TriTam_Tuan09.docx`. Minh Hiền nhận bài, điều phối và phản hồi; kết luận baseline (d) chuyển Bá Thành duyệt. Registry, DEV, hạn và phạm vi việc vẫn do Bá Thành quyết.

## 1. Bằng chứng gửi và tiếp nhận

Ngày 01/12/2026, Tâm xác nhận đã nhờ Minh Hiền kiểm tra commit hôm thứ Năm **26/11/2026**, sau đó xác nhận kênh **Zalo** và gửi ảnh. [Ảnh bằng chứng giữ nguyên](../du_lieu/20261201_TUAN08_ZALO_GUI_HIEN_v1.0.png) hiển thị ngày 26/11/2026, giờ **11:11**, tin «anh kiem tra commit nha anh». Người nhận được xác định theo lời Tâm; phần ảnh không hiển thị tên người nhận. Ảnh không có phản hồi «đã nhận», không có hash hoặc danh sách tệp. Ngày trong bảng là ngày nhắn chung, không phải xác nhận từng tệp đã gửi; không suy ngày commit/push thành ngày người nhận đã đọc.

Ảnh được sao chép nguyên byte từ tệp Tâm đính kèm ngày 01/12; SHA-256 `3cddec29d83a2af5aeef7a6ef7ed81bd8b39fbda1c65bc8f6758a2fcd44cf2dc`.

Hướng dẫn v1.4 của Bá Thành ghi đã nhận bài 25–26/11 và nhận xét từng bài. Đó là bằng chứng nhận xét của Bá Thành, không thay biên nhận «đã nhận» của Minh Hiền mà phiếu tuần 09 yêu cầu.

| Bài 25–26/11 | Commit có trong main đã pull | Ngày nhắn chung theo Tâm | Kênh thực tế | Biên nhận Minh Hiền |
|---|---|---|---|---|
| 9 abstract legacy_seed, 25/11 | `c5a07de` | 26/11/2026; chưa xác định có nêu commit này | Zalo | Chưa nhận biên nhận |
| CHANGELOG 16/11 bản trước sửa, 25/11 | `720ea4f` | 26/11/2026; chưa xác định có nêu commit này | Zalo | Chưa nhận biên nhận |
| PRISMA v1.0, 25/11 | `c5c7cef` | 26/11/2026; chưa xác định có nêu commit này | Zalo | Chưa nhận biên nhận |
| Nhật ký v1.0, 25/11 | `686dc62` | 26/11/2026; chưa xác định có nêu commit này | Zalo | Chưa nhận biên nhận |
| Báo cáo tuần 08 v1.0, 25/11 | `0bc40c5` | 26/11/2026; chưa xác định có nêu commit này | Zalo | Chưa nhận biên nhận |
| PRISMA v1.1, 26/11 | `d6d3bf9` | 26/11/2026; chưa xác định có nêu commit này | Zalo | Chưa nhận biên nhận |
| Nhật ký v1.1, 26/11 | `c805b20` | 26/11/2026; chưa xác định có nêu commit này | Zalo | Chưa nhận biên nhận |
| Báo cáo tuần 08 v1.1, 26/11 | `45d58f4` | 26/11/2026; chưa xác định có nêu commit này | Zalo | Chưa nhận biên nhận |

Việc 1 và 3 tuần 08 đã nộp GitHub ngày 25/11, trễ 5 ngày so với hạn 20/11. Với tuần 09, việc 1 và 3 hạn 28/11, việc 4 và 5 hạn 30/11: ngày chuẩn bị 01/12 đã quá các hạn này lần lượt 3 ngày và 1 ngày. Chưa có ngày nộp thực tế của sản phẩm mới; không coi ngày chuẩn bị là ngày nộp và không tự đổi hạn.

## 2. Gói mới chuẩn bị ngày 01/12/2026

| Việc | Tệp mới / phần sửa | Kiểm nội bộ và trạng thái | Commit / ngày gửi / kênh thực tế | Biên nhận Minh Hiền |
|---|---|---|---|---|
| 1 | [Guideline v2.3](20261201_WP2_SCREENING_GUIDELINE_v2.3.md) | PASS kiểm phạm vi sửa; chờ Hiền rà hình thức | Chưa commit; chưa xác nhận gửi; kênh dự kiến Zalo | Chưa nhận biên nhận |
| 3 | [CHANGELOG](../../../CHANGELOG.md), khối 16/11 | PASS: đúng 5 dòng thêm, 1 dòng xóa; DEV-055 đúng hai dòng | Chưa commit; chưa xác nhận gửi; kênh dự kiến Zalo | Chưa nhận biên nhận |
| 4 | [Baseline v1.7](20261201_WP3B_BASELINE_REPORT_v1.7.md), [CHECK](../du_lieu/20261201_WP3B_V1_7_CHECK_v1.0.json) | (d) PASS theo QĐ23: đủ 37 dòng, 24/24 ô khớp; còn hạn chế PYTHONHASHSEED | Chưa commit; chưa xác nhận gửi; kênh dự kiến Zalo | Chưa nhận biên nhận; (d) cần Hiền chuyển Thành |
| 5 | [PRISMA v1.2](20261201_WP2_PRISMA_v1.2.md) | PASS kiểm số: đối soát đủ bốn chênh lệch; 12 nhóm trùng; giữ 707 công trình | Chưa commit; chưa xác nhận gửi; kênh dự kiến Zalo | Chưa nhận biên nhận |
| 0 | Nhật ký v1.2 này | Ghi đúng thông tin đã có; đã có ngày/kênh và ảnh; còn thiếu commit đã nhắn và biên nhận | Chưa commit | Chưa nhận biên nhận |

Kiểm nội bộ do Codex thực hiện ngày 01/12/2026, không thay việc Hiền rà hoặc Bá Thành duyệt. Tâm tự xem, commit và push; trợ lý chưa thực hiện các bước đó, cũng chưa gửi tin nhắn thay Tâm.

## 3. Bằng chứng kiểm việc 1 và 3

Từ gốc repo, lệnh nghiệm thu guideline:

```bash
git diff --no-index --stat BaoCao/TriTam/file_nop/20261116_WP2_SCREENING_GUIDELINE_v2.2.md BaoCao/TriTam/file_nop/20261201_WP2_SCREENING_GUIDELINE_v2.3.md
grep -n "MA_LY_DO" BaoCao/TriTam/file_nop/20261201_WP2_SCREENING_GUIDELINE_v2.3.md
```

```text
 ...NE_v2.2.md => 20261201_WP2_SCREENING_GUIDELINE_v2.3.md} | 14 +++++++-------
 1 file changed, 7 insertions(+), 7 deletions(-)
33:Không tự đổi uncertain thành exclude. **Bảng mã duy nhất:** [20261109_WP2_MA_LOAI_E_v1.0.csv](../du_lieu/20261109_WP2_MA_LOAI_E_v1.0.csv) (E01–E02, U01–U04; SHA-256 `f8dd5dae059ec1fd6dc4caa004ba3fb7fc6ff8434118802a7c225be7015ef812`), dùng cho tham số `--ma` của script. 20261108_WP2_MA_LY_DO_v0.1.csv của Minh Hiền ngừng dùng từ 16/11; giữ tệp làm lịch sử, không xóa.
```

`git diff --no-index` trả mã 1 khi hai tệp khác nhau; đó là kết quả dự kiến của bản sửa, không phải lỗi kiểm.

Kiểm bổ sung: cả hai bản 51 dòng; chỉ các dòng **1, 3, 15, 41, 45, 47, 51** đổi. Dòng 33 giữ nguyên. Câu U02 ở cuối dòng 45. Ba lệnh ở dòng 47 khớp v1.4 sau thay đường dẫn phiếu bằng `"<tệp phiếu>"`; đủ đường dẫn script, registry và bảng mã. Dòng nộp giữ nguyên câu được giao, trạng thái Hiền còn chờ.

Lệnh nghiệm thu CHANGELOG:

```bash
grep -n "DEV-055" CHANGELOG.md
grep -c "No change (DEV-052" CHANGELOG.md
git diff --stat CHANGELOG.md
```

```text
25:- analyze_pilot reads G1b on the 95% case-bootstrap interval and prints Wilson for comparison (DEV-055; c1cc327, 2026-11-18).
29:- WP8_THRESHOLDS.json reading rule for G1b changed to bootstrap_theo_ca_95; no threshold value changed (DEV-055).
0
 CHANGELOG.md | 6 +++++-
 1 file changed, 5 insertions(+), 1 deletion(-)
```

Mục 21/11 của Minh Hiền và mọi nội dung từ `### Data` của mục 16/11 trở xuống giữ nguyên.

Kiểm chung ngày 01/12/2026 với `PYTHONIOENCODING=utf-8`, `PYTHONHASHSEED=0` và `.venv/Scripts/python.exe -m unittest discover -s tests`:

```text
Ran 267 tests in 22.999s

OK
```

Hash registry v2.2 vẫn `6916916c7ba221fa4e81b19f1a00ca08a44024d060fb10caf3ffc056ff165adf`; các bản cũ giữ nguyên. PRISMA ghi rõ lệnh so tiêu đề có `strip().lower()`: 12/12 cặp khớp theo lệnh, 10/12 khớp chuỗi gốc, hai cặp chỉ khác chữ hoa/thường. Kết luận cùng công trình theo QĐ22 và tổng 707 không đổi.

## 4. Phần còn chờ

- **B1:** chưa bắt đầu; chờ Minh Hiền rà guideline v2.3 PASS. Script reader_form v1.1 và registry B1 v1.0 đã có ở main. Khi đủ điều kiện, Tâm tự đọc và điền phiếu; không để AI gợi ý nhãn, mã hoặc tự điền prior_exposure.
- **Giữ riêng phiếu B1:** chưa đẩy XLSX và log khóa lên Git tới khi Hiền báo đã khóa phiếu của mình. Trước buổi so chỉ gửi `chua doc: 0`, `KIEM: PASS (khong co loi chan)` và dòng `DA KHOA ... sha256 ...` cho Hiền và Bá Thành. Không gửi dòng đếm từng nhãn hoặc ảnh toàn đầu ra.
- **Baseline:** Hiền chuyển kết luận (d) cho Bá Thành duyệt; hạn chế PYTHONHASHSEED thuộc việc WP1. Không chạy lại mô phỏng.
- **ACM:** chưa có phản hồi mới được xác minh từ thư viện UTH qua đầu mối; giữ trạng thái thiếu nguồn như PRISMA v1.1.
- **Việc 0:** Tâm bổ sung commit đã nhắn và biên nhận cho lần 26/11; sau khi gửi gói mới, ghi đúng ngày, kênh, commit và phản hồi thực tế vào phiên bản nhật ký tiếp theo.

## 5. Tin nhắn để Tâm gửi sau khi push

Anh Hiền ơi, em gửi gói tuần 09 trên main: việc 1 guideline v2.3 đã sửa theo năm điểm; việc 3 đã sửa CHANGELOG cho DEV-055; việc 4 kết luận (d) PASS theo QĐ23, còn hạn chế PYTHONHASHSEED; việc 5 đối soát đủ số thô bốn nguồn, giữ 707 công trình. PRISMA ghi rõ hai cặp tiêu đề khác chữ hoa/thường thay vì gọi khớp nguyên văn. Các mã commit: [Tâm điền sau khi commit và push]. Nhờ anh rà guideline để mở B1, kiểm các sản phẩm và chuyển kết luận baseline (d) cho anh Thành duyệt. Các hạn 28/11 và 30/11 đã trễ; em ghi đúng trong nhật ký, chưa đổi hạn. Anh nhận được thì nhắn «đã nhận» để em bổ sung biên nhận. Nhờ anh báo thêm tình trạng ACM qua thư viện UTH nếu đã có phản hồi.

AI hỗ trợ: Codex soạn hồ sơ, kiểm bằng lệnh và ghi nguyên phần thông tin Tâm cung cấp. Không tự ghi đã đọc B1, đã gửi bài hoặc đã được nghiệm thu.

Đã chuẩn bị nhật ký, lưu ảnh Zalo và ghi lời Tâm về lần nhắn 26/11 · đối chiếu nguồn v1.4, Git và chat · PASS phần ghi thông tin hiện có; PENDING hoàn tất việc gửi và biên nhận.
