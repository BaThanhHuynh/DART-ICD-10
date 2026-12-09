# BaoCao — nơi nộp bài của từng thành viên

Mỗi thành viên một thư mục, mỗi thư mục hai ngăn:

```
BaoCao/<TenThanhVien>/
├── file_nop/   báo cáo của task tương ứng (Markdown, theo khung §4.2)
└── du_lieu/    số liệu làm ra cho task đó (csv, json, kết quả chạy, log)
```

| Thư mục | Người | Task phụ trách |
|---|---|---|
| `BaThanh/` | Bá Thành — trưởng nhóm | T1 gap statement · T2 go/no-go · T3 khung manuscript · T4 tổng hợp |
| `TriTam/` | Trí Tâm — literature + algorithm | WP2 ma trận tính mới · WP3-bổ sung 3 nhóm baseline |
| `MinhHien/` | Minh Hiền — statistics | WP8 SAP · power · script phân tích pilot |
| `VanHoang/` | Văn Hoàng — data + annotation QC | WP4 sổ mã · WP5 20 ca đào tạo · WP6 hồ sơ dữ liệu/đạo đức |

Phân công đầy đủ: `docs/DINH_HUONG_NHOM_VA_PHAN_CONG.md`.

## Ba luật

1. **Báo cáo không có dữ liệu kèm theo thì không tính là hoàn thành.** `file_nop/` rỗng dữ
   liệu tương ứng trong `du_lieu/` là báo cáo chưa nộp.
2. **Tên tệp:** `YYYYMMDD_<workpackage>_<artifact>_vX.Y.ext`. Không đặt tên «final» cho tới
   khi release được khoá. Bản sửa tạo tệp mới, không ghi đè.
3. **Bản of-record vẫn nằm ở chỗ cũ.** Tài liệu đã khoá (`BaoCao/BaThanh/file_nop/wp_ky_thuat/WP8_GO_NOGO_RULES_v1.0.md`,
   `governance/`, `results/`) là bản chính thức và được `governance/MANIFEST.csv` băm.
   Thư mục này là nơi nộp và trao đổi, không phải nơi thay thế.
