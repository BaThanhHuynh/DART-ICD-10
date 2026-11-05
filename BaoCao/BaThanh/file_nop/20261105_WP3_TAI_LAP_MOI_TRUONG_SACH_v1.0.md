# WP3 — Chạy lại trên bản mã sạch (05/11/2026)

**Kết luận: PENDING.** Gói chạy được độc lập trên bản sạch và khớp từng bit với lượt `PYTHONHASHSEED=0` của nhóm.
Nhưng cùng máy, Python 3.14 thay vì 3.13, và of-record chỉ khớp về thống kê. Chưa đủ để ghi PASS «máy khác».

## Môi trường
- Mã: `git archive 6a230b7` giải nén vào thư mục trống; venv mới; `pip install -e .` chỉ trong venv đó.
- Python 3.14.7, numpy 2.5.3, Windows 10 (10.0.19045). `PYTHONHASHSEED=0`.
- **Lệch chuẩn:** biên bản v1.5 chốt Python 3.13. Máy không có 3.13. Chi tiết: `release/v1.0/ENVIRONMENT.txt`.

## Test
- 264 test: 262 đạt, 1 bỏ qua, 1 lỗi môi trường.
- Lỗi là `test_generate_manifest.GitIgnoredTest`: cần thư mục `.git`, mà bản `git archive` không có. Không phải lỗi mã.
- Log nhóm ghi «264 đạt, 1 bỏ qua» (265 test); chênh 1 chưa giải thích.

## Đã chạy (đúng thứ tự §3 `AGENTS.md`)
| Bước | Thời gian |
|---|---|
| validation γ (480 bộ dữ liệu) | 39 phút |
| `select_gamma.py` + `make_confirmatory_configs.py` | vài giây |
| 12 ô xác nhận, γ của of-record | khoảng 85 phút (7–10 phút/ô) |
| `decision_report.py` | vài giây |
Không có bước nào bị bỏ. Đầu ra nằm ngoài repo; `results/` và `governance/` của repo không bị ghi.

## Đối chiếu
| So với | Kết quả |
|---|---|
| Lượt 0911 (`PYTHONHASHSEED=0`) | khớp từng bit: chênh 0 ở mọi số hữu hạn; verdict paired 252/252; `decision_table` cùng giá trị |
| Of-record: mean | chênh lớn nhất 0,197; tối đa 3,68 MCSE (30/q_mismatch) |
| Of-record: verdict paired | HNCS-flat 79/84; HNCS-CRSVP3 80/84; CRSVP3-flat 84/84 |
| Of-record: `decision_table` | 10/12 ô khớp; 2 ô lệch 5 giá trị (`negligible` ↔ `indistinguishable`); G2 vẫn 2/12 |
| γ khoá | chọn lại từ validation mới: **5/12 ô khác** |

Dung sai đã công bố: **chưa có dung sai số học.** Có quy tắc F-01 v1.1 (so byte, so LF, so khoá; cấm dùng dung sai che chênh lệch)
và ghi nhận «không quyết định nào đảo» (KNOWN_LIMITATIONS #11). Báo cáo này nêu chênh tuyệt đối và MCSE, không tự đặt dung sai.

## Vì sao of-record không khớp từng bit
- Kết quả phụ thuộc hash seed Python: cùng seed numpy, khác `PYTHONHASHSEED`, ra số khác (đo lại: seed 0, 1, 2 cho ba kết quả khác nhau).
- Hash seed của of-record không được ghi. Đây là DEV-012, đã biết; nhóm chọn giữ of-record.
- Hệ quả mới: việc chọn γ cũng đổi theo hash seed. Năm ô sẽ khoá γ khác nếu chạy lại. Bốn bước §3 nên ghi hash seed vào `LOCKED_PARAMETERS.json`.

## Chưa kiểm chứng / giới hạn
- Chưa chạy trên máy khác, chưa chạy Python 3.13.
- Chưa chạy lưới rộng 12/30/40 nhãn × 9 kịch bản.
- 5 ô dùng γ của of-record, không dùng γ chọn lại; chưa chạy lượt xác nhận với γ chọn lại.
- Mọi nhãn và cây là tổng hợp; không có gì về lâm sàng.

## Tệp
`release/v1.0/`: `ENVIRONMENT.txt` · `reproduce.sh` · `OUTPUT_SHA256.csv` (28 tệp) · `REPRODUCE.md`. Tag dự kiến `v1.0-wp3-confirmatory` → `6a230b7`.
