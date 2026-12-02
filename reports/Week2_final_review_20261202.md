# Review bổ sung các task TV1/TV2/TV4 ngày 02/12/2026

**Đã review đủ 8 task được chọn. Chốt thêm 5 task:** L1-07, L1-11, L2-11, L4-04, L4-05. Giữ hai task đã nhận L2-07/L4-06. Trong danh sách: **7/8 DONE/PASS**, còn **L1-10 REVIEW/FAIL phần xác nhận G2**. Tiến độ tracker **37/92 (40,2%)**, tuần 2 **17/22 (77,3%)**.

Codex thực hiện và review theo yêu cầu trực tiếp của người dùng. Các phần thiếu về tài liệu/slide đã được bổ sung trong đợt này; không ghi các thành viên đã tự nộp, họp hoặc ký bản mới. Toàn bộ task, issue, PR và file TV5 giữ nguyên. N tự báo và J reviewer phân công trong tracker giữ nguyên.

| Task | Kết quả | Sản phẩm/căn cứ chính |
|---|---|---|
| L1-07 | **DONE/PASS mới** | Persona, 8 FR, 6 NFR, tiêu chí kiểm, cây yêu cầu và slide TV1 |
| L1-10 | **REVIEW/FAIL**, chưa đóng | Tìm và tổng hợp quyết định G2; chưa có xác nhận đầy đủ đúng vai trò |
| L1-11 | **DONE/PASS mới** | Khối slide III.1–III.3, nguồn và notes |
| L2-07 | DONE/PASS giữ nguyên | Provenance/ref, #17 đã đóng; không nâng PARTIAL thành VERIFIED |
| L2-11 | **DONE/PASS mới** | Slide phương pháp, giải thích Pearson, notebook và output thực thi |
| L4-04 | **DONE/PASS mới** | Catalog/cột nguồn, SCD và phạm vi chiều khớp DDL/code; chốt #63 |
| L4-05 | **DONE/PASS mới** | Sơ đồ logic 13 FK và 3 lineage ODS; chốt phần còn lại #33 |
| L4-06 | DONE/PASS giữ nguyên | MVP qua ảnh model/total/AF và bảng SQL–DAX, không chờ PBIX |

## L1-07

[Yêu cầu](../docs/02_requirements.md), [ma trận FR/NFR](../docs/02_requirements_traceability.csv), [cây yêu cầu tổng](../diagrams/02_requirements_tree.drawio) và [slide TV1](TV1_C01_C02_III1_III3.pptx) bao phủ ba persona thiết kế, ba câu hỏi D1–D3, 8 FR và 6 NFR có tiêu chí kiểm. Persona là vai trò dự kiến, không tự nhận đã khảo sát người dùng. Đặc tả không đồng nghĩa mọi dashboard/NFR đã được thực thi nghiệm thu.

## L1-10

Đã tìm trong comment #18/#19/#20/#27/#29/#32/#43/#48/#63, review PR42/43/45/48/60/61 và các tài liệu G2/G3, bus matrix, MVP, báo cáo TV5. [Dấu vết tìm kiếm](../evidence/TV1_week2/final_review_20261202/g2_decision_search.json) giữ nhận xét gốc và nguồn.

Tìm được ý kiến TV2 và xác nhận TV4 tại #32; TV3 có review kỹ thuật PR60 cùng DDL/ETL/handoff. Đã lập [quyết định mô hình tổng hợp](../docs/00_model_decisions.md) về grain, time roles, bộ lọc, Unknown, SCD/chiều, KPI và public. **Chưa tìm thấy xác nhận thống nhất G2 đầy đủ, đặc biệt phần QA TV5.** PR review được kiểm không có chữ ký thay cho phần này. Không kết luận trao đổi ngoài repo không tồn tại. Giữ REVIEW/FAIL phần chưa đủ căn cứ, không bịa ngày họp, người dự hoặc chữ ký và không sửa các task TV5.

## L1-11

[Khối slide TV1](TV1_C01_C02_III1_III3.pptx) có 10 trang: bìa; III.1 bài toán ở slide 2; III.2 persona, FR/NFR và cây yêu cầu ở slide 3–8; III.3 nguồn, quy mô, khóa/ERD tái cấu trúc ở slide 9–10. Mỗi trang có notes và nguồn để truy lại. Bản này nối sang C03–C05 của TV2, chưa phải deck tổng cuối dự án. Bố cục dùng Arial và màu navy/teal theo khối slide [TV2 tại PR66](https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/c97cd5abd099605602bd09bb67d62594235ac3e0/reports/TV2_l2_16_C03_C05.pptx). Không yêu cầu thêm báo cáo dọc để chốt task.

## L2-07

Giữ DONE/PASS đã nhận ở [đợt đầu](Week2_batch_review_20261202.md#l2-07). Điều kiện là provenance, không đoán nhãn, lookup duy nhất/nạp được và cách ly mã chưa đủ điều kiện. Manifest tiếp tục PARTIAL/Grade UNSUPPORTED; không nâng mọi miền mã lịch sử thành VERIFIED. #17 giữ nguyên, không sửa lại.

## L2-11

[Slide một trang](C05_L2_11_method.pptx) trình bày E, đóng góp chi-square, tổng chi-square và V từ ô VA × 0301. [Notebook nguồn](../notebooks/01_eda.ipynb) bổ sung cell giải thích và cell tái tính; [bản thực thi](../evidence/TV1_week2/final_review_20261202/L2_11_eda_executed.ipynb), [kết quả số](../evidence/TV1_week2/final_review_20261202/L2_11_method_result.json).

Notebook chạy từ đầu trong bản sao cô lập, trên đủ 12 Parquet, 9.181.290 dòng. Ba code cells hoàn tất, không error. E = 22.763,656027; đóng góp ô = 7.422,580024; chi-square = 1.395.108,202648; df = 100; V = 0,247801 khi làm tròn sáu chữ số. Bảng 121 ô có 0 ô E < 5. Ví dụ đổi cách đánh số cùng nhãn làm Pearson đổi từ 1 thành 0,5, nên mã Agency/nghề không được xem như khoảng cách định lượng. Có giới hạn N lớn/p-value, gom Other, phần thiếu/REDACTED và không suy ra nhân quả. Không mở lại #20 hoặc lấy việc #20 đã đóng làm bằng chứng cho L2-11; task này có sản phẩm và kiểm riêng.

## L4-04

[Catalog](../docs/08_dimension_catalog.csv), [danh mục cột](../docs/08_dimension_columns.csv) và [chính sách](../docs/08_dimension_policy.md) đã đồng bộ. Kiểm 26 trường nguồn và 17 cột Dimension triển khai khớp DDL. Source_field Separations ghi đúng `separation_category_code` và `separation_category`. Phân biệt READY/PARTIAL/REVIEWED_TV2/VERIFIED đúng theo code.

Month dùng thuộc tính lịch. Agency/Category snapshot theo kỳ, upsert nhãn trong cùng khóa theo Type 1; DDL không có valid_from/valid_to/is_current để gọi là SCD2. Nghề, địa điểm, Pay Plan–Grade **hoãn triển khai**, có lý do và tác động tới K05/heatmap/slicer. Giữ Grade riêng UNSUPPORTED. [Bàn giao gốc TV2 từ PR67](../docs/08_tv2_dimension_audit_handoff.md) và phản hồi TV4 #32 được dẫn rõ. Codex đối chiếu code/DDL hiện hành của TV3, không tạo chữ ký cá nhân mới TV2/TV3. Nhận tài liệu mô hình và đóng #63; không nghiệm thu triển khai các chiều hoãn.

## L4-05

[Sơ đồ chỉnh sửa được](../diagrams/09_dw_logical.drawio), [bản xem](../diagrams/09_dw_logical.svg) và [bus matrix](../docs/09_bus_matrix.md) nhất quán. Có 13 FK Dimension khớp DDL và ba FK lineage về ODS được ghi trong Fact. Vai trò snapshot/report/effective tách riêng. FK PostgreSQL không có trạng thái active/inactive như Power BI. Fact event dùng đúng `agency_lookup_state` và `category_lookup_state`. Không có nối Fact–Fact hoặc Mart–Mart. Nhận phần còn lại L4-05; #33 chứa cả L4-05/L4-06 nên đủ điều kiện đóng.

## L4-06

Giữ DONE/PASS theo [quyết định nhận ảnh](../evidence/TV1_week2/batch_review_20261202/screenshot_acceptance.json). Tổng 202504 = 2.271.969/7.153/24.088, AF = 170.447/270/1.269 khớp SQL đã kiểm. Không chờ PBIX và không ghi Codex đã mở/refresh/thao tác slicer hoặc chạy DAX độc lập.

## Kiểm và giới hạn

- [Kiểm nội dung, DDL/code và bảo toàn file](../evidence/TV1_week2/final_review_20261202/content_verification.json): 26 trường nguồn, 17 cột, 13 FK, 14 FR/NFR; 152 file backend/TV5 được giữ nguyên.
- [Kiểm slide](../evidence/TV1_week2/final_review_20261202/presentation_verification.json): đọc lại đúng PPTX đã lưu, notes đủ 11 trang, 7 bảng native, không lỗi package/font/layout. Render cuối khớp từng pixel với 11 trang đã xem. Cảnh báo mật độ chữ ở cây slide 8 đã được xem và không cắt chữ. Chưa mở trong PowerPoint gốc.
- [Kiểm tracker](../evidence/TV1_week2/final_review_20261202/workbook_preservation.json): ghi sau xuất file, công thức/tính toán và phần TV5 được đối chiếu với bản trước. Chỉ tăng chiều cao dòng L1-11 để hiển thị đủ nội dung.
- Không sửa ETL, SQL, raw/reference data, task/file/issue/PR TV5. Các kiểm database đầu ngày chỉ tái dùng cho backend có hash không đổi; không chạy lại toàn pipeline hoặc coi đó là QA TV5 mới.

## Cập nhật gộp

Toàn bộ sản phẩm, tracker, README, board, đối chiếu ID, biểu đồ và bằng chứng đi trong **một commit mới**. Sau đó #33 và #63 được cập nhật body/state/label **mỗi issue một lần** để đóng. Không tạo comment, không sửa lại #17/#20 và không merge/đóng các PR #48/#66/#67/#68/#65 trong đợt này. Public tiếp tục hoãn. Google Sheets/website không thuộc đợt cập nhật này.
