# Sao lưu các nhánh tuần 03

Ngày tạo thật: 14/10/2026. Việc 5.5. Đây là bản sao lưu để truy vết, không phải sản phẩm nộp hoặc quyết định nghiên cứu hiện hành. Các bản nháp, ảnh và handoff được giữ nguyên, không dùng để xác nhận Guarantee hay thay ma trận of-record.

Nguồn main tại lúc sao lưu: 9aeb63757337011ac461b0f2b86f247d48a7ab83. Chưa commit/push bản sao lưu, chưa có Hiền kiểm và chưa xóa nhánh.

## Chín nhánh và commit cuối

| Nhánh | Commit cuối | Đã là tổ tiên của main |
|---|---|---|
| origin/tritam/week03-dev018-fix | 748ad23a5820e611d4e09992520ef0ce3845b871 | Có |
| origin/tritam/week03-dev018-rerun | 346085c5ae01dc52af72ef2852cebe530ea49f9b | Có |
| origin/tritam/week03-dev018-seed-contract | e08bdbe06c5ed491e66f5a14e2f8cc615412444b | Có |
| origin/tritam/week03-dev018-tests | e870a5eec6b6cddf7ab09b2c2012e1eebde37c3c | Có |
| origin/tritam/week03-dev018-validation | 1473381095e4fc665c6ffaa71d58153a12f920db | Có |
| origin/tritam/week03-report | 738f67554880abdf77536a49f78c5bcae7b92047 | Chưa; giữ trong bundle và sao chép tệp dưới đây |
| origin/tritam/week03-restore-records | 96e5ecbf17a6d94938d1aa77536122aa8065a9d6 | Có |
| origin/tritam/week03-wp2-fulltext | 1993230b694a538870562cdd0bd83b0fadb86134 | Có |
| origin/tritam/week03-wp2-provenance | 31a39d8013e5127221b8e8895ca320e99d3ff2a8 | Có |

## Nội dung sao chép

Hai commit 965596d và 738f675 thêm tổng cộng 12 tệp. Đã lấy từng tệp bằng git show <commit>:<path>, giữ đường dẫn gốc bên trong thư mục này. Mỗi blob sao chép được kiểm bằng git hash-object --no-filters, khớp blob gốc; SHA-256 dưới đây là byte nguyên bản, không chuẩn hóa LF trước so.

| Commit | Đường dẫn gốc | Git blob gốc = bản sao | SHA-256 byte nguyên bản |
|---|---|---|---|
| 965596d | BaoCao/TriTam/file_nop/20260929_BAOCAO_TUAN03_TriTam_DRAFT_v0.1.md | 45eccb8394e1f53ff1cfc16bd3631c09af275eb9 | 86974e8eabf49c7fde3b968860b7eb6ba42929f9121414b0f18bbf955d8240ea |
| 965596d | BaoCao/TriTam/file_nop/20260929_WEEK03_COMMIT_HANDOFF_v0.1.md | fe7ad5751e508a03e1fcbcd7417886381c5b1b43 | bac0a5f7def7cdaaf86906b6ae3832fd9e2bfddbb8c3e008b8b128f0df35a84c |
| 738f675 | BaoCao/TriTam/du_lieu/20260929_WP2_FULLTEXT_RESPONSE_TriTam_v0.1.json | f7af87d2c66d6b582c2d497f4bd630269fbc3915 | 2468b91cf9a42934b9eba19fd8a037506f73174ba631cdd5f1c652b6a2804642 |
| 738f675 | BaoCao/TriTam/du_lieu/20260929_WP2_FULLTEXT_RESPONSE_VERIFICATION_v0.1.json | 0a74c2aae1302c5fade0c16552445734672e9ac8 | fbdabdfdfab1ce24fb4e996f31cea661b120cf35e502d48db8d32c55913cf257 |
| 738f675 | BaoCao/TriTam/du_lieu/20260929_WP2_FULLTEXT_Tam_SUBMITTED_v0.1/01.png | 5488a630081ad88f8ad76ea387c429329412fa72 | 2e565cb7e175c67bfe204777c60fef785afe12a3aec4519782a42a93e0881cc4 |
| 738f675 | BaoCao/TriTam/du_lieu/20260929_WP2_FULLTEXT_Tam_SUBMITTED_v0.1/02.png | 71ceca92e9fbd2d0d864a6ba0085cb95187716a3 | 8b1d48827cfd158d21fbf3908ef8dedebd970a143ca235e9db55ac5e85cbd624 |
| 738f675 | BaoCao/TriTam/du_lieu/20260929_WP2_FULLTEXT_Tam_SUBMITTED_v0.1/03.png | 4b626d981cb5ee704f0a28a71451c7b17b1b65e7 | bc0d3ec38c7b2b75b302c4e9edcf8a040a8221d65de160cc2ba39f5c3c78ae1a |
| 738f675 | BaoCao/TriTam/du_lieu/20260929_WP2_FULLTEXT_Tam_SUBMITTED_v0.1/04.png | ae59a30be6b377e11aee45cfa6f8e29593b44aff | 85177e28d6b02f5f2087b92d8f28a8e2d7c451deb303b752cd32acf8bf6d65bb |
| 738f675 | BaoCao/TriTam/du_lieu/20260929_WP2_FULLTEXT_Tam_SUBMITTED_v0.1/05.png | aeb40ac125458c8db9f745bc66fc2d0ca63f50ff | 1380cc82add5a9567c188e958bbb0a5a428974d0258764557dfa5f8b98a4b6be |
| 738f675 | BaoCao/TriTam/du_lieu/20260929_WP2_NOVELTY_MATRIX_DRAFT_v0.6.csv | dda7f1d3417ce3ec75b43355fce1591b906e75e3 | 0b7c541145551fec3a9ebab8b2c16dac4eb4d0be045b50bfd48c26bf80710a33 |
| 738f675 | BaoCao/TriTam/file_nop/20260929_BAOCAO_TUAN03_TriTam_DRAFT_v0.2.md | 480458248283d4c5ea62b5c7bbd3bade29f533c2 | 9cb82a1f770b3d01b223879ca62ae8d73fd74a46234e5cc96de0d733556c5e77 |
| 738f675 | BaoCao/TriTam/file_nop/20260929_WP2_FULLTEXT_RESPONSE_HANDOFF_v0.1.md | 98dc4fad7563e5914cdaecb380237733f27702a9 | 6888e9ba2f64d7ed35cc1bd77b31b2955456e170ee4cfb50be13efeb1f812c79 |

## Bảo toàn lịch sử Git

WEEK03_HISTORY_v1.0.bundle là bản tăng thêm, giữ hai commit 965596d và 738f675 của week03-report chưa nằm trong main. Tám tip còn lại đã được main bảo toàn. Bundle cần commit nền 1993230b694a538870562cdd0bd83b0fadb86134, đã có trong main; không phải bản clone độc lập toàn repo. Việc chép tệp không tự biến hai commit đó thành tổ tiên main; bundle giữ commit object để khôi phục sau khi nhánh được xóa có phê duyệt.

SHA-256 bundle: 155f611babef4444c7c3ba4ba0e8266700508e8fd1b532985915ecf363660d39

Kích thước bundle: 993719 byte. git bundle verify: PASS, exit 0.

Có thể kiểm: `git bundle verify BaoCao/TriTam/du_lieu/20261014_LUU_TRU_NHANH_WEEK03/WEEK03_HISTORY_v1.0.bundle`. Không cần fetch bundle vào repo đang làm để kiểm.

## Điều kiện trước khi xóa

1. Trí Tâm commit/push bản sao lưu lên main, chạy đủ test theo quy trình.

2. Minh Hiền kiểm bản sao và xác nhận cho xóa.

3. Kiểm lại các tip remote vẫn đúng mã trên; có commit mới thì dừng và sao lưu bổ sung.

4. Chỉ xử lý đúng 9 nhánh week03; không xóa week04 hoặc nhánh người khác. Phiên này không xóa nhánh.

AI hỗ trợ thao tác sao lưu và kiểm hash. Người dùng tự commit/push; Hiền quyết sau khi kiểm.


## Cập nhật ngày 19/10/2026 — việc 6.1

Các câu “chưa commit/push”, “chưa có Hiền kiểm” và giới hạn chỉ xóa tuần 03 ở trên là trạng thái lịch sử ngày 14/10. Bản sao đã commit 94bd332 và có trên main. Phiếu tuần 06 ghi Hiền kiểm đạt ngày 17/10, cho xóa chín nhánh tuần 03 và sáu nhánh tuần 04. Ngày 19/10 đã kiểm lại 12/12 tệp, bundle và các tip, rồi xóa đủ 15 nhánh remote; không còn origin/tritam/*. Tệp sao lưu, bundle và worktree local được giữ. Xem [nhật ký tuần 06](../../file_nop/20261019_NHAT_KY_GUI_TUAN06_v1.0.md) để tra hash và kết quả.
