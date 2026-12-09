# du_lieu — Bá Thành

Số liệu chống lưng cho T1–T4. Mỗi tệp là **bản sao** của một hiện vật of-record; bản
chính vẫn ở `results/` hoặc `governance/` và là bản được trích khi có tranh chấp.
`governance/MANIFEST.csv` băm cả bản chính lẫn bản sao, nên hai bên lệch nhau là phát
hiện được.

| Tệp | Task | Nguồn of-record | SHA-256 (16 ký tự đầu) | Nội dung |
|---|---|---|---|---|
| `20260905_WP8_decision_table_v1.0.csv` | T2 · T4 | `results/confirmatory/decision_table.csv` | `24045beffa167ba2` | Bang quyet dinh 12 o: HNCS vs flat va vs CRSVP-3. Nguon cho dong G2 cua go/no-go |
| `20260905_WP8_paired_comparisons_v1.0.csv` | T1 · T2 | `results/confirmatory/paired_comparisons.csv` | `a4d04706a44a430c` | So sanh ghep cap kem MCSE, 336 dong. Nguon cho moi con so phan tram trong bang claim |
| `20260905_WP3_locked_parameters_v1.0.json` | T2 · T3 | `governance/LOCKED_PARAMETERS.json` | `b5714f0e4fda211a` | Gamma da khoa cho 12 o + utility validation. Bang 3 cua bang truy vet WP11 |
| `20260905_WP1_verification_log_v1.0.txt` | T4 | `(sinh trong phien nay)` | `dd5eba402edd472e` | Output that cua 59 test va ghi chu ve manifest check |

**Không có trong thư mục này:** dữ liệu pilot, nhãn bác sĩ, ma trận tính mới — cả ba
chưa tồn tại. Xem `BaoCao/BaThanh/file_nop/gui_thay/BAOCAO_TONGHOP_2026-09-05.md` §3.

**Tái lập số liệu gốc:** `BaoCao/BaThanh/file_nop/wp_ky_thuat/WP11_MANUSCRIPT_OUTLINE_v0.1.md` §2
ghi script sinh ra từng bảng và commit tương ứng.
