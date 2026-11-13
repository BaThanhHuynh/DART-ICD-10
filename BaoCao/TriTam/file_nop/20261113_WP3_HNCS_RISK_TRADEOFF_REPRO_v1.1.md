# D06 — WP3: đánh đổi rủi ro và cách tái lập bảng | 13/11/2026

**Kết quả kiểm nội bộ: PASS cho việc tái tạo bảng từ CSV đã khóa. Tái lập toàn bộ mô phỏng trên môi trường sạch và nghiệm thu độc lập: PENDING.** [Quyết định đề xuất](20261113_DECISION_WP3_v2.1.md) ghi đủ sáu dòng worse, kết quả OOD, phạm vi và hai dòng đề xuất cho Bá Thành.

## Tái tạo bảng từ đầu ra đã khóa

Từ gốc repo, chạy lệnh sau (script dùng thư viện chuẩn):

```powershell
.\.venv\Scripts\python.exe BaoCao/TriTam/du_lieu/20261109_wp3_bang_7_chi_so_v1.0.py --check
```

[Nhật ký lần chạy BS5](../du_lieu/20261113_WP3_BANG_7_CHI_SO_RUN_v1.0.txt) ghi thời điểm chạy, phiên bản Python và đầu ra thực tế.

Lệnh dựng lại bảng trong bộ nhớ rồi so với bản đã lưu theo LF. Khi cần xuất CSV ở checkout thử chưa có tệp đích, bỏ --check. Script từ chối ghi đè. Mỗi dòng giữ số thập phân như nguồn, lọc đúng hai comparison, không tính lại verdict. baseline_mean là mean của đối chứng; mean_difference là HNCS trừ đối chứng. MCSE không phải CI.

Kết quả: 12 ô × 7 chỉ số × 2 đối chứng, 200 cặp/ô. Thứ tự better / indistinguishable / negligible / worse: flat = 10/46/28/0; CRSVP-3 = 21/40/17/6. Đối chiếu [kiểm toán của Bá Thành](../../BaThanh/file_nop/20261105_WP3_KIEM_TOAN_KET_LUAN_HNCS_v1.0.md), mục 2, 4–5.

| SHA-256 (chuẩn LF) | Tệp |
|---|---|
| a4d04706a44a430c6916bdbcda899a290fa9154dd2983b44c6623cf63f2c94e4 | results/confirmatory/paired_comparisons.csv |
| 24045beffa167ba2c9f2ace3816e2432a8a22a9f31ec515ba2a0e524f20e8d14 | results/confirmatory/decision_table.csv |
| d8d53f9ebf36e1acbe80aea849cc4537ad6c22d16350efa66a23b699edb92d0a | BaoCao/TriTam/du_lieu/20261109_wp3_bang_7_chi_so_v1.0.py |
| f5673777f5faeb23430dac845219fcad0f6b40bf056054b1a8923bc9b95bf8df | BaoCao/TriTam/du_lieu/20261109_WP3_HNCS_7_CHI_SO_v1.0.csv |

## Phần chưa được kiểm độc lập

Gói này không chạy lại lưới, không sửa results, decision_report.py hay governance. Để kiểm độc lập ở đợt B: dùng checkout sạch tại commit tham chiếu 6a230b7, ghi tag/commit thực chạy, phiên bản Python/NumPy và dependency, seed theo config, hash đầu vào/đầu ra; chạy theo protocol đã khóa rồi so mean/MCSE/verdict với tolerance đã công bố. Không dùng gói WP3B supplementary thay cho 12 ô confirmatory. Đối chiếu riêng randomization APS/RAPS và giới hạn thiếu dataset fingerprint trong WP3B. Chưa có log chạy sạch hoặc biên nhận duyệt mới.

Dòng nộp: lập quy trình kiểm bảng · chạy script --check và so số với mục 2 của kiểm toán · PASS phần trích bảng; PENDING Bá Thành duyệt và kiểm độc lập ở đợt B. Script và CSV đi kèm lần lượt là công cụ tái tạo và kết quả; cùng phép kiểm và trạng thái trên.
