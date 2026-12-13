# Sơ đồ TV3 tuần 5 — G5

Các sơ đồ mới đi cùng dữ liệu 03–07/2025, không ghi đè hình G3/tuần 4. Draw.io là bản chỉnh sửa; SVG giữ chữ và đường vector; PNG render 200 dpi.

| Sơ đồ | Bản sửa | Bản xem |
|---|---|---|
| Kiến trúc từ OPM đến Power BI | [drawio](TV3_week5_architecture_components.drawio) | [SVG](TV3_week5_architecture_components.svg), [PNG](TV3_week5_architecture_components.png) |
| J00–J06 và P1, điểm kiểm/replay | [drawio](TV3_week5_etl_data_flow.drawio) | [SVG](TV3_week5_etl_data_flow.svg), [PNG](TV3_week5_etl_data_flow.png) |
| Mô hình vật lý theo catalog PostgreSQL | [drawio](TV3_week5_dw_physical.drawio) | [SVG](TV3_week5_dw_physical.svg), [PNG](TV3_week5_dw_physical.png) |

Mô hình vật lý biểu diễn 23 bảng + 1 view, đủ 35 cạnh FK, 22 PK và 92 cột DW/Mart. Staging/ODS/raw/audit/reference ghi khóa và số cột; schema SQL chứa đầy đủ cột. Mũi tên FK từ bảng con về bảng cha. Đây là kho nhóm dựng lại từ file OPM, không phải lược đồ cơ sở dữ liệu nghiệp vụ gốc.

Nguồn catalog: [physical_catalog.json](../evidence/TV3_week5/run_20261213/physical_catalog.json). [Render manifest](TV3_week5_render_manifest.json) ghi kích thước, checksum, mật độ PNG và kiểm chữ tràn. Tái tạo bằng `build_diagrams.py --catalog ...` rồi `render_diagrams.mjs` trong [evidence/TV3_week5](../evidence/TV3_week5/).
