# Bàn giao commit và PR — 29/09/2026

AI chuẩn bị thay đổi; Trí Tâm tự kiểm/commit/push. Chưa gửi cho ai, chưa tạo PR, không tự merge. Các lệnh chạy từ gốc repo theo thứ tự; nếu có lỗi thì dừng, không chạy tiếp. Không `git add .`: outputs chứa bản làm việc/PDF không thuộc gói nộp.

## 1. Khôi phục hồ sơ

Nhánh hiện tại `tritam/week03-restore-records`, nối từ WP2 provenance `31a39d8`.

```powershell
git add -- BaoCao/TriTam/file_nop/20260909_WP2_BAOCAO_TriTam_v0.1.md BaoCao/TriTam/file_nop/20260910_WP2_SCREENING_REPORT_TriTam_v0.2.md BaoCao/TriTam/file_nop/20260912_WP2_BAOCAO_TriTam_v0.3.md BaoCao/TriTam/file_nop/20260919_BAOCAO_TUAN01_TriTam_v1.0.md BaoCao/TriTam/file_nop/20260919_BAOCAO_TUAN01_TriTam_v1.1.md BaoCao/TriTam/du_lieu/20260918_WP2_DELEGATED_AUTHOR_INPUT_v0.1.json docs/document/DART_ICD_BaoCao_ChiTiet_KetQua_Va_NoiDung_DaThucHien_31-07-2026.docx BaoCao/TriTam/du_lieu/20260929_RESTORE_VERIFICATION_v0.1.json BaoCao/TriTam/file_nop/20260929_RESTORE_REVIEW_v0.1.md
git diff --cached --stat
git commit -m "docs(tritam): restore historical reports and approved DOCX"
git push -u origin tritam/week03-restore-records
```

PR head: restore-records; base: `tritam/week03-wp2-provenance` nếu nhánh đó chưa được merge. Nội dung: khôi phục 7 tệp nguyên byte, QĐ10; kèm receipt; không sửa governance.

## 2. Trích xuất toàn văn và ma trận nháp

Sau khi commit khôi phục thành công, các tệp chưa stage tiếp tục nằm trong working tree.

```powershell
git switch -c tritam/week03-wp2-fulltext
git add -- BaoCao/TriTam/du_lieu/20260929_WP2_FULLTEXT_EXTRACTION_v0.1.json BaoCao/TriTam/du_lieu/20260929_WP2_NOVELTY_MATRIX_DRAFT_v0.5.csv BaoCao/TriTam/du_lieu/20260929_WP2_FULLTEXT_VERIFICATION_v0.1.json BaoCao/TriTam/file_nop/20260929_WP2_FULLTEXT_HANDOFF_v0.1.md
git diff --cached --stat
git commit -m "docs(wp2): add six full-text extractions and draft matrix v0.5"
git push -u origin tritam/week03-wp2-fulltext
```

PR base: `tritam/week03-restore-records` nếu chưa merge. Hiền rà nguồn/định lý; các ô người đọc còn trống. Không đổi screening, PRISMA hoặc ma trận of-record.

## 3. Báo cáo nháp sau khi Trí Tâm kiểm

```powershell
git switch -c tritam/week03-report
git add -- BaoCao/TriTam/file_nop/20260929_BAOCAO_TUAN03_TriTam_DRAFT_v0.1.md BaoCao/TriTam/file_nop/20260929_WEEK03_COMMIT_HANDOFF_v0.1.md
git diff --cached --stat
git commit -m "docs(tritam): prepare week 03 status report for review"
git push -u origin tritam/week03-report
```

PR base: `tritam/week03-wp2-fulltext` nếu chưa merge. Báo cáo do AI soạn theo yêu cầu mới, ghi rõ chưa xác nhận/nghiệm thu. Khi chuỗi nhánh trước đã merge, kiểm lại diff rồi chọn main làm base phù hợp; không merge bằng các lệnh trên.

## Việc chưa thể đóng

- Trí Tâm xác minh toàn văn sáu bài và các ô Guarantee/khác biệt.
- Hiền đọc độc lập, kappa/consensus và các quyết định chưa chắc.
- Xuất dữ liệu từ các nguồn chưa truy cập, PRISMA cuối.
- Hiền/Thành nhận PR và nghiệm thu; cần biên nhận thực tế, không tự điền.
