---
name: dart-manifest
description: Dùng khi sửa tệp bàn giao của DART-ICD-10, trước khi commit, hoặc `--check` báo changed. Chạy `governance/generate_manifest.py --check` (sinh lại khi cần) thay vì băm SHA-256 bằng tay.
---

## Lệnh

Từ gốc repo:

- Kiểm, không ghi: `.venv/Scripts/python.exe governance/generate_manifest.py --check 2>&1 | head -3`
- Sinh lại: `.venv/Scripts/python.exe governance/generate_manifest.py` — ghi `governance/MANIFEST.csv` và
  `governance/MANIFEST_PROVENANCE.json`.

## Đầu ra mong đợi

`--check`: mã 0 = cây khớp manifest. Lệch → dòng đầu `Manifest is stale: <a> added, <r> removed, <c> changed.`, sau
đó mỗi tệp một dòng `added:` / `removed:` / `changed:`, mã 1. Danh sách có thể dài hàng trăm dòng — luôn cắt bằng
`head`, rồi `grep "^changed"` khi cần.

## Khi nào sinh lại

Sau khi CỐ Ý sửa / thêm tệp bàn giao, cùng commit với thay đổi đó. Lệch có sẵn từ trước (không do mình sửa) → báo
người dùng, không sinh lại để «cho qua».

## Bẫy đã gặp

- `Path.write_text` trên Windows đổi LF → CRLF: `git diff` sạch (`.gitattributes` chuẩn hoá) nhưng `--check` báo
  `changed` vì manifest băm byte thô (DEV-007). Ghi tệp bằng `write_text(..., newline="\n")` hoặc công cụ Edit
  (`docs/knowledge/tri_thuc_bay.md` §7.11).

## Không làm

- Không sửa tay `MANIFEST.csv`.
