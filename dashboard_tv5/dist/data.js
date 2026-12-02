window.PROGRESS_DATA = {
  "source": "Progress_Tracker_DW_BI_Nhom13_5_5_tuan.xlsx",
  "sourceSha256": "d23e1f5b701be54eac0927f08c6fa3e763044341e13e41a4ec2a3a842a0602ab",
  "asOf": "30/11/2026",
  "sheet": "92_nhiem_vu",
  "tasks": [
    {
      "id": "L5-01",
      "owner": "TV5",
      "week": 1,
      "startDay": 1,
      "endDay": 3,
      "description": "Tạo issue board/ma trận C01–C11, test template test_id, condition, SQL/steps, expected rule, actual, owner, status",
      "deliverable": "tests/test_plan.md, reports/11_criteria_readiness.md",
      "criterion": "C11",
      "reviewerExpected": "TV1 / TV3",
      "priority": "P0",
      "status": "DONE",
      "selfProgress": 100,
      "productLink": "https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/fa3d73928e2cd89d36416aac992df6bc9b54a3ee/tests/test_plan.md",
      "evidenceLink": "https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/fa3d73928e2cd89d36416aac992df6bc9b54a3ee/evidence/TV5_week1/TV1_acceptance_20261129.md",
      "reviewResult": "PASS",
      "confirmer": "TV1",
      "accepted": 1,
      "note": "Hạn mới theo T0=18/11/2026: 19/11. Issue #34. 29/11/2026: TV1 xác nhận L5-01 đạt DONE/PASS; đủ kế hoạch Q01–Q15, ma trận C01–C11 và sổ lỗi. Minh chứng ở cột P.",
      "row": 81,
      "range": "A81:W81",
      "rawCells": {
        "A81": {
          "value": "L5-01",
          "formula": null,
          "formulaAttributes": null
        },
        "B81": {
          "value": "TV5",
          "formula": null,
          "formulaAttributes": null
        },
        "C81": {
          "value": "Tuần 1",
          "formula": null,
          "formulaAttributes": null
        },
        "D81": {
          "value": 1,
          "formula": null,
          "formulaAttributes": null
        },
        "E81": {
          "value": 3,
          "formula": null,
          "formulaAttributes": null
        },
        "F81": {
          "value": null,
          "formula": "IF(Cai_dat!$B$5=\"\",\"\",Cai_dat!$B$5+E81-1)",
          "formulaAttributes": {}
        },
        "G81": {
          "value": "Tạo issue board/ma trận C01–C11, test template test_id, condition, SQL/steps, expected rule, actual, owner, status",
          "formula": null,
          "formulaAttributes": null
        },
        "H81": {
          "value": "tests/test_plan.md, reports/11_criteria_readiness.md",
          "formula": null,
          "formulaAttributes": null
        },
        "I81": {
          "value": "C11",
          "formula": null,
          "formulaAttributes": null
        },
        "J81": {
          "value": "TV1 / TV3",
          "formula": null,
          "formulaAttributes": null
        },
        "L81": {
          "value": "P0",
          "formula": null,
          "formulaAttributes": null
        },
        "M81": {
          "value": "DONE",
          "formula": null,
          "formulaAttributes": null
        },
        "N81": {
          "value": 100,
          "formula": null,
          "formulaAttributes": null
        },
        "O81": {
          "value": "https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/fa3d73928e2cd89d36416aac992df6bc9b54a3ee/tests/test_plan.md",
          "formula": null,
          "formulaAttributes": null
        },
        "P81": {
          "value": "https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/fa3d73928e2cd89d36416aac992df6bc9b54a3ee/evidence/TV5_week1/TV1_acceptance_20261129.md",
          "formula": null,
          "formulaAttributes": null
        },
        "Q81": {
          "value": "PASS",
          "formula": null,
          "formulaAttributes": null
        },
        "R81": {
          "value": "TV1",
          "formula": null,
          "formulaAttributes": null
        },
        "S81": {
          "value": 1,
          "formula": null,
          "formulaAttributes": {
            "t": "shared",
            "si": "4"
          }
        },
        "T81": {
          "value": "CHỜ NGÀY BẮT ĐẦU",
          "formula": null,
          "formulaAttributes": {
            "t": "shared",
            "ca": "1",
            "si": "5"
          }
        },
        "U81": {
          "value": 46355,
          "formula": null,
          "formulaAttributes": null
        },
        "V81": {
          "value": "Hạn mới theo T0=18/11/2026: 19/11. Issue #34. 29/11/2026: TV1 xác nhận L5-01 đạt DONE/PASS; đủ kế hoạch Q01–Q15, ma trận C01–C11 và sổ lỗi. Minh chứng ở cột P.",
          "formula": null,
          "formulaAttributes": null
        },
        "W81": {
          "value": "Ghi rõ trong phân công",
          "formula": null,
          "formulaAttributes": null
        }
      },
      "title": "Test plan & ma trận nghiệm thu",
      "subtitle": "Đã lập kế hoạch QA",
      "finding": "TV1 xác nhận DONE/PASS ngày 29/11/2026. Đủ kế hoạch Q01–Q15, ma trận C01–C11 và sổ phát hiện.",
      "expectedFiles": [
        "tests/test_plan.md",
        "reports/11_criteria_readiness.md",
        "reports/qa_issue_log.csv"
      ],
      "inputFiles": [
        "tests/test_cases_q01_q15.csv",
        "reports/qa_acceptance_matrix.csv",
        "evidence/TV5_week1/package_verification.txt"
      ],
      "nextAction": "TV5 chuyển sang L5-04/L5-05: replay trên QA riêng và kiểm quan hệ nguồn.",
      "due": "Đã bàn giao 29/11/2026",
      "readiness": "Đã nghiệm thu · TV1",
      "acceptanceChecks": [
        true,
        true,
        true,
        true,
        true
      ],
      "acceptedComputed": 1,
      "effectiveStatus": "DONE",
      "handoffComplete": true,
      "expectedFileAudit": [
        {
          "path": "tests/test_plan.md",
          "exists": true
        },
        {
          "path": "reports/11_criteria_readiness.md",
          "exists": true
        },
        {
          "path": "reports/qa_issue_log.csv",
          "exists": true
        }
      ],
      "technicalVerified": true,
      "technicalReviewSource": "technical-review"
    },
    {
      "id": "L5-02",
      "owner": "TV5",
      "week": 1,
      "startDay": 4,
      "endDay": 6,
      "description": "Kiểm độc lập inventory, Data Dictionary (ít nhất những trường dùng cho Fact/Dim), checksum 12 file từ đầu vào",
      "deliverable": "reports/03_inventory_crosscheck.csv",
      "criterion": "C03",
      "reviewerExpected": "TV5",
      "priority": "P0",
      "status": "DONE",
      "selfProgress": 100,
      "productLink": "https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/fa3d73928e2cd89d36416aac992df6bc9b54a3ee/reports/qa_tv2_profiling_review.md",
      "evidenceLink": "https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/fa3d73928e2cd89d36416aac992df6bc9b54a3ee/evidence/TV5_week1/TV1_acceptance_20261129.md",
      "reviewResult": "PASS",
      "confirmer": "TV1",
      "accepted": 1,
      "note": "Hạn mới theo T0=18/11/2026: 20/11. Đối chiếu TV1 (evidence/TV1_week2) không thay review này. Issue #35. 29/11/2026: TV1 xác nhận L5-02 đạt DONE/PASS trong phạm vi audit nguồn tuần 1; miền mã lịch sử còn PARTIAL. Minh chứng ở cột P.",
      "row": 82,
      "range": "A82:W82",
      "rawCells": {
        "A82": {
          "value": "L5-02",
          "formula": null,
          "formulaAttributes": null
        },
        "B82": {
          "value": "TV5",
          "formula": null,
          "formulaAttributes": null
        },
        "C82": {
          "value": "Tuần 1",
          "formula": null,
          "formulaAttributes": null
        },
        "D82": {
          "value": 4,
          "formula": null,
          "formulaAttributes": null
        },
        "E82": {
          "value": 6,
          "formula": null,
          "formulaAttributes": null
        },
        "F82": {
          "value": null,
          "formula": "IF(Cai_dat!$B$5=\"\",\"\",Cai_dat!$B$5+E82-1)",
          "formulaAttributes": {}
        },
        "G82": {
          "value": "Kiểm độc lập inventory, Data Dictionary (ít nhất những trường dùng cho Fact/Dim), checksum 12 file từ đầu vào",
          "formula": null,
          "formulaAttributes": null
        },
        "H82": {
          "value": "reports/03_inventory_crosscheck.csv",
          "formula": null,
          "formulaAttributes": null
        },
        "I82": {
          "value": "C03",
          "formula": null,
          "formulaAttributes": null
        },
        "J82": {
          "value": "TV5",
          "formula": null,
          "formulaAttributes": null
        },
        "L82": {
          "value": "P0",
          "formula": null,
          "formulaAttributes": null
        },
        "M82": {
          "value": "DONE",
          "formula": null,
          "formulaAttributes": null
        },
        "N82": {
          "value": 100,
          "formula": null,
          "formulaAttributes": null
        },
        "O82": {
          "value": "https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/fa3d73928e2cd89d36416aac992df6bc9b54a3ee/reports/qa_tv2_profiling_review.md",
          "formula": null,
          "formulaAttributes": null
        },
        "P82": {
          "value": "https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/fa3d73928e2cd89d36416aac992df6bc9b54a3ee/evidence/TV5_week1/TV1_acceptance_20261129.md",
          "formula": null,
          "formulaAttributes": null
        },
        "Q82": {
          "value": "PASS",
          "formula": null,
          "formulaAttributes": null
        },
        "R82": {
          "value": "TV1",
          "formula": null,
          "formulaAttributes": null
        },
        "S82": {
          "value": 1,
          "formula": null,
          "formulaAttributes": {
            "t": "shared",
            "si": "4"
          }
        },
        "T82": {
          "value": "CHỜ NGÀY BẮT ĐẦU",
          "formula": null,
          "formulaAttributes": {
            "t": "shared",
            "ca": "1",
            "si": "5"
          }
        },
        "U82": {
          "value": 46355,
          "formula": null,
          "formulaAttributes": null
        },
        "V82": {
          "value": "Hạn mới theo T0=18/11/2026: 20/11. Đối chiếu TV1 (evidence/TV1_week2) không thay review này. Issue #35. 29/11/2026: TV1 xác nhận L5-02 đạt DONE/PASS trong phạm vi audit nguồn tuần 1; miền mã lịch sử còn PARTIAL. Minh chứng ở cột P.",
          "formula": null,
          "formulaAttributes": null
        },
        "W82": {
          "value": "Ghi rõ trong phân công",
          "formula": null,
          "formulaAttributes": null
        }
      },
      "title": "Audit nguồn & Data Dictionary",
      "subtitle": "Đã kiểm độc lập 12 file",
      "finding": "TV1 xác nhận DONE/PASS ngày 29/11/2026. Audit nguồn tái lập đủ 12 file, 9.181.290 dòng, 6.848 phép đo khớp. Miền mã lịch sử vẫn PARTIAL.",
      "expectedFiles": [
        "reports/03_inventory_crosscheck.csv",
        "reports/qa_tv2_profiling_review.md"
      ],
      "inputFiles": [
        "reports/qa_tv2_profiling_review.md",
        "reports/qa_dictionary_semantics_review.csv",
        "evidence/TV5_week1/run_20261129_week1_audit/summary.json"
      ],
      "nextAction": "Bàn giao giới hạn miền mã cho TV2; tiếp tục kiểm DB/ETL theo nhiệm vụ tuần 2.",
      "due": "Đã bàn giao 29/11/2026",
      "readiness": "Đã nghiệm thu · TV1",
      "acceptanceChecks": [
        true,
        true,
        true,
        true,
        true
      ],
      "acceptedComputed": 1,
      "effectiveStatus": "DONE",
      "handoffComplete": true,
      "expectedFileAudit": [
        {
          "path": "reports/03_inventory_crosscheck.csv",
          "exists": true
        },
        {
          "path": "reports/qa_tv2_profiling_review.md",
          "exists": true
        }
      ],
      "technicalVerified": true,
      "technicalReviewSource": "technical-review"
    },
    {
      "id": "L5-03",
      "owner": "TV5",
      "week": 1,
      "startDay": 4,
      "endDay": 7,
      "description": "Review R02 publication bằng trình duyệt không đăng nhập; ghi rõ model nào được public, không có raw/PII",
      "deliverable": "tests/publication_precheck.md",
      "criterion": "C10",
      "reviewerExpected": "TV1 / TV5",
      "priority": "P0",
      "status": "TODO",
      "selfProgress": 0,
      "productLink": "https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/fa3d73928e2cd89d36416aac992df6bc9b54a3ee/reports/qa_powerbi_publish.md",
      "evidenceLink": "https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/fa3d73928e2cd89d36416aac992df6bc9b54a3ee/tests/publication_precheck.md",
      "reviewResult": "CHUA_REVIEW",
      "confirmer": null,
      "accepted": 0,
      "note": "29/11/2026: HOÃN kiểm công bố đến giai đoạn hoàn thiện sản phẩm theo TV1, thay mốc cũ 21/11. Không chặn tuần 1; chưa test/PASS công bố. TODO là trạng thái lưu của template. Xem sản phẩm và checklist ở cột O/P.\n30/11/2026: TV1 tái xác nhận public chỉ làm sau khi dự án hoàn thiện. L4-01/#12 đạt phần thử khả năng; L5-03/#36 vẫn HOÃN, chưa kiểm ẩn danh và chưa PASS công bố.",
      "row": 83,
      "range": "A83:W83",
      "rawCells": {
        "A83": {
          "value": "L5-03",
          "formula": null,
          "formulaAttributes": null
        },
        "B83": {
          "value": "TV5",
          "formula": null,
          "formulaAttributes": null
        },
        "C83": {
          "value": "Tuần 1",
          "formula": null,
          "formulaAttributes": null
        },
        "D83": {
          "value": 4,
          "formula": null,
          "formulaAttributes": null
        },
        "E83": {
          "value": 7,
          "formula": null,
          "formulaAttributes": null
        },
        "F83": {
          "value": null,
          "formula": "IF(Cai_dat!$B$5=\"\",\"\",Cai_dat!$B$5+E83-1)",
          "formulaAttributes": {}
        },
        "G83": {
          "value": "Review R02 publication bằng trình duyệt không đăng nhập; ghi rõ model nào được public, không có raw/PII",
          "formula": null,
          "formulaAttributes": null
        },
        "H83": {
          "value": "tests/publication_precheck.md",
          "formula": null,
          "formulaAttributes": null
        },
        "I83": {
          "value": "C10",
          "formula": null,
          "formulaAttributes": null
        },
        "J83": {
          "value": "TV1 / TV5",
          "formula": null,
          "formulaAttributes": null
        },
        "L83": {
          "value": "P0",
          "formula": null,
          "formulaAttributes": null
        },
        "M83": {
          "value": "TODO",
          "formula": null,
          "formulaAttributes": null
        },
        "N83": {
          "value": 0,
          "formula": null,
          "formulaAttributes": null
        },
        "O83": {
          "value": "https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/fa3d73928e2cd89d36416aac992df6bc9b54a3ee/reports/qa_powerbi_publish.md",
          "formula": null,
          "formulaAttributes": null
        },
        "P83": {
          "value": "https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/fa3d73928e2cd89d36416aac992df6bc9b54a3ee/tests/publication_precheck.md",
          "formula": null,
          "formulaAttributes": null
        },
        "Q83": {
          "value": "CHUA_REVIEW",
          "formula": null,
          "formulaAttributes": null
        },
        "R83": {
          "value": null,
          "formula": null,
          "formulaAttributes": null
        },
        "S83": {
          "value": 0,
          "formula": null,
          "formulaAttributes": {
            "t": "shared",
            "si": "4"
          }
        },
        "T83": {
          "value": "CHỜ NGÀY BẮT ĐẦU",
          "formula": null,
          "formulaAttributes": {
            "t": "shared",
            "ca": "1",
            "si": "5"
          }
        },
        "U83": {
          "value": 46356,
          "formula": null,
          "formulaAttributes": null
        },
        "V83": {
          "value": "29/11/2026: HOÃN kiểm công bố đến giai đoạn hoàn thiện sản phẩm theo TV1, thay mốc cũ 21/11. Không chặn tuần 1; chưa test/PASS công bố. TODO là trạng thái lưu của template. Xem sản phẩm và checklist ở cột O/P.\n30/11/2026: TV1 tái xác nhận public chỉ làm sau khi dự án hoàn thiện. L4-01/#12 đạt phần thử khả năng; L5-03/#36 vẫn HOÃN, chưa kiểm ẩn danh và chưa PASS công bố.",
          "formula": null,
          "formulaAttributes": null
        },
        "W83": {
          "value": "Ghi rõ trong phân công",
          "formula": null,
          "formulaAttributes": null
        }
      },
      "title": "Kiểm công bố Power BI",
      "subtitle": "Chuyển cuối dự án",
      "finding": "Người dùng quyết định bỏ qua public ở giai đoạn hiện tại; chỉ công bố khi hoàn tất toàn bộ. Không là blocker tuần 1. Chưa thử public mới và không ghi PASS.",
      "expectedFiles": [
        "tests/publication_precheck.md",
        "reports/qa_powerbi_publish.md"
      ],
      "inputFiles": [
        "reports/qa_powerbi_publish.md",
        "tests/publication_precheck.md"
      ],
      "nextAction": "Sau khi hoàn tất sản phẩm, TV4 công bố rồi TV5 thực hiện PUB-01…06: model aggregate, URL anonymous, export và evidence.",
      "due": "Cuối dự án theo người dùng",
      "readiness": "Hoãn theo quyết định",
      "acceptanceChecks": [
        false,
        false,
        false,
        true,
        true
      ],
      "acceptedComputed": 0,
      "effectiveStatus": "DEFERRED",
      "handoffComplete": false,
      "expectedFileAudit": [
        {
          "path": "tests/publication_precheck.md",
          "exists": true
        },
        {
          "path": "reports/qa_powerbi_publish.md",
          "exists": true
        }
      ],
      "technicalVerified": false,
      "technicalReviewSource": null
    },
    {
      "id": "L5-04",
      "owner": "TV5",
      "week": 2,
      "startDay": 8,
      "endDay": 10,
      "description": "Viết tests T01–T06: file count, source/ODS rows, unique PK, FK coverage, grain, redacted handling; kết quả là assert chạy được",
      "deliverable": "sql/tests/source_ods_tests.sql",
      "criterion": "C11",
      "reviewerExpected": "TV1 / TV3",
      "priority": "P0",
      "status": "DOING",
      "selfProgress": 0,
      "productLink": "https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/main/tests/tv5_upstream_week1_review.py",
      "evidenceLink": "https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/main/reports/TV5_status_review_20261129.md",
      "reviewResult": "CHUA_REVIEW",
      "confirmer": null,
      "accepted": 0,
      "note": "Hạn mới theo T0=18/11/2026: 21/11. Kế hoạch đánh số L5-04 là replay prototype TV3; SQL test ODS 23/11. Issue #37.\nĐồng bộ 29/11/2026: Đã có SQL/test kỹ thuật của TV3 để tham khảo; chưa thấy TV5 chạy độc lập T01–T06 và ký kết quả. Giữ TODO, không dùng PASS tự kiểm của TV3 thay QA.\nChốt 29/11/2026: đã có kiểm prototype/ERD tuần 1 trong hồ sơ TV5. Mới hoàn thành một phần; chưa PASS toàn pipeline G2 (nguồn → ODS → Fact → Mart), #37 giữ mở.",
      "row": 84,
      "range": "A84:W84",
      "rawCells": {
        "A84": {
          "value": "L5-04",
          "formula": null,
          "formulaAttributes": null
        },
        "B84": {
          "value": "TV5",
          "formula": null,
          "formulaAttributes": null
        },
        "C84": {
          "value": "Tuần 2",
          "formula": null,
          "formulaAttributes": null
        },
        "D84": {
          "value": 8,
          "formula": null,
          "formulaAttributes": null
        },
        "E84": {
          "value": 10,
          "formula": null,
          "formulaAttributes": null
        },
        "F84": {
          "value": null,
          "formula": "IF(Cai_dat!$B$5=\"\",\"\",Cai_dat!$B$5+E84-1)",
          "formulaAttributes": {}
        },
        "G84": {
          "value": "Viết tests T01–T06: file count, source/ODS rows, unique PK, FK coverage, grain, redacted handling; kết quả là assert chạy được",
          "formula": null,
          "formulaAttributes": null
        },
        "H84": {
          "value": "sql/tests/source_ods_tests.sql",
          "formula": null,
          "formulaAttributes": null
        },
        "I84": {
          "value": "C11",
          "formula": null,
          "formulaAttributes": null
        },
        "J84": {
          "value": "TV1 / TV3",
          "formula": null,
          "formulaAttributes": null
        },
        "L84": {
          "value": "P0",
          "formula": null,
          "formulaAttributes": null
        },
        "M84": {
          "value": "DOING",
          "formula": null,
          "formulaAttributes": null
        },
        "N84": {
          "value": 0,
          "formula": null,
          "formulaAttributes": null
        },
        "O84": {
          "value": "https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/main/tests/tv5_upstream_week1_review.py",
          "formula": null,
          "formulaAttributes": null
        },
        "P84": {
          "value": "https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/main/reports/TV5_status_review_20261129.md",
          "formula": null,
          "formulaAttributes": null
        },
        "Q84": {
          "value": "CHUA_REVIEW",
          "formula": null,
          "formulaAttributes": null
        },
        "R84": {
          "value": null,
          "formula": null,
          "formulaAttributes": null
        },
        "S84": {
          "value": 0,
          "formula": null,
          "formulaAttributes": {
            "t": "shared",
            "si": "4"
          }
        },
        "T84": {
          "value": "CHỜ NGÀY BẮT ĐẦU",
          "formula": null,
          "formulaAttributes": {
            "t": "shared",
            "ca": "1",
            "si": "5"
          }
        },
        "U84": {
          "value": 46355,
          "formula": null,
          "formulaAttributes": null
        },
        "V84": {
          "value": "Hạn mới theo T0=18/11/2026: 21/11. Kế hoạch đánh số L5-04 là replay prototype TV3; SQL test ODS 23/11. Issue #37.\nĐồng bộ 29/11/2026: Đã có SQL/test kỹ thuật của TV3 để tham khảo; chưa thấy TV5 chạy độc lập T01–T06 và ký kết quả. Giữ TODO, không dùng PASS tự kiểm của TV3 thay QA.\nChốt 29/11/2026: đã có kiểm prototype/ERD tuần 1 trong hồ sơ TV5. Mới hoàn thành một phần; chưa PASS toàn pipeline G2 (nguồn → ODS → Fact → Mart), #37 giữ mở.",
          "formula": null,
          "formulaAttributes": null
        },
        "W84": {
          "value": "Ghi rõ trong phân công",
          "formula": null,
          "formulaAttributes": null
        }
      },
      "title": "SQL tests & replay prototype",
      "subtitle": "Kiểm Source → ODS",
      "finding": "Đã kiểm prototype/ERD tuần 1: 32 kiểm PostgreSQL và đối chiếu khóa mẫu. Chưa nghiệm thu pipeline G2 đầy đủ hoặc audit từng quan hệ.",
      "expectedFiles": [
        "sql/tests/source_ods_tests.sql",
        "reports/qa_tv3_prototype_review.md"
      ],
      "inputFiles": [
        "handoff/TV3_G2/TV5_REPLAY.md",
        "tests/g2_source_checks.py",
        "tests/g2_replay_checks.py",
        "reports/TV3_week2_summary.md"
      ],
      "nextAction": "Tiếp tục #37 kiểm đủ tháng 04 qua Staging/ODS/Fact/Mart; #38 audit từng quan hệ. Không dùng kết quả mẫu làm PASS toàn pipeline.",
      "due": "21–23/11/2026",
      "readiness": "Đã kiểm một phần · chưa nghiệm thu",
      "acceptanceChecks": [
        false,
        false,
        false,
        true,
        true
      ],
      "acceptedComputed": 0,
      "effectiveStatus": "DOING",
      "handoffComplete": false,
      "expectedFileAudit": [
        {
          "path": "sql/tests/source_ods_tests.sql",
          "exists": false
        },
        {
          "path": "reports/qa_tv3_prototype_review.md",
          "exists": false
        }
      ],
      "technicalVerified": false,
      "technicalReviewSource": null
    },
    {
      "id": "L5-05",
      "owner": "TV5",
      "week": 2,
      "startDay": 11,
      "endDay": 12,
      "description": "Chạy ERD FK audit độc lập cùng TV2; gắn nhãn verified/unverified/unsupported, không phê duyệt mơ hồ",
      "deliverable": "chữ ký review trong 04_relationship_audit.csv",
      "criterion": "C04",
      "reviewerExpected": "TV1",
      "priority": "P0",
      "status": "DOING",
      "selfProgress": 0,
      "productLink": "https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/main/tests/tv5_upstream_week1_review.py",
      "evidenceLink": "https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/main/reports/TV5_status_review_20261129.md",
      "reviewResult": "CHUA_REVIEW",
      "confirmer": null,
      "accepted": 0,
      "note": "Hạn mới theo T0=18/11/2026: 21–23/11, khi có ERD. Issue #38.\nĐồng bộ 29/11/2026: ERD/audit TV2 và review kỹ thuật TV3 đã có. TV5 cần kiểm lại độc lập phạm vi PK/FK và ghi rõ VERIFIED/PARTIAL/UNSUPPORTED; hai việc tuần 1 được TV1 duyệt không bao gồm nghiệm thu FK lịch sử.\nChốt 29/11/2026: đã có kiểm prototype/ERD tuần 1 trong hồ sơ TV5. Mới hoàn thành một phần; chưa PASS toàn audit từng quan hệ và before/after JOIN; #38 giữ mở.",
      "row": 85,
      "range": "A85:W85",
      "rawCells": {
        "A85": {
          "value": "L5-05",
          "formula": null,
          "formulaAttributes": null
        },
        "B85": {
          "value": "TV5",
          "formula": null,
          "formulaAttributes": null
        },
        "C85": {
          "value": "Tuần 2",
          "formula": null,
          "formulaAttributes": null
        },
        "D85": {
          "value": 11,
          "formula": null,
          "formulaAttributes": null
        },
        "E85": {
          "value": 12,
          "formula": null,
          "formulaAttributes": null
        },
        "F85": {
          "value": null,
          "formula": "IF(Cai_dat!$B$5=\"\",\"\",Cai_dat!$B$5+E85-1)",
          "formulaAttributes": {}
        },
        "G85": {
          "value": "Chạy ERD FK audit độc lập cùng TV2; gắn nhãn verified/unverified/unsupported, không phê duyệt mơ hồ",
          "formula": null,
          "formulaAttributes": null
        },
        "H85": {
          "value": "chữ ký review trong 04_relationship_audit.csv",
          "formula": null,
          "formulaAttributes": null
        },
        "I85": {
          "value": "C04",
          "formula": null,
          "formulaAttributes": null
        },
        "J85": {
          "value": "TV1",
          "formula": null,
          "formulaAttributes": null
        },
        "K85": {
          "value": "TV2",
          "formula": null,
          "formulaAttributes": null
        },
        "L85": {
          "value": "P0",
          "formula": null,
          "formulaAttributes": null
        },
        "M85": {
          "value": "DOING",
          "formula": null,
          "formulaAttributes": null
        },
        "N85": {
          "value": 0,
          "formula": null,
          "formulaAttributes": null
        },
        "O85": {
          "value": "https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/main/tests/tv5_upstream_week1_review.py",
          "formula": null,
          "formulaAttributes": null
        },
        "P85": {
          "value": "https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/main/reports/TV5_status_review_20261129.md",
          "formula": null,
          "formulaAttributes": null
        },
        "Q85": {
          "value": "CHUA_REVIEW",
          "formula": null,
          "formulaAttributes": null
        },
        "R85": {
          "value": null,
          "formula": null,
          "formulaAttributes": null
        },
        "S85": {
          "value": 0,
          "formula": null,
          "formulaAttributes": {
            "t": "shared",
            "si": "4"
          }
        },
        "T85": {
          "value": "CHỜ NGÀY BẮT ĐẦU",
          "formula": null,
          "formulaAttributes": {
            "t": "shared",
            "ca": "1",
            "si": "5"
          }
        },
        "U85": {
          "value": 46355,
          "formula": null,
          "formulaAttributes": null
        },
        "V85": {
          "value": "Hạn mới theo T0=18/11/2026: 21–23/11, khi có ERD. Issue #38.\nĐồng bộ 29/11/2026: ERD/audit TV2 và review kỹ thuật TV3 đã có. TV5 cần kiểm lại độc lập phạm vi PK/FK và ghi rõ VERIFIED/PARTIAL/UNSUPPORTED; hai việc tuần 1 được TV1 duyệt không bao gồm nghiệm thu FK lịch sử.\nChốt 29/11/2026: đã có kiểm prototype/ERD tuần 1 trong hồ sơ TV5. Mới hoàn thành một phần; chưa PASS toàn audit từng quan hệ và before/after JOIN; #38 giữ mở.",
          "formula": null,
          "formulaAttributes": null
        },
        "W85": {
          "value": "Ghi rõ trong phân công",
          "formula": null,
          "formulaAttributes": null
        }
      },
      "title": "Review ERD & quan hệ khóa",
      "subtitle": "Kiểm PK/FK độc lập",
      "finding": "Đã kiểm prototype/ERD tuần 1: 32 kiểm PostgreSQL và đối chiếu khóa mẫu. Chưa nghiệm thu pipeline G2 đầy đủ hoặc audit từng quan hệ.",
      "expectedFiles": [
        "reports/qa_erd_fk_review.csv"
      ],
      "inputFiles": [
        "docs/04_relationship_audit.csv",
        "docs/04_source_model_handoff.md",
        "docs/TV3_week1_erd_review.md"
      ],
      "nextAction": "Tiếp tục #37 kiểm đủ tháng 04 qua Staging/ODS/Fact/Mart; #38 audit từng quan hệ. Không dùng kết quả mẫu làm PASS toàn pipeline.",
      "due": "21–23/11/2026",
      "readiness": "Đã kiểm một phần · chưa nghiệm thu",
      "acceptanceChecks": [
        false,
        false,
        false,
        true,
        true
      ],
      "acceptedComputed": 0,
      "effectiveStatus": "DOING",
      "handoffComplete": false,
      "expectedFileAudit": [
        {
          "path": "reports/qa_erd_fk_review.csv",
          "exists": false
        }
      ],
      "technicalVerified": false,
      "technicalReviewSource": null
    },
    {
      "id": "L5-06",
      "owner": "TV5",
      "week": 2,
      "startDay": 13,
      "endDay": 14,
      "description": "Test MVP một tháng: source→ODS→Fact→Mart→DAX, ghi sai khác/nếu có; chặn G2 nếu KPI sai",
      "deliverable": "reports/07_mvp_reconciliation.csv",
      "criterion": "C11",
      "reviewerExpected": "TV1 / TV3",
      "priority": "P0",
      "status": "TODO",
      "selfProgress": 0,
      "productLink": null,
      "evidenceLink": null,
      "reviewResult": "CHUA_REVIEW",
      "confirmer": null,
      "accepted": 0,
      "note": "Hạn mới theo T0=18/11/2026: 25/11 – ký PASS/FAIL G2. Issue #39.\nĐồng bộ 29/11/2026: MVP tháng 04 của TV3/TV4 đã chạy. Chưa thấy biên bản MVP độc lập TV5 từ source tới DAX; nhận dump/runbook và đối soát đúng cùng phiên bản.",
      "row": 86,
      "range": "A86:W86",
      "rawCells": {
        "A86": {
          "value": "L5-06",
          "formula": null,
          "formulaAttributes": null
        },
        "B86": {
          "value": "TV5",
          "formula": null,
          "formulaAttributes": null
        },
        "C86": {
          "value": "Tuần 2",
          "formula": null,
          "formulaAttributes": null
        },
        "D86": {
          "value": 13,
          "formula": null,
          "formulaAttributes": null
        },
        "E86": {
          "value": 14,
          "formula": null,
          "formulaAttributes": null
        },
        "F86": {
          "value": null,
          "formula": "IF(Cai_dat!$B$5=\"\",\"\",Cai_dat!$B$5+E86-1)",
          "formulaAttributes": {}
        },
        "G86": {
          "value": "Test MVP một tháng: source→ODS→Fact→Mart→DAX, ghi sai khác/nếu có; chặn G2 nếu KPI sai",
          "formula": null,
          "formulaAttributes": null
        },
        "H86": {
          "value": "reports/07_mvp_reconciliation.csv",
          "formula": null,
          "formulaAttributes": null
        },
        "I86": {
          "value": "C11",
          "formula": null,
          "formulaAttributes": null
        },
        "J86": {
          "value": "TV1 / TV3",
          "formula": null,
          "formulaAttributes": null
        },
        "L86": {
          "value": "P0",
          "formula": null,
          "formulaAttributes": null
        },
        "M86": {
          "value": "TODO",
          "formula": null,
          "formulaAttributes": null
        },
        "N86": {
          "value": 0,
          "formula": null,
          "formulaAttributes": null
        },
        "O86": {
          "value": null,
          "formula": null,
          "formulaAttributes": null
        },
        "P86": {
          "value": null,
          "formula": null,
          "formulaAttributes": null
        },
        "Q86": {
          "value": "CHUA_REVIEW",
          "formula": null,
          "formulaAttributes": null
        },
        "R86": {
          "value": null,
          "formula": null,
          "formulaAttributes": null
        },
        "S86": {
          "value": 0,
          "formula": null,
          "formulaAttributes": {
            "t": "shared",
            "si": "4"
          }
        },
        "T86": {
          "value": "CHỜ NGÀY BẮT ĐẦU",
          "formula": null,
          "formulaAttributes": {
            "t": "shared",
            "ca": "1",
            "si": "5"
          }
        },
        "U86": {
          "value": 46355,
          "formula": null,
          "formulaAttributes": null
        },
        "V86": {
          "value": "Hạn mới theo T0=18/11/2026: 25/11 – ký PASS/FAIL G2. Issue #39.\nĐồng bộ 29/11/2026: MVP tháng 04 của TV3/TV4 đã chạy. Chưa thấy biên bản MVP độc lập TV5 từ source tới DAX; nhận dump/runbook và đối soát đúng cùng phiên bản.",
          "formula": null,
          "formulaAttributes": null
        },
        "W86": {
          "value": "Ghi rõ trong phân công",
          "formula": null,
          "formulaAttributes": null
        }
      },
      "title": "Đối soát MVP đến Power BI",
      "subtitle": "Ký kết quả G2",
      "finding": "TV4 đã có kết quả MVP tháng 04/2025; tài liệu vẫn ghi chờ TV5 đối soát SQL–DAX độc lập.",
      "expectedFiles": [
        "reports/07_mvp_reconciliation.csv"
      ],
      "inputFiles": [
        "docs/11_mvp_k01_result.md",
        "reports/07_reconciliation.csv",
        "sql/05_g2_kpi.sql"
      ],
      "nextAction": "Đối chiếu Parquet → ODS → Fact → Mart → SQL → DAX cùng filter tháng/cơ quan; ghi actual, delta, evidence và kết luận PASS/FAIL.",
      "due": "25/11/2026",
      "readiness": "MVP đã bàn giao",
      "acceptanceChecks": [
        false,
        false,
        false,
        false,
        false
      ],
      "acceptedComputed": 0,
      "effectiveStatus": "TODO",
      "handoffComplete": false,
      "expectedFileAudit": [
        {
          "path": "reports/07_mvp_reconciliation.csv",
          "exists": false
        }
      ],
      "technicalVerified": false,
      "technicalReviewSource": null
    },
    {
      "id": "L5-07",
      "owner": "TV5",
      "week": 3,
      "startDay": 15,
      "endDay": 18,
      "description": "Test T01–T10 trên 12 file, kiểm tổng 9.181.290 qua 3 family; báo tất cả trường hợp loại/exception và các bảng Dimension row count",
      "deliverable": "reports/07_reconciliation.csv",
      "criterion": "C07",
      "reviewerExpected": "TV2 / TV5",
      "priority": "P0",
      "status": "TODO",
      "selfProgress": 0,
      "productLink": null,
      "evidenceLink": null,
      "reviewResult": "CHUA_REVIEW",
      "confirmer": null,
      "accepted": 0,
      "note": "Đồng bộ 29/11/2026: Pipeline main có 84 SQL PASS và 12 DAX PENDING do bên triển khai chạy. TV5 chưa replay riêng 12 file, không chuyển DONE từ bằng chứng tự kiểm này.",
      "row": 87,
      "range": "A87:W87",
      "rawCells": {
        "A87": {
          "value": "L5-07",
          "formula": null,
          "formulaAttributes": null
        },
        "B87": {
          "value": "TV5",
          "formula": null,
          "formulaAttributes": null
        },
        "C87": {
          "value": "Tuần 3",
          "formula": null,
          "formulaAttributes": null
        },
        "D87": {
          "value": 15,
          "formula": null,
          "formulaAttributes": null
        },
        "E87": {
          "value": 18,
          "formula": null,
          "formulaAttributes": null
        },
        "F87": {
          "value": null,
          "formula": "IF(Cai_dat!$B$5=\"\",\"\",Cai_dat!$B$5+E87-1)",
          "formulaAttributes": {}
        },
        "G87": {
          "value": "Test T01–T10 trên 12 file, kiểm tổng 9.181.290 qua 3 family; báo tất cả trường hợp loại/exception và các bảng Dimension row count",
          "formula": null,
          "formulaAttributes": null
        },
        "H87": {
          "value": "reports/07_reconciliation.csv",
          "formula": null,
          "formulaAttributes": null
        },
        "I87": {
          "value": "C07",
          "formula": null,
          "formulaAttributes": null
        },
        "J87": {
          "value": "TV2 / TV5",
          "formula": null,
          "formulaAttributes": null
        },
        "L87": {
          "value": "P0",
          "formula": null,
          "formulaAttributes": null
        },
        "M87": {
          "value": "TODO",
          "formula": null,
          "formulaAttributes": null
        },
        "N87": {
          "value": 0,
          "formula": null,
          "formulaAttributes": null
        },
        "O87": {
          "value": null,
          "formula": null,
          "formulaAttributes": null
        },
        "P87": {
          "value": null,
          "formula": null,
          "formulaAttributes": null
        },
        "Q87": {
          "value": "CHUA_REVIEW",
          "formula": null,
          "formulaAttributes": null
        },
        "R87": {
          "value": null,
          "formula": null,
          "formulaAttributes": null
        },
        "S87": {
          "value": 0,
          "formula": null,
          "formulaAttributes": {
            "t": "shared",
            "si": "4"
          }
        },
        "T87": {
          "value": "CHỜ NGÀY BẮT ĐẦU",
          "formula": null,
          "formulaAttributes": {
            "t": "shared",
            "ca": "1",
            "si": "5"
          }
        },
        "U87": {
          "value": 46355,
          "formula": null,
          "formulaAttributes": null
        },
        "V87": {
          "value": "Đồng bộ 29/11/2026: Pipeline main có 84 SQL PASS và 12 DAX PENDING do bên triển khai chạy. TV5 chưa replay riêng 12 file, không chuyển DONE từ bằng chứng tự kiểm này.",
          "formula": null,
          "formulaAttributes": null
        },
        "W87": {
          "value": "Ghi rõ trong phân công",
          "formula": null,
          "formulaAttributes": null
        }
      },
      "title": "Đối soát full 12 file",
      "subtitle": "Kiểm 9.181.290 bản ghi",
      "finding": "TV3 đã nạp full baseline và xuất file counts; các kết quả vẫn ghi PENDING TV5.",
      "expectedFiles": [
        "reports/07_reconciliation.csv"
      ],
      "inputFiles": [
        "reports/week3/07_file_counts.csv",
        "reports/week3/07_reconciliation.csv",
        "reports/TV3_week3_summary.md"
      ],
      "nextAction": "Replay đủ 12 file trên QA riêng, đối chiếu từng file/family và Dimension. Baseline: Employment 9.057.997; Accessions 30.782; Separations 92.511.",
      "due": "Ngày 15–18",
      "readiness": "Full baseline đã có",
      "acceptanceChecks": [
        false,
        false,
        false,
        false,
        false
      ],
      "acceptedComputed": 0,
      "effectiveStatus": "TODO",
      "handoffComplete": false,
      "expectedFileAudit": [
        {
          "path": "reports/07_reconciliation.csv",
          "exists": true
        }
      ],
      "technicalVerified": false,
      "technicalReviewSource": null
    },
    {
      "id": "L5-08",
      "owner": "TV5",
      "week": 3,
      "startDay": 18,
      "endDay": 20,
      "description": "Test rerun file tháng 05, kiểm COUNT/KPI/FK không đổi và log SKIPPED/UPSERT; kiểm file version không bị cộng chồng",
      "deliverable": "tests/idempotence_results.md",
      "criterion": "C07",
      "reviewerExpected": "TV2 / TV5",
      "priority": "P0",
      "status": "TODO",
      "selfProgress": 0,
      "productLink": null,
      "evidenceLink": null,
      "reviewResult": "CHUA_REVIEW",
      "confirmer": null,
      "accepted": 0,
      "note": "Đồng bộ 29/11/2026: TV3/TV1 đã có rerun bằng chứng; TV5 chưa chạy lại trên môi trường riêng và ký idempotence. Dùng bản mới, không đếm log của người triển khai là QA độc lập.",
      "row": 88,
      "range": "A88:W88",
      "rawCells": {
        "A88": {
          "value": "L5-08",
          "formula": null,
          "formulaAttributes": null
        },
        "B88": {
          "value": "TV5",
          "formula": null,
          "formulaAttributes": null
        },
        "C88": {
          "value": "Tuần 3",
          "formula": null,
          "formulaAttributes": null
        },
        "D88": {
          "value": 18,
          "formula": null,
          "formulaAttributes": null
        },
        "E88": {
          "value": 20,
          "formula": null,
          "formulaAttributes": null
        },
        "F88": {
          "value": null,
          "formula": "IF(Cai_dat!$B$5=\"\",\"\",Cai_dat!$B$5+E88-1)",
          "formulaAttributes": {}
        },
        "G88": {
          "value": "Test rerun file tháng 05, kiểm COUNT/KPI/FK không đổi và log SKIPPED/UPSERT; kiểm file version không bị cộng chồng",
          "formula": null,
          "formulaAttributes": null
        },
        "H88": {
          "value": "tests/idempotence_results.md",
          "formula": null,
          "formulaAttributes": null
        },
        "I88": {
          "value": "C07",
          "formula": null,
          "formulaAttributes": null
        },
        "J88": {
          "value": "TV2 / TV5",
          "formula": null,
          "formulaAttributes": null
        },
        "L88": {
          "value": "P0",
          "formula": null,
          "formulaAttributes": null
        },
        "M88": {
          "value": "TODO",
          "formula": null,
          "formulaAttributes": null
        },
        "N88": {
          "value": 0,
          "formula": null,
          "formulaAttributes": null
        },
        "O88": {
          "value": null,
          "formula": null,
          "formulaAttributes": null
        },
        "P88": {
          "value": null,
          "formula": null,
          "formulaAttributes": null
        },
        "Q88": {
          "value": "CHUA_REVIEW",
          "formula": null,
          "formulaAttributes": null
        },
        "R88": {
          "value": null,
          "formula": null,
          "formulaAttributes": null
        },
        "S88": {
          "value": 0,
          "formula": null,
          "formulaAttributes": {
            "t": "shared",
            "si": "4"
          }
        },
        "T88": {
          "value": "CHỜ NGÀY BẮT ĐẦU",
          "formula": null,
          "formulaAttributes": {
            "t": "shared",
            "ca": "1",
            "si": "5"
          }
        },
        "U88": {
          "value": 46355,
          "formula": null,
          "formulaAttributes": null
        },
        "V88": {
          "value": "Đồng bộ 29/11/2026: TV3/TV1 đã có rerun bằng chứng; TV5 chưa chạy lại trên môi trường riêng và ký idempotence. Dùng bản mới, không đếm log của người triển khai là QA độc lập.",
          "formula": null,
          "formulaAttributes": null
        },
        "W88": {
          "value": "Ghi rõ trong phân công",
          "formula": null,
          "formulaAttributes": null
        }
      },
      "title": "Rerun tháng 05 & version",
      "subtitle": "Kiểm idempotence",
      "finding": "TV3 có 17 phép so count/digest PASS sau rerun; reviewer ghi chờ TV5. Replacement với nguồn republish thật chưa được thử.",
      "expectedFiles": [
        "tests/idempotence_results.md"
      ],
      "inputFiles": [
        "reports/week3/TV3_week3_rerun_results.csv",
        "docs/TV3_week3_runbook.md",
        "reports/TV3_week3_open_items.csv"
      ],
      "nextAction": "Tự chạy lại tháng 05, so count/KPI/FK/digest trước–sau và kiểm SKIPPED/version. Ghi rõ replacement thật NOT_TESTED khi chưa có file republish.",
      "due": "Ngày 18–20",
      "readiness": "Cần replay độc lập",
      "acceptanceChecks": [
        false,
        false,
        false,
        false,
        false
      ],
      "acceptedComputed": 0,
      "effectiveStatus": "TODO",
      "handoffComplete": false,
      "expectedFileAudit": [
        {
          "path": "tests/idempotence_results.md",
          "exists": false
        }
      ],
      "technicalVerified": false,
      "technicalReviewSource": null
    },
    {
      "id": "L5-09",
      "owner": "TV5",
      "week": 3,
      "startDay": 20,
      "endDay": 21,
      "description": "Kiểm source-to-target mapping 10 KPI, bắt lỗi report_month vs effective_month, REDACTED, Unknown and orphan",
      "deliverable": "issue + kết quả pass/fail",
      "criterion": "C11",
      "reviewerExpected": "TV1 / TV3",
      "priority": "P0",
      "status": "TODO",
      "selfProgress": 0,
      "productLink": null,
      "evidenceLink": null,
      "reviewResult": "CHUA_REVIEW",
      "confirmer": null,
      "accepted": 0,
      "note": "Đồng bộ 29/11/2026: Nhận KPI dictionary/mapping TV2 và bộ tham chiếu PR #60; K05/K09 còn mở, report/effective và BLANK/0 cần kiểm. Chưa có kết quả kiểm độc lập 10 KPI của TV5.",
      "row": 89,
      "range": "A89:W89",
      "rawCells": {
        "A89": {
          "value": "L5-09",
          "formula": null,
          "formulaAttributes": null
        },
        "B89": {
          "value": "TV5",
          "formula": null,
          "formulaAttributes": null
        },
        "C89": {
          "value": "Tuần 3",
          "formula": null,
          "formulaAttributes": null
        },
        "D89": {
          "value": 20,
          "formula": null,
          "formulaAttributes": null
        },
        "E89": {
          "value": 21,
          "formula": null,
          "formulaAttributes": null
        },
        "F89": {
          "value": null,
          "formula": "IF(Cai_dat!$B$5=\"\",\"\",Cai_dat!$B$5+E89-1)",
          "formulaAttributes": {}
        },
        "G89": {
          "value": "Kiểm source-to-target mapping 10 KPI, bắt lỗi report_month vs effective_month, REDACTED, Unknown and orphan",
          "formula": null,
          "formulaAttributes": null
        },
        "H89": {
          "value": "issue + kết quả pass/fail",
          "formula": null,
          "formulaAttributes": null
        },
        "I89": {
          "value": "C11",
          "formula": null,
          "formulaAttributes": null
        },
        "J89": {
          "value": "TV1 / TV3",
          "formula": null,
          "formulaAttributes": null
        },
        "L89": {
          "value": "P0",
          "formula": null,
          "formulaAttributes": null
        },
        "M89": {
          "value": "TODO",
          "formula": null,
          "formulaAttributes": null
        },
        "N89": {
          "value": 0,
          "formula": null,
          "formulaAttributes": null
        },
        "O89": {
          "value": null,
          "formula": null,
          "formulaAttributes": null
        },
        "P89": {
          "value": null,
          "formula": null,
          "formulaAttributes": null
        },
        "Q89": {
          "value": "CHUA_REVIEW",
          "formula": null,
          "formulaAttributes": null
        },
        "R89": {
          "value": null,
          "formula": null,
          "formulaAttributes": null
        },
        "S89": {
          "value": 0,
          "formula": null,
          "formulaAttributes": {
            "t": "shared",
            "si": "4"
          }
        },
        "T89": {
          "value": "CHỜ NGÀY BẮT ĐẦU",
          "formula": null,
          "formulaAttributes": {
            "t": "shared",
            "ca": "1",
            "si": "5"
          }
        },
        "U89": {
          "value": 46355,
          "formula": null,
          "formulaAttributes": null
        },
        "V89": {
          "value": "Đồng bộ 29/11/2026: Nhận KPI dictionary/mapping TV2 và bộ tham chiếu PR #60; K05/K09 còn mở, report/effective và BLANK/0 cần kiểm. Chưa có kết quả kiểm độc lập 10 KPI của TV5.",
          "formula": null,
          "formulaAttributes": null
        },
        "W89": {
          "value": "Ghi rõ trong phân công",
          "formula": null,
          "formulaAttributes": null
        }
      },
      "title": "Kiểm mô hình & 10 KPI",
      "subtitle": "Kiểm G3 và time roles",
      "finding": "Có reconciliation SQL của TV3; 12 dòng DAX còn PENDING, chưa có QA độc lập TV5 cho mapping 10 KPI.",
      "expectedFiles": [
        "issue + kết quả PASS/FAIL cho L5-09"
      ],
      "inputFiles": [
        "reports/week3/07_reconciliation.csv",
        "sql/07_g3_kpi.sql",
        "docs/02_kpi_dictionary.csv",
        "reports/TV3_week3_open_items.csv"
      ],
      "nextAction": "Kiểm 3 Fact, 2 Mart theo phân công, Dimension keys, Unknown/orphan, 10 KPI và report_month/effective_month. Đối soát SQL–DAX khi có PBIX đủ kỳ.",
      "due": "Ngày 20–21",
      "readiness": "Chờ QA & DAX đầy đủ",
      "acceptanceChecks": [
        false,
        false,
        false,
        false,
        false
      ],
      "acceptedComputed": 0,
      "effectiveStatus": "TODO",
      "handoffComplete": false,
      "expectedFileAudit": [
        {
          "path": "issue + kết quả PASS/FAIL cho L5-09",
          "exists": false
        }
      ],
      "technicalVerified": false,
      "technicalReviewSource": null
    }
  ],
  "headers": {
    "row": 5,
    "cells": {
      "A5": {
        "value": "ID",
        "formula": null,
        "formulaAttributes": null
      },
      "B5": {
        "value": "Thành viên",
        "formula": null,
        "formulaAttributes": null
      },
      "C5": {
        "value": "Tuần/chặng",
        "formula": null,
        "formulaAttributes": null
      },
      "D5": {
        "value": "Ngày từ (#)",
        "formula": null,
        "formulaAttributes": null
      },
      "E5": {
        "value": "Hạn ngày (#)",
        "formula": null,
        "formulaAttributes": null
      },
      "F5": {
        "value": "Hạn ngày thực",
        "formula": null,
        "formulaAttributes": null
      },
      "G5": {
        "value": "Nội dung công việc chi tiết",
        "formula": null,
        "formulaAttributes": null
      },
      "H5": {
        "value": "Đầu ra/bằng chứng cần bàn giao",
        "formula": null,
        "formulaAttributes": null
      },
      "I5": {
        "value": "Tiêu chí chính",
        "formula": null,
        "formulaAttributes": null
      },
      "J5": {
        "value": "Người review",
        "formula": null,
        "formulaAttributes": null
      },
      "K5": {
        "value": "Phối hợp TV khác",
        "formula": null,
        "formulaAttributes": null
      },
      "L5": {
        "value": "Ưu tiên",
        "formula": null,
        "formulaAttributes": null
      },
      "M5": {
        "value": "Trạng thái",
        "formula": null,
        "formulaAttributes": null
      },
      "N5": {
        "value": "Tiến độ tự báo (%)",
        "formula": null,
        "formulaAttributes": null
      },
      "O5": {
        "value": "Link sản phẩm/commit",
        "formula": null,
        "formulaAttributes": null
      },
      "P5": {
        "value": "Link minh chứng/test",
        "formula": null,
        "formulaAttributes": null
      },
      "Q5": {
        "value": "Kết quả review",
        "formula": null,
        "formulaAttributes": null
      },
      "R5": {
        "value": "Người xác nhận",
        "formula": null,
        "formulaAttributes": null
      },
      "S5": {
        "value": "Đạt nghiệm thu",
        "formula": null,
        "formulaAttributes": null
      },
      "T5": {
        "value": "Cảnh báo thời hạn",
        "formula": null,
        "formulaAttributes": null
      },
      "U5": {
        "value": "Cập nhật lần cuối",
        "formula": null,
        "formulaAttributes": null
      },
      "V5": {
        "value": "Vướng mắc / bước tiếp",
        "formula": null,
        "formulaAttributes": null
      },
      "W5": {
        "value": "Cơ sở ngày hạn",
        "formula": null,
        "formulaAttributes": null
      }
    }
  },
  "instructions": {
    "Tong_quan": [
      {
        "row": 1,
        "cells": {
          "A1": {
            "value": "NHÓM 13 | PROGRESS CONTROL CENTER",
            "formula": null,
            "formulaAttributes": null
          },
          "B1": {
            "value": "NHÓM 13 | PROGRESS CONTROL CENTER",
            "formula": null,
            "formulaAttributes": null
          },
          "C1": {
            "value": "NHÓM 13 | PROGRESS CONTROL CENTER",
            "formula": null,
            "formulaAttributes": null
          },
          "D1": {
            "value": "NHÓM 13 | PROGRESS CONTROL CENTER",
            "formula": null,
            "formulaAttributes": null
          },
          "E1": {
            "value": "NHÓM 13 | PROGRESS CONTROL CENTER",
            "formula": null,
            "formulaAttributes": null
          },
          "F1": {
            "value": "NHÓM 13 | PROGRESS CONTROL CENTER",
            "formula": null,
            "formulaAttributes": null
          },
          "G1": {
            "value": "NHÓM 13 | PROGRESS CONTROL CENTER",
            "formula": null,
            "formulaAttributes": null
          },
          "H1": {
            "value": "NHÓM 13 | PROGRESS CONTROL CENTER",
            "formula": null,
            "formulaAttributes": null
          },
          "I1": {
            "value": "NHÓM 13 | PROGRESS CONTROL CENTER",
            "formula": null,
            "formulaAttributes": null
          },
          "J1": {
            "value": "NHÓM 13 | PROGRESS CONTROL CENTER",
            "formula": null,
            "formulaAttributes": null
          },
          "K1": {
            "value": "NHÓM 13 | PROGRESS CONTROL CENTER",
            "formula": null,
            "formulaAttributes": null
          },
          "L1": {
            "value": "NHÓM 13 | PROGRESS CONTROL CENTER",
            "formula": null,
            "formulaAttributes": null
          },
          "M1": {
            "value": "NHÓM 13 | PROGRESS CONTROL CENTER",
            "formula": null,
            "formulaAttributes": null
          },
          "N1": {
            "value": "NHÓM 13 | PROGRESS CONTROL CENTER",
            "formula": null,
            "formulaAttributes": null
          }
        }
      },
      {
        "row": 2,
        "cells": {
          "A2": {
            "value": "NHÓM 13 | PROGRESS CONTROL CENTER",
            "formula": null,
            "formulaAttributes": null
          },
          "B2": {
            "value": "NHÓM 13 | PROGRESS CONTROL CENTER",
            "formula": null,
            "formulaAttributes": null
          },
          "C2": {
            "value": "NHÓM 13 | PROGRESS CONTROL CENTER",
            "formula": null,
            "formulaAttributes": null
          },
          "D2": {
            "value": "NHÓM 13 | PROGRESS CONTROL CENTER",
            "formula": null,
            "formulaAttributes": null
          },
          "E2": {
            "value": "NHÓM 13 | PROGRESS CONTROL CENTER",
            "formula": null,
            "formulaAttributes": null
          },
          "F2": {
            "value": "NHÓM 13 | PROGRESS CONTROL CENTER",
            "formula": null,
            "formulaAttributes": null
          },
          "G2": {
            "value": "NHÓM 13 | PROGRESS CONTROL CENTER",
            "formula": null,
            "formulaAttributes": null
          },
          "H2": {
            "value": "NHÓM 13 | PROGRESS CONTROL CENTER",
            "formula": null,
            "formulaAttributes": null
          },
          "I2": {
            "value": "NHÓM 13 | PROGRESS CONTROL CENTER",
            "formula": null,
            "formulaAttributes": null
          },
          "J2": {
            "value": "NHÓM 13 | PROGRESS CONTROL CENTER",
            "formula": null,
            "formulaAttributes": null
          },
          "K2": {
            "value": "NHÓM 13 | PROGRESS CONTROL CENTER",
            "formula": null,
            "formulaAttributes": null
          },
          "L2": {
            "value": "NHÓM 13 | PROGRESS CONTROL CENTER",
            "formula": null,
            "formulaAttributes": null
          },
          "M2": {
            "value": "NHÓM 13 | PROGRESS CONTROL CENTER",
            "formula": null,
            "formulaAttributes": null
          },
          "N2": {
            "value": "NHÓM 13 | PROGRESS CONTROL CENTER",
            "formula": null,
            "formulaAttributes": null
          }
        }
      },
      {
        "row": 3,
        "cells": {
          "A3": {
            "value": "Theo dõi 92 task · 5 thành viên · 5,5 tuần · C01–C11. Số đã hoàn thành chỉ tính khi có nghiệm thu PASS và đủ bằng chứng.",
            "formula": null,
            "formulaAttributes": null
          },
          "B3": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "C3": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "D3": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "E3": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "F3": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "G3": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "H3": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "I3": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "J3": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "K3": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "L3": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "M3": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "N3": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          }
        }
      },
      {
        "row": 5,
        "cells": {
          "A5": {
            "value": "TỔNG NHIỆM VỤ",
            "formula": null,
            "formulaAttributes": null
          },
          "B5": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "C5": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "D5": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "E5": {
            "value": "ĐƯỢC NGHIỆM THU",
            "formula": null,
            "formulaAttributes": null
          },
          "F5": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "G5": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "H5": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "I5": {
            "value": "TỶ LỆ ĐẠT",
            "formula": null,
            "formulaAttributes": null
          },
          "J5": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "K5": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "L5": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "M5": {
            "value": "ĐANG BỊ CHẶN",
            "formula": null,
            "formulaAttributes": null
          },
          "N5": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          }
        }
      },
      {
        "row": 6,
        "cells": {
          "A6": {
            "value": 92,
            "formula": "COUNTA('92_nhiem_vu'!$A$6:$A$97)",
            "formulaAttributes": {}
          },
          "B6": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "C6": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "D6": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "E6": {
            "value": 0,
            "formula": "COUNTIF('92_nhiem_vu'!$S$6:$S$97,1)",
            "formulaAttributes": {}
          },
          "F6": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "G6": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "H6": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "I6": {
            "value": 0,
            "formula": "IF(A6=0,0,E6/A6)",
            "formulaAttributes": {}
          },
          "J6": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "K6": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "L6": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "M6": {
            "value": 1,
            "formula": "COUNTIF('92_nhiem_vu'!$M$6:$M$97,\"BLOCKED\")",
            "formulaAttributes": {}
          },
          "N6": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          }
        }
      },
      {
        "row": 7,
        "cells": {
          "A7": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "B7": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "C7": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "D7": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "E7": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "F7": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "G7": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "H7": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "I7": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "J7": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "K7": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "L7": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "M7": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "N7": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          }
        }
      },
      {
        "row": 9,
        "cells": {
          "A9": {
            "value": "TIẾN ĐỘ THEO THÀNH VIÊN",
            "formula": null,
            "formulaAttributes": null
          },
          "B9": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "C9": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "D9": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "H9": {
            "value": "TIẾN ĐỘ THEO CHẶNG",
            "formula": null,
            "formulaAttributes": null
          },
          "I9": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "J9": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "K9": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          }
        }
      },
      {
        "row": 10,
        "cells": {
          "A10": {
            "value": "Thành viên",
            "formula": null,
            "formulaAttributes": null
          },
          "B10": {
            "value": "Tổng task",
            "formula": null,
            "formulaAttributes": null
          },
          "C10": {
            "value": "Nghiệm thu",
            "formula": null,
            "formulaAttributes": null
          },
          "D10": {
            "value": "Tỷ lệ",
            "formula": null,
            "formulaAttributes": null
          },
          "E10": {
            "value": "Blocked",
            "formula": null,
            "formulaAttributes": null
          },
          "H10": {
            "value": "Giai đoạn",
            "formula": null,
            "formulaAttributes": null
          },
          "I10": {
            "value": "Tổng task",
            "formula": null,
            "formulaAttributes": null
          },
          "J10": {
            "value": "Nghiệm thu",
            "formula": null,
            "formulaAttributes": null
          },
          "K10": {
            "value": "Tỷ lệ",
            "formula": null,
            "formulaAttributes": null
          },
          "L10": {
            "value": "Blocked",
            "formula": null,
            "formulaAttributes": null
          }
        }
      },
      {
        "row": 11,
        "cells": {
          "A11": {
            "value": "TV1",
            "formula": null,
            "formulaAttributes": null
          },
          "B11": {
            "value": 23,
            "formula": "COUNTIF('92_nhiem_vu'!$B$6:$B$97,A11)",
            "formulaAttributes": {}
          },
          "C11": {
            "value": 0,
            "formula": "COUNTIFS('92_nhiem_vu'!$B$6:$B$97,A11,'92_nhiem_vu'!$S$6:$S$97,1)",
            "formulaAttributes": {}
          },
          "D11": {
            "value": 0,
            "formula": "IF(B11=0,0,C11/B11)",
            "formulaAttributes": {}
          },
          "E11": {
            "value": 0,
            "formula": "COUNTIFS('92_nhiem_vu'!$B$6:$B$97,A11,'92_nhiem_vu'!$M$6:$M$97,\"BLOCKED\")",
            "formulaAttributes": {}
          },
          "H11": {
            "value": "Tuần 1",
            "formula": null,
            "formulaAttributes": null
          },
          "I11": {
            "value": 21,
            "formula": "COUNTIF('92_nhiem_vu'!$C$6:$C$97,H11)",
            "formulaAttributes": {}
          },
          "J11": {
            "value": 0,
            "formula": "COUNTIFS('92_nhiem_vu'!$C$6:$C$97,H11,'92_nhiem_vu'!$S$6:$S$97,1)",
            "formulaAttributes": {}
          },
          "K11": {
            "value": 0,
            "formula": "IF(I11=0,0,J11/I11)",
            "formulaAttributes": {
              "t": "shared",
              "ref": "K11:K16",
              "si": "0"
            }
          },
          "L11": {
            "value": 1,
            "formula": "COUNTIFS('92_nhiem_vu'!$C$6:$C$97,H11,'92_nhiem_vu'!$M$6:$M$97,\"BLOCKED\")",
            "formulaAttributes": {}
          }
        }
      },
      {
        "row": 12,
        "cells": {
          "A12": {
            "value": "TV2",
            "formula": null,
            "formulaAttributes": null
          },
          "B12": {
            "value": 18,
            "formula": "COUNTIF('92_nhiem_vu'!$B$6:$B$97,A12)",
            "formulaAttributes": {}
          },
          "C12": {
            "value": 0,
            "formula": "COUNTIFS('92_nhiem_vu'!$B$6:$B$97,A12,'92_nhiem_vu'!$S$6:$S$97,1)",
            "formulaAttributes": {}
          },
          "D12": {
            "value": 0,
            "formula": "IF(B12=0,0,C12/B12)",
            "formulaAttributes": {}
          },
          "E12": {
            "value": 0,
            "formula": "COUNTIFS('92_nhiem_vu'!$B$6:$B$97,A12,'92_nhiem_vu'!$M$6:$M$97,\"BLOCKED\")",
            "formulaAttributes": {}
          },
          "H12": {
            "value": "Tuần 2",
            "formula": null,
            "formulaAttributes": null
          },
          "I12": {
            "value": 22,
            "formula": "COUNTIF('92_nhiem_vu'!$C$6:$C$97,H12)",
            "formulaAttributes": {}
          },
          "J12": {
            "value": 0,
            "formula": "COUNTIFS('92_nhiem_vu'!$C$6:$C$97,H12,'92_nhiem_vu'!$S$6:$S$97,1)",
            "formulaAttributes": {}
          },
          "K12": {
            "value": 0,
            "formula": null,
            "formulaAttributes": {
              "t": "shared",
              "si": "0"
            }
          },
          "L12": {
            "value": 0,
            "formula": "COUNTIFS('92_nhiem_vu'!$C$6:$C$97,H12,'92_nhiem_vu'!$M$6:$M$97,\"BLOCKED\")",
            "formulaAttributes": {}
          }
        }
      },
      {
        "row": 13,
        "cells": {
          "A13": {
            "value": "TV3",
            "formula": null,
            "formulaAttributes": null
          },
          "B13": {
            "value": 18,
            "formula": "COUNTIF('92_nhiem_vu'!$B$6:$B$97,A13)",
            "formulaAttributes": {}
          },
          "C13": {
            "value": 0,
            "formula": "COUNTIFS('92_nhiem_vu'!$B$6:$B$97,A13,'92_nhiem_vu'!$S$6:$S$97,1)",
            "formulaAttributes": {}
          },
          "D13": {
            "value": 0,
            "formula": "IF(B13=0,0,C13/B13)",
            "formulaAttributes": {}
          },
          "E13": {
            "value": 1,
            "formula": "COUNTIFS('92_nhiem_vu'!$B$6:$B$97,A13,'92_nhiem_vu'!$M$6:$M$97,\"BLOCKED\")",
            "formulaAttributes": {}
          },
          "H13": {
            "value": "Tuần 3",
            "formula": null,
            "formulaAttributes": null
          },
          "I13": {
            "value": 16,
            "formula": "COUNTIF('92_nhiem_vu'!$C$6:$C$97,H13)",
            "formulaAttributes": {}
          },
          "J13": {
            "value": 0,
            "formula": "COUNTIFS('92_nhiem_vu'!$C$6:$C$97,H13,'92_nhiem_vu'!$S$6:$S$97,1)",
            "formulaAttributes": {}
          },
          "K13": {
            "value": 0,
            "formula": null,
            "formulaAttributes": {
              "t": "shared",
              "si": "0"
            }
          },
          "L13": {
            "value": 0,
            "formula": "COUNTIFS('92_nhiem_vu'!$C$6:$C$97,H13,'92_nhiem_vu'!$M$6:$M$97,\"BLOCKED\")",
            "formulaAttributes": {}
          }
        }
      },
      {
        "row": 14,
        "cells": {
          "A14": {
            "value": "TV4",
            "formula": null,
            "formulaAttributes": null
          },
          "B14": {
            "value": 16,
            "formula": "COUNTIF('92_nhiem_vu'!$B$6:$B$97,A14)",
            "formulaAttributes": {}
          },
          "C14": {
            "value": 0,
            "formula": "COUNTIFS('92_nhiem_vu'!$B$6:$B$97,A14,'92_nhiem_vu'!$S$6:$S$97,1)",
            "formulaAttributes": {}
          },
          "D14": {
            "value": 0,
            "formula": "IF(B14=0,0,C14/B14)",
            "formulaAttributes": {}
          },
          "E14": {
            "value": 0,
            "formula": "COUNTIFS('92_nhiem_vu'!$B$6:$B$97,A14,'92_nhiem_vu'!$M$6:$M$97,\"BLOCKED\")",
            "formulaAttributes": {}
          },
          "H14": {
            "value": "Tuần 4",
            "formula": null,
            "formulaAttributes": null
          },
          "I14": {
            "value": 15,
            "formula": "COUNTIF('92_nhiem_vu'!$C$6:$C$97,H14)",
            "formulaAttributes": {}
          },
          "J14": {
            "value": 0,
            "formula": "COUNTIFS('92_nhiem_vu'!$C$6:$C$97,H14,'92_nhiem_vu'!$S$6:$S$97,1)",
            "formulaAttributes": {}
          },
          "K14": {
            "value": 0,
            "formula": null,
            "formulaAttributes": {
              "t": "shared",
              "si": "0"
            }
          },
          "L14": {
            "value": 0,
            "formula": "COUNTIFS('92_nhiem_vu'!$C$6:$C$97,H14,'92_nhiem_vu'!$M$6:$M$97,\"BLOCKED\")",
            "formulaAttributes": {}
          }
        }
      },
      {
        "row": 15,
        "cells": {
          "A15": {
            "value": "TV5",
            "formula": null,
            "formulaAttributes": null
          },
          "B15": {
            "value": 17,
            "formula": "COUNTIF('92_nhiem_vu'!$B$6:$B$97,A15)",
            "formulaAttributes": {}
          },
          "C15": {
            "value": 0,
            "formula": "COUNTIFS('92_nhiem_vu'!$B$6:$B$97,A15,'92_nhiem_vu'!$S$6:$S$97,1)",
            "formulaAttributes": {}
          },
          "D15": {
            "value": 0,
            "formula": "IF(B15=0,0,C15/B15)",
            "formulaAttributes": {}
          },
          "E15": {
            "value": 0,
            "formula": "COUNTIFS('92_nhiem_vu'!$B$6:$B$97,A15,'92_nhiem_vu'!$M$6:$M$97,\"BLOCKED\")",
            "formulaAttributes": {}
          },
          "H15": {
            "value": "Tuần 5",
            "formula": null,
            "formulaAttributes": null
          },
          "I15": {
            "value": 11,
            "formula": "COUNTIF('92_nhiem_vu'!$C$6:$C$97,H15)",
            "formulaAttributes": {}
          },
          "J15": {
            "value": 0,
            "formula": "COUNTIFS('92_nhiem_vu'!$C$6:$C$97,H15,'92_nhiem_vu'!$S$6:$S$97,1)",
            "formulaAttributes": {}
          },
          "K15": {
            "value": 0,
            "formula": null,
            "formulaAttributes": {
              "t": "shared",
              "si": "0"
            }
          },
          "L15": {
            "value": 0,
            "formula": "COUNTIFS('92_nhiem_vu'!$C$6:$C$97,H15,'92_nhiem_vu'!$M$6:$M$97,\"BLOCKED\")",
            "formulaAttributes": {}
          }
        }
      },
      {
        "row": 16,
        "cells": {
          "H16": {
            "value": "0,5 tuần cuối",
            "formula": null,
            "formulaAttributes": null
          },
          "I16": {
            "value": 7,
            "formula": "COUNTIF('92_nhiem_vu'!$C$6:$C$97,H16)",
            "formulaAttributes": {}
          },
          "J16": {
            "value": 0,
            "formula": "COUNTIFS('92_nhiem_vu'!$C$6:$C$97,H16,'92_nhiem_vu'!$S$6:$S$97,1)",
            "formulaAttributes": {}
          },
          "K16": {
            "value": 0,
            "formula": null,
            "formulaAttributes": {
              "t": "shared",
              "si": "0"
            }
          },
          "L16": {
            "value": 0,
            "formula": "COUNTIFS('92_nhiem_vu'!$C$6:$C$97,H16,'92_nhiem_vu'!$M$6:$M$97,\"BLOCKED\")",
            "formulaAttributes": {}
          }
        }
      },
      {
        "row": 19,
        "cells": {
          "A19": {
            "value": "TÌNH TRẠNG CHUNG",
            "formula": null,
            "formulaAttributes": null
          },
          "B19": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "C19": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "D19": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "H19": {
            "value": "CÁC ĐIỀU KIỆN PHẢI KHÓA",
            "formula": null,
            "formulaAttributes": null
          },
          "I19": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "J19": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "K19": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "L19": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          }
        }
      },
      {
        "row": 20,
        "cells": {
          "A20": {
            "value": "Chờ bắt đầu",
            "formula": null,
            "formulaAttributes": null
          },
          "B20": {
            "value": 73,
            "formula": "COUNTIF('92_nhiem_vu'!$M$6:$M$97,\"TODO\")",
            "formulaAttributes": {}
          },
          "H20": {
            "value": "R01",
            "formula": null,
            "formulaAttributes": null
          },
          "I20": {
            "value": "ERD nguồn thay ERD OLTP",
            "formula": null,
            "formulaAttributes": null
          },
          "K20": {
            "value": "CHƯA XỬ LÝ",
            "formula": "'3_rui_ro'!F6",
            "formulaAttributes": {}
          }
        }
      },
      {
        "row": 21,
        "cells": {
          "A21": {
            "value": "Đang thực hiện",
            "formula": null,
            "formulaAttributes": null
          },
          "B21": {
            "value": 3,
            "formula": "COUNTIF('92_nhiem_vu'!$M$6:$M$97,\"DOING\")",
            "formulaAttributes": {}
          },
          "H21": {
            "value": "R02",
            "formula": null,
            "formulaAttributes": null
          },
          "I21": {
            "value": "Power BI publish to web",
            "formula": null,
            "formulaAttributes": null
          },
          "K21": {
            "value": "CHƯA XỬ LÝ",
            "formula": "'3_rui_ro'!F7",
            "formulaAttributes": {}
          }
        }
      },
      {
        "row": 22,
        "cells": {
          "A22": {
            "value": "Chờ review",
            "formula": null,
            "formulaAttributes": null
          },
          "B22": {
            "value": 15,
            "formula": "COUNTIF('92_nhiem_vu'!$M$6:$M$97,\"REVIEW\")",
            "formulaAttributes": {}
          },
          "H22": {
            "value": "R03",
            "formula": null,
            "formulaAttributes": null
          },
          "I22": {
            "value": "PK/FK bảng mã OPM",
            "formula": null,
            "formulaAttributes": null
          },
          "K22": {
            "value": "CHƯA XỬ LÝ",
            "formula": "'3_rui_ro'!F8",
            "formulaAttributes": {}
          }
        }
      },
      {
        "row": 23,
        "cells": {
          "A23": {
            "value": "Quá hạn",
            "formula": null,
            "formulaAttributes": null
          },
          "B23": {
            "value": 0,
            "formula": "COUNTIF('92_nhiem_vu'!$T$6:$T$97,\"QUÁ HẠN\")",
            "formulaAttributes": {
              "ca": "1"
            }
          },
          "H23": {
            "value": "Ngày bắt đầu",
            "formula": null,
            "formulaAttributes": null
          },
          "I23": {
            "value": "Điền Cai_dat!B5",
            "formula": null,
            "formulaAttributes": null
          },
          "K23": {
            "value": "CHƯA NHẬP",
            "formula": "IF(Cai_dat!B5=\"\",\"CHƯA NHẬP\",Cai_dat!B5)",
            "formulaAttributes": {}
          }
        }
      },
      {
        "row": 26,
        "cells": {
          "A26": {
            "value": "QUY TẮC: Nhiệm vụ chỉ được tính vào tỷ lệ hoàn thành khi có trạng thái DONE + review PASS + người xác nhận + link sản phẩm + link minh chứng. Dùng bộ lọc ở sheet 92_nhiem_vu để xem từng TV hoặc tuần; các ngày hạn chỉ tính khi điền ngày bắt đầu tại Cai_dat!B5.",
            "formula": null,
            "formulaAttributes": null
          },
          "B26": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "C26": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "D26": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "E26": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "F26": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "G26": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "H26": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "I26": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "J26": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "K26": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "L26": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "M26": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "N26": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          }
        }
      },
      {
        "row": 27,
        "cells": {
          "A27": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "B27": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "C27": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "D27": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "E27": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "F27": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "G27": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "H27": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "I27": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "J27": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "K27": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "L27": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "M27": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "N27": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          }
        }
      },
      {
        "row": 29,
        "cells": {
          "A29": {
            "value": "Cảnh báo học thuật: ERD nguồn tái cấu trúc từ mã OPM chưa mặc nhiên là ERD OLTP gốc. Không đánh dấu R01 giải quyết khi chưa có phản hồi thầy hoặc quyết định phạm vi được xác nhận.",
            "formula": null,
            "formulaAttributes": null
          },
          "B29": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "C29": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "D29": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "E29": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "F29": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "G29": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "H29": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "I29": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "J29": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "K29": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "L29": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "M29": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "N29": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          }
        }
      },
      {
        "row": 30,
        "cells": {
          "A30": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "B30": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "C30": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "D30": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "E30": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "F30": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "G30": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "H30": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "I30": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "J30": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "K30": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "L30": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "M30": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "N30": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          }
        }
      }
    ],
    "Cai_dat": [
      {
        "row": 1,
        "cells": {
          "A1": {
            "value": "CẤU HÌNH THEO DÕI TIẾN ĐỘ",
            "formula": null,
            "formulaAttributes": null
          },
          "B1": {
            "value": "CẤU HÌNH THEO DÕI TIẾN ĐỘ",
            "formula": null,
            "formulaAttributes": null
          },
          "C1": {
            "value": "CẤU HÌNH THEO DÕI TIẾN ĐỘ",
            "formula": null,
            "formulaAttributes": null
          },
          "D1": {
            "value": "CẤU HÌNH THEO DÕI TIẾN ĐỘ",
            "formula": null,
            "formulaAttributes": null
          },
          "E1": {
            "value": "CẤU HÌNH THEO DÕI TIẾN ĐỘ",
            "formula": null,
            "formulaAttributes": null
          },
          "F1": {
            "value": "CẤU HÌNH THEO DÕI TIẾN ĐỘ",
            "formula": null,
            "formulaAttributes": null
          },
          "G1": {
            "value": "CẤU HÌNH THEO DÕI TIẾN ĐỘ",
            "formula": null,
            "formulaAttributes": null
          },
          "H1": {
            "value": "CẤU HÌNH THEO DÕI TIẾN ĐỘ",
            "formula": null,
            "formulaAttributes": null
          }
        }
      },
      {
        "row": 2,
        "cells": {
          "A2": {
            "value": "CẤU HÌNH THEO DÕI TIẾN ĐỘ",
            "formula": null,
            "formulaAttributes": null
          },
          "B2": {
            "value": "CẤU HÌNH THEO DÕI TIẾN ĐỘ",
            "formula": null,
            "formulaAttributes": null
          },
          "C2": {
            "value": "CẤU HÌNH THEO DÕI TIẾN ĐỘ",
            "formula": null,
            "formulaAttributes": null
          },
          "D2": {
            "value": "CẤU HÌNH THEO DÕI TIẾN ĐỘ",
            "formula": null,
            "formulaAttributes": null
          },
          "E2": {
            "value": "CẤU HÌNH THEO DÕI TIẾN ĐỘ",
            "formula": null,
            "formulaAttributes": null
          },
          "F2": {
            "value": "CẤU HÌNH THEO DÕI TIẾN ĐỘ",
            "formula": null,
            "formulaAttributes": null
          },
          "G2": {
            "value": "CẤU HÌNH THEO DÕI TIẾN ĐỘ",
            "formula": null,
            "formulaAttributes": null
          },
          "H2": {
            "value": "CẤU HÌNH THEO DÕI TIẾN ĐỘ",
            "formula": null,
            "formulaAttributes": null
          }
        }
      },
      {
        "row": 3,
        "cells": {
          "A3": {
            "value": "Chỉ chỉnh ô xanh nhạt. Các ngày hạn thực tế tự tính khi nhập ngày bắt đầu dự án.",
            "formula": null,
            "formulaAttributes": null
          },
          "B3": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "C3": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "D3": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "E3": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "F3": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "G3": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "H3": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          }
        }
      },
      {
        "row": 5,
        "cells": {
          "A5": {
            "value": "Ngày bắt đầu dự án",
            "formula": null,
            "formulaAttributes": null
          },
          "B5": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          }
        }
      },
      {
        "row": 6,
        "cells": {
          "A6": {
            "value": "Ngày kiểm tra hiện tại",
            "formula": null,
            "formulaAttributes": null
          },
          "B6": {
            "value": 46355,
            "formula": "TODAY()",
            "formulaAttributes": {
              "ca": "1"
            }
          }
        }
      },
      {
        "row": 7,
        "cells": {
          "A7": {
            "value": "Thời lượng dự án (ngày theo kế hoạch)",
            "formula": null,
            "formulaAttributes": null
          },
          "B7": {
            "value": 39,
            "formula": null,
            "formulaAttributes": null
          }
        }
      },
      {
        "row": 8,
        "cells": {
          "A8": {
            "value": "Quy tắc ngày",
            "formula": null,
            "formulaAttributes": null
          },
          "B8": {
            "value": "Ngày 1 = ngày bắt đầu; ngày 39 = ngày kết thúc dự kiến",
            "formula": null,
            "formulaAttributes": null
          }
        }
      },
      {
        "row": 9,
        "cells": {
          "A9": {
            "value": "Ngày hạn chưa ghi rõ",
            "formula": null,
            "formulaAttributes": null
          },
          "B9": {
            "value": "Mặc định: cuối tuần/chặng tương ứng; có thể đổi trên từng task",
            "formula": null,
            "formulaAttributes": null
          }
        }
      },
      {
        "row": 10,
        "cells": {
          "A10": {
            "value": "Nguồn phân công",
            "formula": null,
            "formulaAttributes": null
          },
          "B10": {
            "value": "Phan_cong_DW_BI_Nhom13_5_5_tuan_V3.md",
            "formula": null,
            "formulaAttributes": null
          }
        }
      },
      {
        "row": 11,
        "cells": {
          "A11": {
            "value": "TV1",
            "formula": null,
            "formulaAttributes": null
          },
          "B11": {
            "value": "Trưởng nhóm — cập nhật tên",
            "formula": null,
            "formulaAttributes": null
          }
        }
      },
      {
        "row": 12,
        "cells": {
          "A12": {
            "value": "TV2",
            "formula": null,
            "formulaAttributes": null
          },
          "B12": {
            "value": "Cập nhật tên",
            "formula": null,
            "formulaAttributes": null
          }
        }
      },
      {
        "row": 13,
        "cells": {
          "A13": {
            "value": "TV3",
            "formula": null,
            "formulaAttributes": null
          },
          "B13": {
            "value": "Cập nhật tên",
            "formula": null,
            "formulaAttributes": null
          }
        }
      },
      {
        "row": 14,
        "cells": {
          "A14": {
            "value": "TV4",
            "formula": null,
            "formulaAttributes": null
          },
          "B14": {
            "value": "Cập nhật tên",
            "formula": null,
            "formulaAttributes": null
          }
        }
      },
      {
        "row": 15,
        "cells": {
          "A15": {
            "value": "TV5",
            "formula": null,
            "formulaAttributes": null
          },
          "B15": {
            "value": "Cập nhật tên",
            "formula": null,
            "formulaAttributes": null
          }
        }
      },
      {
        "row": 16,
        "cells": {
          "A16": {
            "value": "Phạm vi dữ liệu",
            "formula": null,
            "formulaAttributes": null
          },
          "B16": {
            "value": "12 Parquet OPM/EHRI (03–06/2025); 9.181.290 bản ghi qua các kỳ",
            "formula": null,
            "formulaAttributes": null
          }
        }
      },
      {
        "row": 18,
        "cells": {
          "A18": {
            "value": "Cách dùng: 1) Nhập B5; 2) điền tên TV1–TV5; 3) lọc sheet 92_nhiem_vu theo TV/tuần; 4) cập nhật status, % làm, đường dẫn và review; 5) xem Tong_quan.",
            "formula": null,
            "formulaAttributes": null
          },
          "B18": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "C18": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "D18": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "E18": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "F18": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "G18": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "H18": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          }
        }
      },
      {
        "row": 20,
        "cells": {
          "A20": {
            "value": "DONE chỉ được tính hoàn thành nghiệm thu khi có PASS, người xác nhận, link sản phẩm và link minh chứng. Điều kiện này là quy ước theo dõi của nhóm.",
            "formula": null,
            "formulaAttributes": null
          },
          "B20": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "C20": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "D20": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "E20": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "F20": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "G20": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          },
          "H20": {
            "value": null,
            "formula": null,
            "formulaAttributes": null
          }
        }
      },
      {
        "row": 22,
        "cells": {
          "A22": {
            "value": "Trạng thái",
            "formula": null,
            "formulaAttributes": null
          },
          "B22": {
            "value": "Ý nghĩa",
            "formula": null,
            "formulaAttributes": null
          }
        }
      },
      {
        "row": 23,
        "cells": {
          "A23": {
            "value": "TODO",
            "formula": null,
            "formulaAttributes": null
          },
          "B23": {
            "value": "Chưa bắt đầu",
            "formula": null,
            "formulaAttributes": null
          }
        }
      },
      {
        "row": 24,
        "cells": {
          "A24": {
            "value": "DOING",
            "formula": null,
            "formulaAttributes": null
          },
          "B24": {
            "value": "Đang thực hiện",
            "formula": null,
            "formulaAttributes": null
          }
        }
      },
      {
        "row": 25,
        "cells": {
          "A25": {
            "value": "REVIEW",
            "formula": null,
            "formulaAttributes": null
          },
          "B25": {
            "value": "Đã nộp, chờ duyệt",
            "formula": null,
            "formulaAttributes": null
          }
        }
      },
      {
        "row": 26,
        "cells": {
          "A26": {
            "value": "DONE",
            "formula": null,
            "formulaAttributes": null
          },
          "B26": {
            "value": "Chủ task xác nhận đã hoàn tất (dashboard chỉ đếm nếu review PASS)",
            "formula": null,
            "formulaAttributes": null
          }
        }
      },
      {
        "row": 27,
        "cells": {
          "A27": {
            "value": "BLOCKED",
            "formula": null,
            "formulaAttributes": null
          },
          "B27": {
            "value": "Bị chặn, cần nêu rõ nguyên nhân",
            "formula": null,
            "formulaAttributes": null
          }
        }
      },
      {
        "row": 28,
        "cells": {
          "A28": {
            "value": "Cách nghiệm thu",
            "formula": null,
            "formulaAttributes": null
          },
          "B28": {
            "value": "Chỉ đổi sang PASS sau khi chạy thử/đối chiếu và kiểm minh chứng",
            "formula": null,
            "formulaAttributes": null
          }
        }
      }
    ]
  },
  "method": {
    "self": "Trung bình tiến độ tự báo ở cột N của 3 task mỗi tuần (thang 0–100).",
    "accepted": "Số task đủ DONE + PASS + người xác nhận (R) + link sản phẩm (O) + link minh chứng (P), chia tổng số task. Đối chiếu cột S.",
    "scope": "Chỉ 9 nhiệm vụ TV5 sở hữu: L5-01 đến L5-09. Mỗi tuần có 3 nhiệm vụ, trọng số ngang nhau. Tổng 3 tuần không gồm task tuần 4–5,5.",
    "limitation": "L5-01/L5-02 đã nghiệm thu. L5-04/L5-05 có kiểm prototype/ERD và đang làm tiếp; chưa nghiệm thu full G2/G3, business FK, SQL-DAX, benchmark hoặc public.",
    "dates": "Tuần lấy từ cột C; không tự suy lịch từ ngày hiện tại. Cai_dat!B5 chưa có ngày khởi động. Hạn tuần 1–2 lấy từ ghi chú kế hoạch, tuần 3 giữ ngày tương đối.",
    "technical": "Đã kiểm chứng kỹ thuật: có review tách biệt và bằng chứng tái lập. Tỷ lệ tuần tính trên số task hiện làm, loại task hoãn; luôn hiển thị số task hoãn và tỷ lệ trên kế hoạch gốc. Nghiệm thu tracker vẫn tách riêng."
  },
  "sources": [
    {
      "id": "formal-acceptance",
      "title": "TV1 nghiệm thu L5-01/L5-02 · PASS",
      "path": "evidence/TV5_week1/TV1_acceptance_20261129.md",
      "meaning": "TV1 trực tiếp xác nhận hai việc tuần 1 đã đạt ngày 29/11/2026. Tracker ghi DONE/PASS; công bố vẫn hoãn.",
      "text": "# TV1 xác nhận nghiệm thu L5-01 và L5-02\n\n**Ngày ghi nhận: 29/11/2026. Người xác nhận: TV1 — trưởng nhóm, tự xác nhận vai trò trong tin nhắn trực tiếp.**\n\nNguồn xác nhận là tin nhắn của người dùng trong cuộc hội thoại Codex:\n\n> Tôi là TV1, xác nhận hai việc tuần 1 của TV5 đã đạt. Cập nhật tracker, biểu đồ và push các thay đổi lên repo luôn đi.\n\n| Task | Phạm vi được chấp nhận | Trạng thái | Review | Người xác nhận |\n|---|---|---|---|---|\n| L5-01 | Kế hoạch Q01–Q15, ma trận C01–C11 và sổ phát hiện của tuần 1 | DONE | PASS | TV1 |\n| L5-02 | Audit độc lập 12 file baseline và review trường cốt lõi trong Dictionary, có giới hạn miền mã lịch sử | DONE | PASS | TV1 |\n\nMinh chứng kỹ thuật: [review tách biệt](../../reports/TV5_week1_technical_review.md), [kết quả audit nguồn](run_20261129_week1_audit/summary.json), [kết quả tái kiểm](review_20261129/review.json). Dữ liệu xác nhận máy đọc: [JSON](TV1_acceptance_20261129.json).\n\nL5-03 vẫn hoãn, chưa kiểm link công khai. Những test DB/ETL, khóa nghiệp vụ, SQL–DAX, benchmark và công bố giữ nguyên phạm vi/trạng thái riêng. Xác nhận này không đồng nghĩa toàn bộ 15 test hoặc 11 tiêu chí môn học đã PASS.\n\nTheo ba task tuần 1 ban đầu: **2/3 = 66,7% đã nghiệm thu và 1 task hoãn**. Hai việc hiện làm của tuần 1 đã được nghiệm thu đủ. Trong chín task TV5 tuần 1–3, mức nghiệm thu là **2/9 = 22,2%**.\n",
      "sha256": "1977bb006c5c4c60ead09a22aec0bdb39fe2c131fc7b9849bf205b692302cef2"
    },
    {
      "id": "technical-review",
      "title": "Review kỹ thuật tuần 1 · PASS",
      "path": "reports/TV5_week1_technical_review.md",
      "meaning": "Codex tái kiểm 12 điều kiện và 6.848 phép đo; L5-01/L5-02 đạt phạm vi tuần 1.",
      "text": "# Kết quả kiểm chứng phần việc tuần 1 của TV5\n\n**Kết luận: L5-01 và L5-02 đạt phạm vi kiểm tra kỹ thuật của tuần 1. L5-03 hoãn, chưa kiểm công bố.**\n\nNgày kiểm: 29/11/2026. Người thực hiện: **Codex theo yêu cầu TV1**. Đây là kết quả review kỹ thuật của trợ lý; không ghi chữ ký cá nhân của TV1 hoặc TV5. TV1 đã xác nhận hai task qua [tin nhắn trực tiếp](../evidence/TV5_week1/TV1_acceptance_20261129.md); tracker chuyển DONE/PASS sau review kỹ thuật. Không cộng kết quả này thành nghiệm thu DB/ETL/Power BI hoặc toàn bộ tiêu chí môn học.\n\n## Đối chiếu từng đầu việc\n\n| Task | Điều phải có | Bằng chứng đã kiểm | Kết luận |\n|---|---|---|---|\n| L5-01 | Kế hoạch kiểm thử, ma trận nghiệm thu, cách ghi và xử lý lỗi | Đủ Q01–Q15, C01–C11, owner/reviewer, đầu vào, thao tác, expected/actual, status, evidence; sổ phát hiện có người xử lý, hạn, cách tái hiện và retest | PASS phạm vi sản phẩm kế hoạch tuần 1. Các kịch bản chưa thực thi vẫn NOT_RUN/PARTIAL |\n| L5-02 | Kiểm độc lập inventory, số đếm, checksum/version và nghĩa trường cốt lõi | Chạy lại scanner trong workspace tách biệt; đủ 12 Parquet, 9.181.290 dòng, 301.504.795 byte, 804 file-field, 64 mục Dictionary; 6.848 phép đo trùng kết quả đã nộp, 0 FAIL | PASS phạm vi audit nguồn và định nghĩa tuần 1. Miền mã lịch sử và PK/FK nghiệp vụ chưa được nghiệm thu |\n| L5-03 | Kiểm công bố phối hợp TV4 | Có hồ sơ hoãn và checklist PUB-01…06 để dùng khi công bố | DEFERRED_NOT_TESTED; không tính PASS và không chặn hai gói tuần 1 hiện làm |\n\n## Những số đã tái kiểm\n\n- Employment tháng 03: **2.289.192**; tháng 04: **2.271.969**; thay đổi **−17.223 người**.\n- Accessions tháng 04: **7.153**; Separations: **24.088**; chênh lượt hành động **−16.935**.\n- Có **593** lượt hành động lệch tháng hiệu lực với tháng trong tên file: 269 Accessions và 324 Separations.\n- 9.181.290 là tổng bản ghi của ba họ qua bốn kỳ, không phải số người duy nhất.\n\n## Phương pháp và giới hạn\n\nĐã đọc mã audit và đối chiếu ý nghĩa các trường cốt lõi với định nghĩa OPM lưu trong hồ sơ. Mã audit được sao chép cùng các đầu vào đối chiếu vào thư mục tạm riêng, quét lại 12 raw gốc ở chế độ đọc, rồi so từng `test_id/scope/expected/actual/status/tolerance` với lượt đã nộp. Không sửa raw, tài liệu nguồn hoặc kết quả chạy gốc của TV5.\n\n12 điều kiện review đều PASS. Phép đo 6.848 PASS là các so sánh nguồn, không phải 6.848 kịch bản toàn hệ thống. 61 mục Dictionary dùng định nghĩa raw; 3 mục `report_month` là trường dẫn xuất. Miền mã đúng kỳ vẫn PARTIAL; `grade` đơn lẻ không trở thành khóa toàn cục.\n\nChưa chạy DB/ETL, benchmark, SQL–DAX hoặc link public trong lượt review này. Những phần đó không được cộng vào tiến độ tuần 2–3. Lượt review kỹ thuật ban đầu được thực hiện trên hồ sơ cục bộ. Xác nhận TV1 được bổ sung sau review theo liên kết ở trên.\n\n## Cách đọc biểu đồ đã cập nhật\n\n- **Đã kiểm chứng kỹ thuật tuần 1: 2/2 việc hiện làm = 100%.** Một task công bố được hiển thị riêng là hoãn.\n- **Trên ba task tuần 1 ban đầu: 2/3 = 66,7%.** Không xóa task hoãn khỏi tracker gốc.\n- **Trong chín task tuần 1–3: 2/9 = 22,2% đã kiểm chứng kỹ thuật.** Tuần 2 và 3 chưa được cộng.\n- **Nghiệm thu chính thức trong tracker: 2/9.** L5-01/L5-02 đã DONE/PASS, người xác nhận TV1 ngày 29/11/2026. Biểu đồ cho phép xem riêng chỉ số này.\n\n## Bằng chứng review\n\n- [Kết quả máy đọc và 12 điều kiện review](../evidence/TV5_week1/review_20261129/review.json).\n- [Chương trình tái kiểm tách biệt](../evidence/TV5_week1/review_20261129/review.py).\n- [Summary lượt chạy lại](../evidence/TV5_week1/review_20261129/replay/summary.json).\n- [6.848 so sánh lượt chạy lại](../evidence/TV5_week1/review_20261129/replay/checks.csv).\n- [Hash đầu vào và bằng chứng gốc trước/sau](../evidence/TV5_week1/review_20261129/protected_hashes.json).\n\n## Việc TV5 làm tiếp\n\nChuyển sang L5-04/L5-05: chạy môi trường QA riêng, kiểm pipeline và từng quan hệ nguồn; sau đó L5-06 đối soát MVP cùng filter với TV4. Khi tới L5-07/L5-08/L5-09, kiểm đủ 12 file, rerun và SQL–DAX. Giữ nguyên phát hiện miền mã lịch sử để TV2 bổ sung căn cứ.\n",
      "sha256": "4932cdafa3ce4e9b5a8a3b20fe0fe201e0b52265ecf111ddb7991390640a4e1d"
    },
    {
      "id": "review",
      "title": "Review PASS ngoài nhiệm vụ chính",
      "path": "evidence/TV5_week1/L1-03_review.md",
      "meaning": "TV5 (Minh Châu) review PASS L1-03 của TV1. Đây là việc hỗ trợ, không cộng vào 9 task L5-01…09.",
      "sha256": "038402d832fcf6657439e07300b6659d5ea807c7b59d61c8f610fd43b1ed971d",
      "text": "# Ghi nhận review L1-03 của TV5\n\n- Reviewer: **TV5 (Minh Châu)**.\n- Kết quả: **PASS để TV2 dùng bản đối chiếu yêu cầu môn học làm đầu vào**; còn việc theo dõi bằng chứng.\n- Nguồn ghi nhận: `TV5.docx` do TV1 cung cấp ngày 23/11/2026. File không ghi ngày review. SHA-256 của file nguồn: `94b9a71af0955a8b3246fa716ac3cd7aed21dbd1894f4cb56833561cd976450b`.\n- Tài liệu được review: [Đối chiếu yêu cầu môn học](../../docs/00_course_requirements.md); nguồn đối chiếu `Hướng dẫn môn học - DW & BI 20252.xlsx`, sheet **Hướng dẫn bài tập nhóm**.\n\nTV5 xác nhận bản đối chiếu bao quát các hạng mục chính của tài liệu giảng viên và phân biệt chúng với quyết định riêng của nhóm (3 Fact, 2 Mart, 3 dashboard, PostgreSQL/Python và lịch 39 ngày).\n\nHai góp ý đã được đưa vào tài liệu: thống kê số lượng dashboard theo loại và định dạng có điều kiện (I47); ghi rõ báo cáo cá nhân tính điểm giữa kỳ và báo cáo nhóm tính điểm cuối kỳ (B61–B62).\n\nKhi review, TV5 đề nghị theo dõi cách hiểu “100M”, thông báo học kỳ hiện hành, hạn nộp chính thức và ảnh/tin nhắn gốc thầy đồng ý phương án ERD. Sau review, [TV1 ghi nhận giảng viên đã xác nhận “100M” là 100 MB](../TV1_week1/100MB_confirmation.md). Phạm vi đã PASS được đóng tại [issue #3](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/3); các việc hành chính và minh chứng còn tồn tiếp tục theo dõi ở [#1](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/1) và [#2](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/2); việc công bố Power BI tại [#12](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/12). Review này không xác nhận thay các việc QA khác của TV5.\n"
    },
    {
      "id": "board",
      "title": "Task board và quy tắc nghiệm thu",
      "path": "docs/00_task_board.md",
      "meaning": "L5-01/L5-02 đã được TV1 nghiệm thu DONE/PASS ngày 29/11/2026. L5-03 hoãn; các việc tuần 2–3 giữ trạng thái riêng.",
      "sha256": "5b32e9842e4e08fcf444fc33cab411765b5a0493eaf5f9720db265fda998e11b",
      "text": "# Bảng công việc và bàn giao Nhóm 13\n\n**Bản hiện hành sau đồng bộ nghiệm thu tuần 2 ngày 30/11/2026.** [Kết luận và bằng chứng tuần 2](../reports/Week2_acceptance_20261130.md). [Phạm vi và quyết định](00_scope_decisions.md), [biên bản L1-01](../reports/L1_01_review_20261130.md). Lịch sử trước đó giữ nguyên nội dung tại [bản lưu board](history/00_task_board_before_L1_01_20261130.md), không dùng trạng thái cũ làm tiến độ hiện tại.\n\n## 1. Tuần 1 đã được chốt đến đâu?\n\n| Thành viên | Task tuần 1 đã nhận | Kết quả | Bằng chứng chính |\n|---|---|---|---|\n| TV1 | L1-01…L1-06 | 6 DONE | [Review phạm vi/board](../reports/L1_01_review_20261130.md), #2–#6 và các sản phẩm TV1 được dẫn trong phạm vi |\n| TV2 | L2-01…L2-05 | 5 DONE | [Review nguồn tuần 1](../reports/TV5_upstream_week1_review.md), [bổ sung Duty Stations](../reports/PR_60_61_62_review_20261129.md) |\n| TV3 | L3-01…L3-04 | 4 DONE | [Chốt review tuần 1](../reports/TV5_status_review_20261129.md); không suy ra full G2/G3 đã nghiệm thu |\n| TV4 | L4-01…L4-03 | 3 DONE | [Review thiết kế/khả thi/bus matrix](../reports/TV4_week1_review_20261130.md); #12/#31/#32 đã đóng |\n| TV5 | L5-01…L5-02 | 2 DONE | [TV1 nghiệm thu](../evidence/TV5_week1/TV1_acceptance_20261129.md) |\n| TV5 | L5-03 | TODO lưu trong template, **HOÃN** | [#36](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/36); chưa kiểm/PASS public |\n\n**20/21 task tuần 1 DONE (95,2%)**; 20 task hiện thực hiện đã được nhận, 1 task public chủ động hoãn. Giữ mẫu số gốc 21, không đổi thành “21/21 hoàn thành”. L1-01 nhận phạm vi/board; thông tin hành chính chưa xác minh vẫn mở tại #64.\n\n## 2. Toàn nhóm hiện tại\n\n| Thành viên | DONE | REVIEW | DOING | TODO |\n|---|---:|---:|---:|---:|\n| TV1 | 7 | 0 | 4 | 12 |\n| TV2 | 9 | 2 | 4 | 3 |\n| TV3 | 9 | 7 | 1 | 1 |\n| TV4 | 3 | 3 | 3 | 7 |\n| TV5 | 2 | 0 | 2 | 13 |\n| Tổng | **30** | **12** | **14** | **36** |\n\nTổng 92 task; **30/92 DONE (32,6%)** là tỷ lệ task đã nghiệm thu, không phải ước lượng khối lượng công sức. Trạng thái và công thức gốc trong [tracker](../Progress_Tracker_DW_BI_Nhom13_5_5_tuan.xlsx) là chuẩn; giữ N tự báo, J reviewer phân công và ID task. Google Sheets/website đang xuất bản chưa được ghi là đã đồng bộ nếu phiên chưa có kết nối.\n\nTuần 2: **10/22 DONE/PASS**. Mới nhận L1-08, L2-06/L2-08/L2-09/L2-10 và L3-05–L3-09. [Đối chiếu issue với ID tracker](00_issue_tracker_crosswalk.csv) phân biệt task đơn với issue gộp. #18 và #29 còn xác nhận nhận bàn giao; #33 còn sửa sơ đồ logic và bàn giao PBIX để kiểm. Không tự nghiệm thu L5-04/L5-05/L5-06.\n\n![Task đã nghiệm thu theo thành viên](../diagrams/00_progress_20261130.svg)\n\n## 3. Luồng đang có và bàn giao tiếp\n\n| Luồng | Đã có | Việc tiếp theo / người nhận |\n|---|---|---|\n| TV1 đặt câu hỏi | Phạm vi, KPI v1, mapping nghiệp vụ, năm vai trò và lịch 39 ngày tương đối | Giữ quyết định nhất quán; nhận thông báo học kỳ/hạn nộp tại #64; không tự điền ngày |\n| TV2 hiểu nguồn | 12 file, dictionary, ERD/taxonomy, audit; bản lưu tham chiếu đã bổ sung | Hỗ trợ TV3/TV4/TV5 về mã, kỳ đo, nhóm thiếu/REDACTED; miền mã lịch sử còn PARTIAL không tự VERIFIED |\n| TV3 xử lý và lưu trữ | Pipeline đủ 12 file/3 Fact/4 Mart; dump/schema/runbook và số SQL | Hỗ trợ [#52](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/52), [#54](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/54), [#55](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/55), [#56](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/56); độc lập QA và Windows end-to-end chưa xong |\n| TV4 trình bày | Thiết kế D1–D3/bus matrix nháp đã nhận; có MVP/ảnh Windows; đầu vào category đã nhận | L4-04 [#63](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/63) DOING; hoàn thiện D1–D3 và bảng SQL–DAX; PR48 vẫn review riêng |\n| TV5 kiểm từ đầu | Test plan/audit nguồn DONE; kiểm prototype/ERD một phần | Tiếp tục [#37](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/37), [#38](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/38), [#39](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/39), benchmark và nghiệm thu đúng scope; public chưa làm |\n\nKhông coi “đã có code/log” là nghiệm thu độc lập mọi tầng. QA trả lỗi về đúng TV2/TV3/TV4 kèm version, kỳ, filter, expected/actual và bằng chứng. Reviewer phản hồi trong 24 giờ sau khi nhận đủ sản phẩm.\n\n## 4. Những việc được giữ mở có chủ đích\n\n| Việc | Owner | Trạng thái và điều kiện chốt |\n|---|---|---|\n| Thông báo học kỳ, hạn/kênh nộp, lịch trình bày và khởi động thực tế | TV1, TV5 review đối chiếu | [#64](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/64) TODO/NEED_CONFIRMATION; giá trị phải có nguồn và ngày nhận. Chuyển từ #1/#3, **chưa hoàn thành** |\n| Catalog/SCD/chiều chưa kiểm L4-04 | TV4 phối hợp TV2/TV3 | #63 DOING; tách khỏi #32, không mất việc khi đóng phần tuần 1 |\n| DAX K10, đối soát SQL–DAX, benchmark độc lập, Windows replay đầy đủ | TV3/TV4/TV5 | #52/#54–#56/#37–#39 vẫn theo điều kiện nhận riêng |\n| Công bố công khai | TV4 làm, TV5 kiểm, TV1 chốt | **Hoãn đến khi dự án hoàn thiện**, #36 mở; không phải public đã PASS hoặc được thầy miễn |\n| Tự phát hiện/nạp kỳ mới | TV2/TV3/TV4/TV5, TV1 chốt | P1 đã chọn nhưng chưa triển khai tự phát hiện từ nguồn; không gọi tải inventory baseline là chức năng này |\n\n## 5. Cách tính hoàn thành và lịch\n\nDONE phải có sản phẩm, bằng chứng, Q=PASS và người xác nhận đúng phạm vi; mức tự báo 100% không tự tạo nghiệm thu. Giữ nguyên 39 ngày, TV1–TV5 và baseline 12 file. [Phạm vi](00_scope_decisions.md#6-lộ-trình-39-ngày-và-khung-trình-bày-dự-kiến) có khung tập trình bày 40 phút, chưa đặt ngày lịch.\n\nKhông tự chốt toàn bộ G1/G2/G3 hoặc C01–C11 từ số task DONE. Ngưỡng 100 MB và chấp thuận ERD đã có xác nhận TV1, không hỏi lại khi phương án không đổi. Nguồn 20252 chỉ là bộ tham khảo đã review; việc áp dụng thông báo học kỳ hiện hành nằm ở #64.\n\n<a id=\"issue-tuần-2--đường-tới-g2-tạo-18112026\"></a>\n\n## 6. Tra cứu lịch sử và ID\n\n[Board trước lần review L1-01](history/00_task_board_before_L1_01_20261130.md) giữ các giao việc/mốc lịch cũ để truy vết. [Kế hoạch G2](../Ke_hoach_thuc_thi_TV2_TV3_phoi_hop_TV4_TV5_Nhom13.md), [đối chiếu ID](00_task_id_crosswalk.csv) và [nhật ký thứ tự việc từ 18/11](00_next_steps_by_member.md) dùng làm tài liệu lịch sử; trạng thái hiện tại lấy từ tracker và các issue có kết luận mới nhất.\n"
    },
    {
      "id": "next",
      "title": "Phần việc tiếp theo của TV5",
      "path": "docs/00_next_steps_by_member.md",
      "meaning": "Định nghĩa test plan, review nguồn, replay, PK/FK và đối soát MVP.",
      "sha256": "e594cd5ca4aba3f355669146d106041eb7b312e2c2b45be75d8820592c8e9733",
      "text": "# Lịch sử thứ tự giao việc G2 từ 18/11/2026\n\n**Lưu ý 30/11/2026:** đây là nhật ký kế hoạch cũ, không phải trạng thái hoặc hạn nộp hiện tại. Xem [board hiện hành](00_task_board.md) và tracker. T0=18/11 bên dưới chỉ là mốc giao gói việc, không tự thành ngày khởi động dự án. Thông báo/lịch chính thức chưa xác minh theo #64. Public vẫn hoãn đến khi dự án hoàn thiện; không dùng dòng “không có link → FAIL” trong lịch sử để chặn tuần 1.\n\n**Căn cứ:** [Kế hoạch thực thi TV2/TV3 phối hợp TV4/TV5](../Ke_hoach_thuc_thi_TV2_TV3_phoi_hop_TV4_TV5_Nhom13.md). Tiêu chuẩn PASS chi tiết của từng task nằm trong kế hoạch; file này chỉ nói **làm gì trước, làm gì sau, giao cho ai, hạn nào**.\n**T0 = 18/11/2026** (ngày kế hoạch lên `main`): T+24h = **19/11**, T+48h = **20/11**, T+72h = **21/11**, T+5 ngày = **23/11**, T+7 ngày (chốt G2) = **25/11**. TV1 sửa nếu ngày giao thực tế khác.\n\n## Trạng thái ngày 18/11/2026\n\n| Thành viên | Đã có trên `main` | Trạng thái | Chưa được tính |\n|---|---|---|---|\n| TV2 | Profiling v1 12 Parquet (PR #13) | REVIEW — TV1 đo lại khớp số liệu | Inventory đúng định dạng + SHA-256, codebook, Dictionary, ERD, audit, mapping, EDA |\n| TV3 | 7 schema, loader prototype, Accessions 202504 đủ + 50.000 dòng Employment (PR #14) | L3-01/02/03 REVIEW, L3-04 BLOCKED | Separations, ODS/`source_file`, pipeline 3 họ, DW, Mart |\n| TV4 | — (nhánh `tv4/week1` rỗng, issue #12 mở) | TODO | Publish test, specs, bus matrix, PBIX |\n| TV5 | — | TODO | Test plan, mọi review độc lập |\n\nKhông ai được ghi DONE cho tới khi có reviewer + PASS. TV1 đã đối chiếu số liệu ([evidence/TV1_week2](../evidence/TV1_week2/README.md)) nhưng đó **không phải** review của TV5.\n\n## Chuỗi phụ thuộc chính (đường găng G2)\n\n```mermaid\nflowchart LR\n  A[TV2 L2-01 Inventory + SHA-256<br/>19/11] --> B[TV3 L3-02 Separations<br/>L3-05 DDL source_file/ODS<br/>20/11]\n  C[TV2 L2-03 Dictionary cốt lõi<br/>20/11] --> D[TV2 L2-04 ERD v0 + L2-06 audit<br/>21/11]\n  D --> E[TV2 L2-08 mapping + ERD v1<br/>23/11]\n  F[TV4 L4-03/04 bus matrix + Dim catalog<br/>21/11] --> G[TV3 L3-07 DW DDL<br/>23/11]\n  E --> G\n  B --> H[TV3 L3-06 J00/J01 3 họ<br/>21/11]\n  H --> G\n  G --> I[TV3 L3-08 MVP 202504 → Fact → Mart<br/>24/11]\n  I --> J[TV4 L4-05/06 KPI K01 Power BI<br/>25/11]\n  J --> K[TV5 L5-06 đối soát KPI<br/>25/11]\n```\n\nMỗi task có issue GitHub riêng (bảng trong [task board](00_task_board.md#issue-tuần-2--đường-tới-g2-tạo-18112026)); cập nhật tiến độ và link commit ngay trong issue. Ai chậm ở ô nào thì báo ngay trong ngày: `task_id` + thiếu gì + ai cấp + cần trước ngày nào.\n\n---\n\n## TV2 — Data Analyst / Source / ERD / EDA\n\n**Bắt đầu:**\n```bash\ngit switch main && git pull && git switch -c tv2/g2-source-model\n```\nKhông commit tiếp lên `tv2-data-profiling-v1` (đã merge). Không sửa báo cáo profiling v1; chỉ làm phần chưa có.\n\n| # | Hạn | Task | Làm cụ thể | Giao cho |\n|---|---|---|---|---|\n| 1 | 19/11 | **L2-01 Inventory** | Chuyển sheet *Source Inventory* trong `TV2_Source_Inventory.xlsx` thành `docs/03_source_inventory.csv`, **12 dòng**, đủ cột `family, report_month, version, filename, size_bytes, row_count, column_count, schema_hash, sha256, source_url, cách lấy`. Tính SHA-256 trên bản của TV2, so với [`baseline_crosscheck.csv`](../evidence/TV1_week2/baseline_crosscheck.csv); khác file nào ghi rõ. Tạo `data/manifest/sha256.txt` (dạng `sha256  filename`). | TV3 (để kiểm checksum trước khi nạp), TV5 |\n| 2 | 19–20/11 | **L2-02 Tài liệu chuẩn OPM** | Chỉ tìm codebook cho Agency, Agency Subelement, Occupational Group/Series, Duty Station, Pay Plan, loại hành động Accessions/Separations. Mỗi mục: link chính thức, tên tài liệu, ngày truy cập, kỳ áp dụng, `FOUND/NEED_VERIFY/NOT_FOUND`. → `data/reference/README.md`, `data/reference/reference_manifest.csv`. | TV3, TV4 |\n| 3 | 20/11 | **L2-03 Dictionary cốt lõi** | Lấy sheet *Data Dictionary* + `column_quality_aggregated.csv` làm nền; chỉ các trường KPI/FK (danh sách trong kế hoạch mục 3). Thêm cột `real_example, source_reference, missing_pct, redacted_pct, target_candidate, verified_status, reviewer`. Tỷ lệ tính trên số dòng của **đúng dataset**; REDACTED tách khỏi NULL/empty. → `docs/03_data_dictionary.csv`. | TV3, TV4 |\n| 4 | 20/11 | **Bàn giao tức thời** | Mở PR (hoặc comment issue #7/#9) kèm commit SHA, ghi rõ phần chưa kiểm. **Không đợi xong EDA.** | TV3, TV5 |\n| 5 | 21/11 | **L2-04 ERD v0** | `source_file` + 3 bảng `ods_*_record` + chỉ các `ref_*` có căn cứ. PK `file_id`, `(file_id, source_row_ordinal)`. FK chưa kiểm vẽ nét đứt / nhãn `PARTIAL`. Ghi grain từng bảng. **Không có employee_id.** → `diagrams/04_relational_source_erd.drawio` + PNG/SVG. | TV3 (L3-04 đang chờ), TV5 |\n| 6 | 21/11 | **L2-06 Audit quan hệ** | Quét **toàn bộ 4 kỳ**, dùng `COUNT(DISTINCT)` chính xác (không dùng `distinct_approx`, không chỉ top 10): agency, subelement, series, group, duty station, pay plan, pay plan+grade. Đếm orphan, duplicate ref key, code→label nhiều nhãn, NULL/empty/REDACTED. → `docs/04_relationship_audit.csv` + `sql/tests/04_fk_audit.sql` (hoặc script DuckDB chạy lại được). | TV3, TV4, TV5 |\n| 7 | 22/11 | **L2-07 Codebook có provenance** | `VERIFIED` chỉ khi có codebook đúng kỳ **và** kiểm trên dữ liệu. Mã lấy từ Parquet ghi là *derived lookup*. → `data/reference/verified_codebook_manifest.csv`. | TV3 |\n| 8 | 23/11 | **L2-08 Mapping + ERD v1** | Mỗi trường dùng trong Fact/Dim một dòng (cột trong kế hoạch). Ghi rõ `report_month` lấy từ tên file/manifest, `effective_month` không ghi đè. → `docs/04_source_to_target_mapping.csv`. Gửi handoff chính thức: quan hệ nào `VERIFIED/PARTIAL/UNSUPPORTED`. | TV3 (DDL), TV4 (bus matrix), TV5 |\n| 9 | 23–25/11 | **L2-05 Taxonomy + source flow** | 5 nhánh; ví dụ dòng/cột thật có tên file và tháng. → `docs/03_taxonomy.md`, `diagrams/03_opm_source_flow.drawio`. | TV1, TV5 |\n| 10 | 24–25/11 | **L2-11/12/13 Quy tắc chất lượng → ETL** | Quy tắc cho `count`, missing/REDACTED, Unknown, 593 event lệch kỳ; bảng trước–sau có `affected_rows`; không xóa 593 dòng. → `reports/07_source_quality_to_etl_rules.csv`. | TV3 (J02), TV5 |\n| 11 | sau G2 nếu thiếu thời gian | **L2-09/L2-10 EDA** | Pareto **toàn bộ** agency, ≥2 bảng chéo cùng snapshot, Chi-square + Cramér's V có `Oij/Eij`, MoM 03–06. → `notebooks/01_eda.ipynb`, `reports/05_*`. | TV1, TV5 |\n\n**Sửa trên sản phẩm cũ:** `README_Ban_Giao.md` và `data_quality.md` ghi đối chiếu bản **V2** → thêm một dòng nói chuẩn hiện hành là V3 + kế hoạch thực thi. Inventory xlsx thiếu `sha256`, `schema_hash`, `source_url` → bổ sung ở bước 1.\n\n---\n\n## TV3 — Data Engineer / PostgreSQL / ETL / DW\n\n**Bắt đầu:**\n```bash\ngit switch main && git pull && git switch -c tv3/g2-pipeline\n```\nPrototype hiện **thay toàn bảng khi chạy lại** — đó chưa phải idempotence. Employment mới có 50.000 dòng mẫu — **không dùng làm headcount**.\n\n| # | Hạn | Task | Làm cụ thể | Giao cho / chờ ai |\n|---|---|---|---|---|\n| 1 | 19/11 | **L3-01 chốt môi trường** | Hoàn thiện `docs/06_environment_setup.md` (môi trường thật đã dùng: macOS M3 + PostgreSQL 18.7), `requirements.txt`, `configs/.env.example`. Nhắn TV5 chạy lại. | TV5 |\n| 2 | 19–20/11 | **L3-03 phương án kết nối cho TV4** | Chọn 1 cách: dump/restore sang PostgreSQL trên Windows của TV4, hoặc DB host TV4 truy cập được. Ghi host/port/db/schema, lệnh `pg_dump`/`pg_restore`, chỉ chứa mẫu/Mart thử, không commit mật khẩu. | TV4 tự chạy `SELECT` và báo lại |\n| 3 | 20/11 | **L3-02 Separations 202504** | Nạp đủ **24.088** dòng `separations_202504_v5.parquet`, SHA-256 phải là `b34e3a68…c5c` (lấy từ manifest TV2 / [crosscheck TV1](../evidence/TV1_week2/baseline_crosscheck.csv)). Chạy lại không tăng dòng; thử sai checksum → FAIL, rollback. Cập nhật log + kết quả. | TV5 (L5-04) |\n| 4 | 20/11 | **L3-05 DDL Staging/ODS bản đầu** | `raw_meta.source_file`, 3 bảng record ODS, `audit.load_run`, `audit.dq_issue`; khóa `(file_id, source_row_ordinal)`; giữ filename, version, hash, `report_month`. → `sql/00_raw_ref_ods_ddl.sql`, chạy được từ DB sạch. | TV2 đối chiếu ERD, TV5 |\n| 5 | 21/11 | **L3-06 J00/J01 ba họ** | Entrypoint trong `etl/`: đọc manifest → kiểm SHA-256 → kiểm schema → batch `COPY` → log `run_id, rows, status, duration, error`. Nạp 202504 của cả 3 họ, **Employment nạp đủ 2.271.969 dòng**. Test sai checksum + thiếu file → FAIL có log, dữ liệu cũ nguyên vẹn. → `reports/07_load_log.csv`. | TV5 |\n| 6 | khi có ERD v0 (~21/11) | **L3-04 phản biện ERD** | Áp audit TV2 vào từng quan hệ trong `docs/TV3_week1_erd_review.md`; ghi trạng thái từng FK. Không đặt FK khi thiếu uniqueness/codebook. | TV2, TV5 |\n| 7 | 22/11 | **J02 chuẩn hóa giá trị** | Cast `count` có kiểm, giữ NULL/empty/REDACTED khác nhau, giữ `snapshot_yyyymm`/`report_month`/`effective_month`; không INNER JOIN ref làm mất dòng; giữ 593 event. → transform + `reports/07_before_after.csv`. | TV2 (quy tắc), TV5 |\n| 8 | 23/11 | **L3-07 DW DDL + Mart** | **Chờ bus matrix TV4 (21/11) và mapping TV2 (23/11).** Tối thiểu `dim_month`, `dim_agency` (trong phạm vi audit), dim category khi có căn cứ; **3 Fact theo 3 grain**; role-playing month cho report/effective. → `sql/03_dw_ddl.sql`, `sql/04_create_marts.sql`. | TV4 duyệt grain, TV5 kiểm PK/FK |\n| 9 | 24/11 | **L3-08 MVP end-to-end 202504** | Parquet → Staging/ODS → 3 Fact → ≥1 Mart cho K01 (hoặc K06/K07). Kiểm: Employment 2.271.969, Accessions 7.153, Separations 24.088. Bàn giao TV4/TV5: DB/dump, tên bảng/cột, row count, SQL tham chiếu KPI, cách restore. | TV4, TV5 |\n| 10 | 25/11 | **L3-09 sơ đồ** | `diagrams/06_architecture_components.drawio` (đã có v0 — cập nhật), `diagrams/06_etl_data_flow.drawio` (J00–J06), `diagrams/09_dw_physical_overall.drawio`; tên bảng khớp DDL. | TV5, TV1 |\n| — | sau G2 | L3-10…L3-13 | 12/12 file, Dim/Fact đầy đủ, ≥2 Mart, reconciliation + rerun 202505. | — |\n\n---\n\n## TV4 — OLAP / Power BI\n\n**Bắt đầu ngay, không chờ DW đầy đủ:**\n```bash\ngit fetch && git switch tv4/week1 && git merge origin/main\n```\n(nhánh `tv4/week1` đang rỗng; đưa nó lên ngang `main` rồi mới commit).\n\n| # | Hạn | Task | Làm cụ thể | Giao cho / chờ ai |\n|---|---|---|---|---|\n| 1 | 19/11 | **L4-01 thử Publish to web** (issue #12) | Report thử chỉ dùng **số tổng hợp thật** (ví dụ bảng 4 tháng × 3 họ ở README). Thử Publish to web; ghi loại tài khoản, workspace, URL hoặc ảnh lỗi. → `docs/10_publish_feasibility.md`, `evidence/TV4_week1/`. Chỉ publish vào workspace cá nhân **không** tính là công bố được. | TV5 mở ẩn danh (L5-03) |\n| 2 | 20/11 | **L3-03 phía TV4** | Nhận phương án kết nối từ TV3, tự chạy một `SELECT` vào bảng thử trên máy Windows; chụp màn hình hoặc ghi lỗi. | TV3 |\n| 3 | 20/11 | **L4-02 Wireframe D1/D2/D3** | Mỗi trang: persona, câu hỏi, KPI, kỳ thời gian, filter, chart, drill, tooltip, DAX dự kiến, SQL đối chiếu. Không cộng nhiều snapshot thành headcount. → `docs/10_dashboard_specs.md`. | TV1 duyệt |\n| 4 | 21/11 | **L4-03/04 Bus matrix + Dimension catalog v0** | Cột: `Fact, grain, Dim, natural_key, hierarchy, role_month, verified_status, unknown_rule, source_field`. Dim nào TV2 chưa audit thì ghi `PARTIAL`, không tự vẽ hierarchy. → `docs/09_bus_matrix.md`, `docs/08_dimension_catalog.csv`, `diagrams/08_dimension_groups.drawio`. | **TV3 cần trước khi viết DW DDL**; TV2 ký các Dim đã kiểm |\n| 5 | 23/11 | Duyệt grain/hierarchy DDL của TV3 | Đọc `sql/03_dw_ddl.sql`, xác nhận trên PR. | TV3 |\n| 6 | 25/11 | **L4-05/06 KPI MVP** | `.pbix` kết nối Mart PostgreSQL, measure K01 (headcount 202504 = 2.271.969) hoặc K06/K07, slicer tháng/cơ quan nếu Mart hỗ trợ. Chụp SQL và DAX cùng filter + model view. → `powerbi/MVP_G2.pbix`, `evidence/TV4_G2/`. | TV5 đối soát (L5-06) |\n\nKhông làm lúc này: chờ đủ 12 file; dựng cả 3 dashboard trước khi chốt grain; đẩy dữ liệu cấp bản ghi/REDACTED lên model public.\n\n---\n\n## TV5 — QA độc lập\n\n**Bắt đầu:**\n```bash\ngit switch main && git pull && git switch -c tv5/qa\n```\nKhông sửa sản phẩm của người khác để cho khớp; FAIL thì mở bug có `owner, severity, expected/actual, steps, deadline`.\n\n| # | Hạn | Task | Làm cụ thể | Đầu vào cần có |\n|---|---|---|---|---|\n| 1 | 19/11 | **L5-01 Test plan + issue log** | `tests/test_plan.md` (Q01–Q15 trong V3, mỗi test có owner và bước thao tác) và `reports/qa_issue_log.csv` (cột theo kế hoạch). | V3, kế hoạch thực thi |\n| 2 | 20/11 | **L5-02 Review profiling TV2** | Tự viết/chạy script đọc **trực tiếp Parquet** (ít nhất 1 file mỗi họ, tốt nhất cả 12): row count, SHA-256, `count`, 593 event lệch tháng, tỷ lệ REDACTED có đúng mẫu số. So với báo cáo TV2 **và** [crosscheck TV1](../evidence/TV1_week2/baseline_crosscheck.csv). → `reports/qa_tv2_profiling_review.md`. | PR #13 (đã trên `main`) |\n| 3 | 19–20/11 | **L3-01 replay môi trường** | Cài `requirements.txt`, chạy `sql/01_create_schemas.sql` trên máy TV5. | Runbook TV3 |\n| 4 | 20–21/11 | **L5-03 Kiểm Publish** | Mở link TV4 trong cửa sổ ẩn danh; kiểm không lộ dữ liệu bản ghi. Không có link → ghi FAIL + đề xuất. → `reports/qa_powerbi_publish.md`. | Kết quả L4-01 |\n| 5 | 21/11 | **L5-04 Replay prototype TV3** | Dựng schema, nạp lại Accessions 202504 + mẫu Employment, rồi Separations khi TV3 giao: checksum, row count, ordinal, mã có số 0 đầu, NULL/REDACTED, chạy lại không nhân dòng, sai checksum rollback. → `reports/qa_tv3_prototype_review.md`. | PR #14, L3-02 |\n| 6 | 21–23/11 | **L5-05 Review PK/FK** | Với từng quan hệ trong ERD/audit TV2: uniqueness, null, orphan, số dòng trước/sau JOIN → `VERIFIED/PARTIAL/UNSUPPORTED`. → `reports/qa_erd_fk_review.csv`. | ERD v0, `04_relationship_audit.csv` |\n| 7 | 23/11 | SQL test ODS/lookup | Test row count source = staging = ODS, không mất dòng khi lookup. | DDL + J01 của TV3 |\n| 8 | 25/11 | **L5-06 Đối soát KPI end-to-end** | 202504: Parquet → ODS → Fact → Mart → SQL → Power BI cùng filter. → `reports/07_reconciliation.csv`. Ký PASS/FAIL cho G2. | MVP TV3 + PBIX TV4 |\n\n---\n\n## TV1 — điều phối\n\n1. **19/11:** điền ngày bắt đầu/hạn vào Progress Tracker theo T0 ở trên; gán reviewer trên issue; mở issue cho L3/L4/L5 nếu nhóm muốn theo dõi trên GitHub.\n2. **20/11:** kiểm mỗi người đã có nhánh mới + PR nháp; phân loại REVIEW/BLOCKED.\n3. **21/11:** chốt FK nào được đặt, FK nào để PARTIAL (theo audit TV2 + review TV5).\n4. **23/11:** ghi quyết định grain/kỳ; duyệt bus matrix và DDL.\n5. **25/11:** quyết định đạt/chưa đạt G2 theo 8 tiêu chí ở mục 8 của kế hoạch; chỉ ghi DONE khi có reviewer + PASS.\n\nBáo cáo tiến độ: mỗi người cập nhật tracker + issue **≥ 2 lần/tuần**; việc P0 bị chặn báo ngay trong ngày.\n"
    },
    {
      "id": "publish",
      "title": "Quyết định hoãn công bố",
      "path": "reports/qa_powerbi_publish.md",
      "meaning": "Public sau khi hoàn tất toàn bộ; không là blocker tuần 1. Không suy quyền publish từ đuôi email.",
      "sha256": "b2d71d4e62e4ae39de578fee044a8aa70a91d50858f853214befc8837adaedd1",
      "text": "# TV5 — Ghi nhận phạm vi kiểm công bố Power BI\n\nNgày: **2026-11-29**. Task: **L5-03**, liên quan **Q13/L5-12**. Owner: TV5 phối hợp TV4. Reviewer chính thức: TV1.\n\n## Quyết định hiện hành\n\n**DEFERRED_BY_USER — chuyển công bố công khai đến sau khi nhóm hoàn tất toàn bộ sản phẩm.** Đây là quyết định trực tiếp của người dùng trong cuộc hội thoại ngày 29/11/2026: “hãy bỏ qua việc publish công khai của TV4 ... làm xong hết mới cần phải public”. Quyết định này ưu tiên hơn lịch kiểm publish tuần 1 trong kế hoạch cũ.\n\nVì vậy, không cần giải quyết quyền tenant hoặc URL public để đóng gói hồ sơ QA nguồn tuần 1. **Không ghi FAIL/BLOCKED cho tuần 1 và không ghi PASS cho công bố.** Yêu cầu môn học về công bố cuối kỳ vẫn giữ; đây là đổi thời điểm, không phải xin miễn công bố hoặc xác nhận giảng viên chấp thuận phương án thay thế.\n\n## Kết quả đã có và giới hạn\n\n| Nguồn | Điều có thể xác nhận | Điều chưa thể suy ra |\n|---|---|---|\n| Tài liệu/ảnh TV4 cũ | TV4 ghi từng gặp thông báo quản trị viên phải bật tạo mã nhúng | Không kết luận mọi tài khoản trường đều bị chặn; không xác nhận trạng thái tenant hiện tại |\n| Kiểm tài khoản trên Chrome trong hội thoại | Tài khoản đang đăng nhập chỉ thấy Support trong OneLake Govern Configurations, không có Tenant settings | Không đồng nghĩa tài khoản đó không được Publish to web; không phải test anonymous hoặc test tài khoản TV4 |\n| Hồ sơ tuần 1 TV5 lần này | Đã lưu quyết định hoãn và checklist phải chạy cuối dự án | Chưa tạo URL mới, chưa kiểm anonymous/export/model public thực tế |\n\nKhông tái dùng ảnh cũ làm bằng chứng chạy mới. Không gán chữ ký cá nhân hoặc gọi dashboard tiến độ riêng tư là Power BI public.\n\n## Kế hoạch khi sản phẩm hoàn tất\n\nThực hiện PUB-01…PUB-06 trong [publication_precheck.md](../tests/publication_precheck.md). TV4 chuẩn bị bản model aggregate và URL; TV5 kiểm độc lập anonymous/export; TV1 chốt nghiệm thu. Nếu lần thử sau vẫn bị chặn, khi đó mới ghi FAIL có ảnh/lệnh/thời gian thực và đề xuất admin hoặc phương án được giảng viên chấp thuận.\n\n**Trạng thái L5-03 hiện tại:** chưa thực hiện public test, hoãn theo người dùng; không phải việc còn thiếu phải xử lý trong gói tuần 1 này.\n"
    },
    {
      "id": "week1",
      "title": "Bàn giao tuần 1 của TV5",
      "path": "reports/TV5_week1_summary.md",
      "meaning": "L5-01/L5-02 đã được TV1 nghiệm thu DONE/PASS ngày 29/11/2026. L5-03 hoãn; các việc tuần 2–3 giữ trạng thái riêng.",
      "sha256": "8d0c092a5e80d7c598543c493bb67b4a752d29136dc36fa46c731a563f99e6e2",
      "text": "# Bàn giao tuần 1 — TV5\n\n**TV1 đã xác nhận L5-01 và L5-02 đạt DONE/PASS ngày 29/11/2026.** Nguồn: [tin nhắn xác nhận trực tiếp](../evidence/TV5_week1/TV1_acceptance_20261129.md). L5-03 giữ hoãn công bố.\n\n| Task | Sản phẩm và bằng chứng | Trạng thái | Người xác nhận |\n|---|---|---|---|\n| L5-01 | Test plan Q01–Q15, matrix C01–C11, sổ phát hiện có owner/bước/expected/actual/evidence | DONE / PASS | TV1 |\n| L5-02 | Audit 12 Parquet, 9.181.290 dòng; 6.848 phép đo khớp; review 64 mục Dictionary trong phạm vi tuần 1 | DONE / PASS | TV1 |\n| L5-03 | Hồ sơ hoãn và checklist công bố cuối dự án | DEFERRED_BY_USER, chưa test/PASS | Chưa nghiệm thu công bố |\n\n## Tài liệu chính\n\n- [Xác nhận nghiệm thu TV1](../evidence/TV5_week1/TV1_acceptance_20261129.md), [review kỹ thuật](TV5_week1_technical_review.md).\n- [Test plan](../tests/test_plan.md), [15 test cases](../tests/test_cases_q01_q15.csv), [ma trận tiêu chí](11_criteria_readiness.md), [sổ phát hiện](qa_issue_log.csv).\n- [Audit nguồn độc lập](qa_tv2_profiling_review.md), [inventory](03_inventory_crosscheck.csv), [review nghĩa trường](qa_dictionary_semantics_review.csv).\n- [Hồ sơ công bố hoãn](qa_powerbi_publish.md), [checklist công bố](../tests/publication_precheck.md), [evidence index](../evidence/TV5_week1/README.md).\n\n## Tiến độ sau xác nhận\n\nHai việc hiện làm của tuần 1 đã nghiệm thu đủ. Theo ba task gốc: **2/3 = 66,7% đã nghiệm thu và 1 hoãn**. Trong chín task tuần 1–3: **2/9 = 22,2%**. Tracker toàn bộ kế hoạch TV5 có 17 task, nên tổng quan toàn dự án hiển thị **2/17 = 11,8%** (định dạng ô hiện làm tròn 12%). Không đổi mẫu số hoặc tự tính task hoãn là PASS.\n\nNghiệm thu L5-02 chỉ bao gồm audit nguồn/định nghĩa tuần 1. Miền mã lịch sử vẫn PARTIAL; DB/ETL, PK/FK, SQL–DAX, benchmark và công bố chưa được nghiệm thu qua xác nhận này. Các kịch bản tương ứng giữ NOT_RUN/PARTIAL/DEFERRED.\n\n## Bước tiếp theo\n\nTV5 bắt đầu L5-04/L5-05: replay trên DB QA riêng và kiểm quan hệ nguồn. Tiếp theo L5-06 kiểm MVP cùng filter với TV4. TV2 nhận phát hiện QA-W1-002 để bổ sung căn cứ miền mã lịch sử.\n\n## Bổ sung sau review toàn bộ ngày 29/11/2026\n\n[Hồ sơ chốt mới](TV5_status_review_20261129.md) ghi 8/9 đầu việc TV2/TV3 đạt qua kiểm của TV5. L5-04/L5-05 đã kiểm một phần prototype/ERD nên chuyển DOING; chưa nghiệm thu full pipeline hoặc từng FK nghiệp vụ. Hai việc DONE và phần trăm nghiệm thu TV5 giữ nguyên.\n"
    },
    {
      "id": "plan",
      "title": "Test plan Q01–Q15",
      "path": "tests/test_plan.md",
      "meaning": "Đủ owner, expected/actual, script/steps, trạng thái và bằng chứng. Không tự PASS test chưa chạy.",
      "sha256": "f759bb28bfe24da230802c450e0b5d5fe8535b9ef637b9bd3c5284af4edceaee",
      "text": "# Kế hoạch kiểm thử TV5 — Q01 đến Q15\n\nNgày lập/cập nhật: **2026-11-29**, múi giờ Asia/Ho_Chi_Minh. Owner: **TV5**. Reviewer nghiệm thu hồ sơ: **TV1 đã xác nhận L5-01/L5-02 ngày 29/11/2026**, [nguồn xác nhận](../evidence/TV5_week1/TV1_acceptance_20261129.md). TV2/TV3/TV4 nhận phát hiện theo sản phẩm mình sở hữu.\n\n## Phạm vi và quyết định áp dụng\n\n- Bản phân công V3, mục 10 xác định Q01–Q15. Kế hoạch thực thi mục 6 yêu cầu mỗi test có owner, thao tác, expected, actual, status, evidence, reviewer và thời gian.\n- **Tuần 1:** hoàn thiện L5-01, kiểm nguồn/Dictionary L5-02. Không cần chạy trước các phép DB/BI của tuần 2–4 để hoàn thành test plan.\n- **Quyết định trực tiếp của người dùng ngày 29/11/2026:** bỏ qua công bố công khai của TV4 lúc này, chỉ public sau khi làm xong toàn bộ. Vì vậy Q13/L5-03 được **DEFERRED_BY_USER đến cuối dự án**, không gắn FAIL/BLOCKED cho tuần 1. Yêu cầu kiểm an toàn và anonymous vẫn giữ ở giai đoạn công bố.\n- Chạy độc lập bằng PyArrow; không import hoặc chạy mã đo của TV1/TV2/TV3. Hồ sơ các thành viên chỉ là giá trị đối chiếu. Raw, báo cáo gốc và Dictionary của TV2 không bị sửa.\n- Kết quả thực thi của trợ lý được ghi đúng nguồn. TV1 đã trực tiếp xác nhận hai sản phẩm tuần 1; cập nhật DONE/PASS theo xác nhận đó. Các kịch bản toàn hệ thống chưa chạy vẫn NOT_RUN/PARTIAL.\n\n## Baseline và cách chạy đã kiểm\n\n12 Parquet, ba family, bốn kỳ 202503–202506; Employment **v4**, Accessions và Separations **v5**. Mọi so sánh phải giữ cùng version/hash/kỳ/filter.\n\n```sh\npython -m venv .qa/tv5_week1_venv\n.qa/tv5_week1_venv/bin/python -m pip install -r evidence/TV5_week1/requirements-qa.txt\n.qa/tv5_week1_venv/bin/python tests/tv5_source_audit.py \\\n  --raw Group13_HR_Management_Dataset --run-id run_20261129_recheck01\npython evidence/TV5_week1/build_week1_package.py\npython tests/verify_tv5_week1_package.py\n```\n\nTrên Windows dùng `py -m venv .qa\\tv5_week1_venv`, thay Python bằng `.qa\\tv5_week1_venv\\Scripts\\python.exe`. `--raw` trỏ tới thư mục gồm `employment/`, `accessions/`, `separations/`. Mỗi lần chạy dùng run-id mới; script từ chối ghi đè lượt cũ. `LATEST_RUN.json` chỉ tới lượt mới nhất. Script đo chỉ đọc nguồn, ghi đầu ra của TV5.\n\nLượt đã chạy: **run_20261129_week1_audit**, 2026-11-29T11:19:56.440442+07:00 → 2026-11-29T11:20:26.701338+07:00. Quét **9.181.290 dòng**, **6.848 kiểm tra PASS / 0 FAIL** trong 30.261 giây. Đây là số phép so sánh đo nguồn, không phải 6.848 kịch bản end-to-end hoặc Q01–Q15 đều PASS.\n\n## Quy ước kết quả\n\n| Status | Ý nghĩa |\n|---|---|\n| PASS | Đã thực thi đúng phạm vi của test và có actual/evidence phù hợp expected. |\n| PARTIAL | Chỉ phần nguồn/định nghĩa đã kiểm; phần DB/BI hoặc miền mã lịch sử chưa đủ. |\n| FAIL | Đã chạy và expected khác actual; mở phát hiện, không sửa nguồn của thành viên khác để khớp. |\n| NOT_RUN | Chưa thực thi; dữ liệu mẫu và kết quả tự kiểm của owner không thay QA TV5. |\n| DEFERRED_BY_USER | Hoãn theo quyết định người dùng; không phải PASS, FAIL hoặc blocker tuần 1. |\n\n## Danh sách 15 kịch bản\n\nFile máy đọc đầy đủ trường bắt buộc: [test_cases_q01_q15.csv](test_cases_q01_q15.csv). Tóm tắt phạm vi:\n\n| ID | Kiểm tra | Owner | Kỳ thực hiện | Kết quả hiện tại |\n|---|---|---|---|---|\n| Q01 | 12 file / baseline | TV5; phối hợp TV2 | Tuần 1 | PASS |\n| Q02 | Row count / count | TV5; phối hợp TV2;TV3 | Tuần 1 | PASS |\n| Q03 | Data Dictionary / nghĩa và miền mã | TV5; phối hợp TV1;TV2 | Tuần 1, kiểm miền lịch sử tiếp ở tuần 2 | PARTIAL |\n| Q04 | Source PK/FK | TV5; phối hợp TV1;TV2;TV3 | Tuần 2 | NOT_RUN |\n| Q05 | Không tạo quan hệ nhân viên giả | TV5; phối hợp TV1;TV3 | Nguồn tuần 1, model tuần 2 | PARTIAL |\n| Q06 | Headcount end-to-end | TV5; phối hợp TV3;TV4 | Tuần 2 | NOT_RUN |\n| Q07 | Report month / effective month | TV5; phối hợp TV2;TV3 | Nguồn tuần 1, DB/BI tuần 3 | PARTIAL |\n| Q08 | Rerun / version | TV5; phối hợp TV2;TV3 | Tuần 3 | NOT_RUN |\n| Q09 | NULL / empty / REDACTED | TV5; phối hợp TV2;TV3 | Nguồn tuần 1, ETL tuần 2 | PARTIAL |\n| Q10 | Data Mart thật | TV5; phối hợp TV3 | Tuần 3 | NOT_RUN |\n| Q11 | Mô hình vật lý / keys / hierarchy | TV5; phối hợp TV3;TV4 | Tuần 2–3 | NOT_RUN |\n| Q12 | 3 dashboard / 10 SQL–DAX cases | TV5; phối hợp TV1;TV4 | Tuần 4 | NOT_RUN |\n| Q13 | Public model / anonymous / export | TV5; phối hợp TV1;TV4 | Cuối dự án theo quyết định người dùng 29/11/2026 | DEFERRED_BY_USER |\n| Q14 | Benchmark công bằng | TV5; phối hợp TV1;TV3 | Tuần 4 | NOT_RUN |\n| Q15 | Hồ sơ / 5 chữ ký / backup | TV5; phối hợp TV1 | Cuối dự án | NOT_RUN |\n\n## Thao tác, expected, actual và evidence\n\n### Q01 — 12 file / baseline\n\n- Task / tiêu chí: **L5-02 / C03**; owner TV5, phối hợp TV2.\n- SQL / script / bước chạy: python tests/tv5_source_audit.py --raw Group13_HR_Management_Dataset --run-id <NEW_RUN_ID>\n- Expected: Đủ 3 family × 4 kỳ 202503–202506; Employment v4, event v5; metadata/schema/SHA-256 khớp inventory, manifest, TV1; không có file thừa/trùng.\n- Actual: 12/12 file, 301.504.795 byte; SHA-256 và schema khớp; đã quét trực tiếp toàn file.\n- Status: **PASS**. Evidence: `evidence/TV5_week1/run_20261129_week1_audit/inventory_crosscheck.csv`.\n- Thời điểm kiểm: 2026-11-29T11:20:26.701338+07:00. Nghiệm thu chính thức: **chờ TV1**.\n\n### Q02 — Row count / count\n\n- Task / tiêu chí: **L5-02 / C03;C07**; owner TV5, phối hợp TV2;TV3.\n- SQL / script / bước chạy: Cùng lệnh audit Q01; đọc checks.csv có test_id Q02.\n- Expected: Employment 9057997; Accessions 30782; Separations 92511; tổng 9181290; SUM(count)=số dòng, count parse được và bằng 1.\n- Actual: 9057997 + 30782 + 92511 = 9181290; count chỉ bằng 1 trong cả 12 file.\n- Status: **PASS**. Evidence: `evidence/TV5_week1/run_20261129_week1_audit/checks.csv`.\n- Thời điểm kiểm: 2026-11-29T11:20:26.701338+07:00. Nghiệm thu chính thức: **chờ TV1**.\n\n### Q03 — Data Dictionary / nghĩa và miền mã\n\n- Task / tiêu chí: **L5-02 / C03**; owner TV5, phối hợp TV1;TV2.\n- SQL / script / bước chạy: Chạy audit Q01; đối chiếu từng field/family/definition với FWD workbook; kiểm reports/qa_dictionary_semantics_review.csv; đối chiếu manifest codebook theo kỳ.\n- Expected: 64 mục khớp kiểu, mẫu số, tỷ lệ và ví dụ; nghĩa có locator; mã chỉ VERIFIED khi có miền đúng kỳ và audit đầy đủ.\n- Actual: 64/64 mục dữ liệu khớp; 61 mục raw có định nghĩa và family đúng trong FWD; 3 report_month là derived. Miền mã lịch sử vẫn PARTIAL, Grade độc lập UNSUPPORTED.\n- Status: **PARTIAL**. Evidence: `reports/qa_dictionary_semantics_review.csv`.\n- Thời điểm kiểm: 2026-11-29T11:20:26.701338+07:00. Nghiệm thu chính thức: **chờ TV1**.\n\n### Q04 — Source PK/FK\n\n- Task / tiêu chí: **L5-05 / C04**; owner TV5, phối hợp TV1;TV2;TV3.\n- SQL / script / bước chạy: Trên DB QA đã nạp: SELECT file_id,source_row_ordinal,count(*) FROM ods.ods_accessions_record GROUP BY 1,2 HAVING count(*)<>1; lặp cho employment/separations. Với từng ref, LEFT JOIN theo đúng key và kỳ, đếm NULL/orphan/trùng ref và số dòng trước/sau; ghi CSV VERIFIED/PARTIAL/UNSUPPORTED.\n- Expected: Không trùng source identity; ref key unique đúng scope; không mất/nhân dòng; exception có log và không tự công nhận R01 thay audit.\n- Actual: Chưa chạy DB QA trong gói tuần 1.\n- Status: **NOT_RUN**. Evidence: `docs/04_relationship_audit.csv; docs/04_source_model_handoff.md`.\n- Thời điểm kiểm: NOT_RUN. Nghiệm thu chính thức: **chờ TV1**.\n\n### Q05 — Không tạo quan hệ nhân viên giả\n\n- Task / tiêu chí: **L5-02;L5-05 / C04;C09**; owner TV5, phối hợp TV1;TV3.\n- SQL / script / bước chạy: Audit Q01 kiểm schema không có employee_id. Tiếp theo review source→target, DDL và diagram; rà JOIN Fact–Fact theo agency/month; so grain và SQL trước/sau JOIN.\n- Expected: Không phát minh employee_id; không dùng agency để match người; event aggregate riêng trước JOIN.\n- Actual: 12 schema nguồn không có employee_id. Chưa review toàn bộ mô hình và câu JOIN trong gói này.\n- Status: **PARTIAL**. Evidence: `evidence/TV5_week1/run_20261129_week1_audit/checks.csv`.\n- Thời điểm kiểm: 2026-11-29T11:20:26.701338+07:00. Nghiệm thu chính thức: **chờ TV1**.\n\n### Q06 — Headcount end-to-end\n\n- Task / tiêu chí: **L5-06 / C07;C10**; owner TV5, phối hợp TV3;TV4.\n- SQL / script / bước chạy: Tại 202504 và cùng agency_code: đọc Parquet, ODS, Fact; SELECT SUM(headcount) FROM mart.workforce_monthly WHERE month_key=202504; so DAX K01 cùng filter; ghi actual/delta và ảnh SQL/DAX.\n- Expected: K01 toàn kỳ 2271969; từng agency và Unknown cùng filter khớp, không SUM bốn snapshot thành người duy nhất.\n- Actual: Chưa chạy đối soát end-to-end TV5.\n- Status: **NOT_RUN**. Evidence: `reports/07_mvp_reconciliation.csv (sẽ tạo tuần 2)`.\n- Thời điểm kiểm: NOT_RUN. Nghiệm thu chính thức: **chờ TV1**.\n\n### Q07 — Report month / effective month\n\n- Task / tiêu chí: **L5-02;L5-09 / C07;C10**; owner TV5, phối hợp TV2;TV3.\n- SQL / script / bước chạy: Audit Q01 so time_field với tháng tên file. Sau này kiểm Fact report_month_key và effective_month_key rồi DAX từng vai trò tháng; đối chiếu SQL 202504 K06/K07 và toàn 4 kỳ.\n- Expected: Nguồn có 269 Accessions + 324 Separations lệch kỳ; giữ đủ 593 dòng và cả hai time roles; K06/K07 mặc định report month.\n- Actual: Đã đo trực tiếp 593 dòng nguồn lệch kỳ. Chưa kiểm bảo toàn qua DB/BI trong lượt này.\n- Status: **PARTIAL**. Evidence: `evidence/TV5_week1/run_20261129_week1_audit/inventory_crosscheck.csv`.\n- Thời điểm kiểm: 2026-11-29T11:20:26.701338+07:00. Nghiệm thu chính thức: **chờ TV1**.\n\n### Q08 — Rerun / version\n\n- Task / tiêu chí: **L5-08 / C07**; owner TV5, phối hợp TV2;TV3.\n- SQL / script / bước chạy: Theo docs/TV3_week3_runbook.md, chạy vào DB QA riêng và --report-dir .qa/TV5_G3/<run>; lưu count/digest/KPI/FK trước; rerun 3 file 202505; so sau; thử mismatch version/hash trên fixture riêng.\n- Expected: Count/digest/KPI/FK không đổi cho mọi kỳ; run log SKIPPED; mismatch bị reject và rollback; replacement nguồn thật chỉ PASS khi đã thử đúng file republish.\n- Actual: Chưa chạy lại pipeline TV5; không lấy 17 PASS tự kiểm TV3 thay kết quả của TV5.\n- Status: **NOT_RUN**. Evidence: `tests/idempotence_results.md (sẽ tạo tuần 3)`.\n- Thời điểm kiểm: NOT_RUN. Nghiệm thu chính thức: **chờ TV1**.\n\n### Q09 — NULL / empty / REDACTED\n\n- Task / tiêu chí: **L5-02;L5-04 / C03;C07**; owner TV5, phối hợp TV2;TV3.\n- SQL / script / bước chạy: Audit Q01 phân loại NULL riêng; trim ASCII space để đếm empty; upper(trim)=REDACTED; mẫu số đúng family/file. Sau này đối chiếu raw flags, numeric NULL và Unknown trong ODS/Fact; không ép pay redacted thành 0.\n- Expected: Mọi tỷ lệ dùng đúng số dòng; ba trạng thái rời nhau; raw và ảnh hưởng KPI giữ được; không tự điền lương.\n- Actual: Đã so toàn bộ 804 file-field và 201 family-field với TV2, đồng thời 64 mục Dictionary. Chưa kiểm ETL/Unknown trong DB.\n- Status: **PARTIAL**. Evidence: `evidence/TV5_week1/run_20261129_week1_audit/column_profile.csv; evidence/TV5_week1/run_20261129_week1_audit/column_quality_aggregated.csv`.\n- Thời điểm kiểm: 2026-11-29T11:20:26.701338+07:00. Nghiệm thu chính thức: **chờ TV1**.\n\n### Q10 — Data Mart thật\n\n- Task / tiêu chí: **L5-09 / C07;C09**; owner TV5, phối hợp TV3.\n- SQL / script / bước chạy: Trên DB QA: SELECT table_name FROM information_schema.tables WHERE table_schema='mart'; kiểm SQL DDL và SUM(headcount/accessions/separations) theo từng kỳ/agency ở hai Mart chính; so Fact đã aggregate riêng.\n- Expected: Ít nhất workforce_monthly và personnel_flows_monthly có dữ liệu, đúng grain và tổng; không JOIN raw event facts.\n- Actual: Chưa kiểm database trong lượt tuần 1.\n- Status: **NOT_RUN**. Evidence: `sql/04_create_marts.sql; sql/tests/08_g3_full_baseline.sql`.\n- Thời điểm kiểm: NOT_RUN. Nghiệm thu chính thức: **chờ TV1**.\n\n### Q11 — Mô hình vật lý / keys / hierarchy\n\n- Task / tiêu chí: **L5-05;L5-09 / C06;C08;C09**; owner TV5, phối hợp TV3;TV4.\n- SQL / script / bước chạy: So diagrams/09_dw_physical_overall.drawio với DDL; SELECT conrelid::regclass,contype,convalidated FROM pg_constraint WHERE connamespace IN (SELECT oid FROM pg_namespace WHERE nspname IN ('ods','dw','mart')); so grain, Unknown, role dates và catalog.\n- Expected: Diagram, catalog, schema, Fact grain, PK/FK và Mart nhất quán; hierarchy chỉ có khi kiểm chứng; schema PROPOSED chưa tự thành approved.\n- Actual: Chưa chạy kiểm model/database TV5 trong gói tuần 1.\n- Status: **NOT_RUN**. Evidence: `docs/09_bus_matrix.md; docs/08_dimension_catalog.csv; sql/03_dw_ddl.sql`.\n- Thời điểm kiểm: NOT_RUN. Nghiệm thu chính thức: **chờ TV1**.\n\n### Q12 — 3 dashboard / 10 SQL–DAX cases\n\n- Task / tiêu chí: **L5-11 / C02;C10**; owner TV5, phối hợp TV1;TV4.\n- SQL / script / bước chạy: Lập >=10 case: toàn kỳ từng tháng, agency thật, Unknown, occupation khi model hỗ trợ, thiếu prior month, prior=0, reset filter, drill, tooltip, đơn vị. Mỗi case ghi filter/value SQL/value DAX/delta/ảnh và story D1–D3.\n- Expected: >=10 case khớp, BLANK/0 đúng nghĩa; 3 dashboard và 3 story; không đo chiều chưa có trong Mart.\n- Actual: Chưa kiểm D1–D3 và slicer TV5.\n- Status: **NOT_RUN**. Evidence: `reports/10_sql_dax_reconciliation.csv (sẽ tạo tuần 4)`.\n- Thời điểm kiểm: NOT_RUN. Nghiệm thu chính thức: **chờ TV1**.\n\n### Q13 — Public model / anonymous / export\n\n- Task / tiêu chí: **L5-03;L5-12 / C10**; owner TV5, phối hợp TV1;TV4.\n- SQL / script / bước chạy: Khi sản phẩm hoàn tất: nhận URL public từ TV4; kiểm model chỉ chứa aggregate; mở cửa sổ ẩn danh/thiết bị không đăng nhập; kiểm truy cập, show data, export và tải file; lưu URL/thời gian/ảnh/expected/actual.\n- Expected: Link anonymous hoạt động hoặc phương án khác được giảng viên chấp thuận; không raw/record-level/lương. Không suy FAIL từ đuôi email hay thiếu quyền admin của tài khoản khác.\n- Actual: HOÃN THEO QUYẾT ĐỊNH NGƯỜI DÙNG. Không kiểm publish bây giờ; không phải blocker tuần 1 và không đánh dấu PASS.\n- Status: **DEFERRED_BY_USER**. Evidence: `reports/qa_powerbi_publish.md; tests/publication_precheck.md`.\n- Thời điểm kiểm: 2026-11-29. Nghiệm thu chính thức: **chờ TV1**.\n\n### Q14 — Benchmark công bằng\n\n- Task / tiêu chí: **L5-10 / C11**; owner TV5, phối hợp TV1;TV3.\n- SQL / script / bước chạy: Dùng DB benchmark riêng: đối chiếu kết quả hai truy vấn tương đương trước; EXPLAIN (ANALYZE,BUFFERS,FORMAT JSON) cho mỗi biến thể; 1 warm-up + >=3 đo, ghi CPU/RAM/DB/cache/index/median; giữ cùng baseline/filter.\n- Expected: Kết quả tương đương; >=3 mẫu/biến thể và median; không nhận kết quả tự kiểm TV3 thành test TV5.\n- Actual: Chưa benchmark TV5 trong tuần 1.\n- Status: **NOT_RUN**. Evidence: `sql/tests/09_benchmark.sql; reports/11_benchmark_results.csv (sẽ tạo tuần 4)`.\n- Thời điểm kiểm: NOT_RUN. Nghiệm thu chính thức: **chờ TV1**.\n\n### Q15 — Hồ sơ / 5 chữ ký / backup\n\n- Task / tiêu chí: **L5-15;L5-16 / C01;C02;C11**; owner TV5, phối hợp TV1.\n- SQL / script / bước chạy: Kiểm manifest/hashes của báo cáo, slide, PBIX, SQL, ETL, dump và evidence C01–C11; render báo cáo đọc font/layout; xác nhận 3 phần, TNR12, phiếu 5 chữ ký thật; demo offline và lỗi mạng/DB/BI.\n- Expected: Đúng phiên bản demo và nộp; đủ chữ ký thật; bản backup mở được; không tạo chữ ký hay ghi đã duyệt thay thành viên.\n- Actual: Chưa nghiệm thu gói nộp cuối kỳ.\n- Status: **NOT_RUN**. Evidence: `reports/11_release_checklist.md (sẽ tạo cuối dự án)`.\n- Thời điểm kiểm: NOT_RUN. Nghiệm thu chính thức: **chờ TV1**.\n\n## Ghi nhận lỗi và điều kiện đóng\n\nSổ theo dõi cục bộ: [qa_issue_log.csv](../reports/qa_issue_log.csv). Mỗi phát hiện có owner, severity, expected/actual, bước tái hiện, hạn/điều kiện xử lý, evidence và retest. Không tạo/sửa issue GitHub hoặc gửi tin nhắn thay nhóm trong gói này.\n\nChỉ đóng lỗi sau khi owner trả sản phẩm và TV5 chạy lại đúng case. Trước nghiệm thu cổng, người xác nhận đối chiếu version, scope và expected/actual. Công bố public, chữ ký, phê duyệt giảng viên và kết quả tự kiểm của owner được ghi riêng, không dùng thay nhau.\n"
    },
    {
      "id": "matrix",
      "title": "Ma trận C01–C11",
      "path": "reports/11_criteria_readiness.md",
      "meaning": "Kế hoạch nghiệm thu 11 tiêu chí; các tiêu chí toàn môn chưa tự thành PASS.",
      "sha256": "392bef6fe2826ea48e30dfbd3dd45d60c2e9fc875f9e728a6f57615a75340f78",
      "text": "# Ma trận nghiệm thu C01–C11 — TV5\n\nCập nhật 2026-11-29T11:26:49.152048+07:00. **Ma trận được lập đầy đủ không có nghĩa 11 tiêu chí đã đạt.** Cxx là cách nhóm tổ chức minh chứng, không phải điểm do giảng viên chấm. Owner QA: TV5; người chốt: TV1 với các owner liên quan.\n\nNguồn: Đề cương V3 mục 3/15, phân công V3 mục 10, test plan Q01–Q15. Dữ liệu máy đọc đủ điều kiện/owner/evidence/gap: [qa_acceptance_matrix.csv](qa_acceptance_matrix.csv).\n\n| Mã | Nội dung / owner sản phẩm | Test | Trạng thái hiện tại | Phần chưa đủ |\n|---|---|---|---|---|\n| C01 | Quy trình nghiệp vụ / TV1 | Q15 | NOT_RUN | Hồ sơ tồn tại; chưa kiểm đủ nội dung C01 trong gói QA nguồn tuần 1. |\n| C02 | Requirement / TV1;TV4 | Q12;Q15 | NOT_RUN | Chưa nghiệm thu yêu cầu và dashboard thực tế. |\n| C03 | Nguồn/quy mô/Dictionary / TV2 | Q01;Q02;Q03;Q09 | PARTIAL | Đã audit 12 file và nghĩa/đo 64 mục; codebook lịch sử và taxonomy/dataflow toàn bộ chưa nghiệm thu. |\n| C04 | ERD nguồn/PK/FK / TV2;TV3 | Q04;Q05 | NOT_RUN | Chỉ kiểm nguồn không có employee_id; DB và mỗi quan hệ chờ QA tuần 2. |\n| C05 | EDA / TV2 | Q03;Q09 | PARTIAL | DQ nguồn đã so độc lập; thống kê EDA/association chưa được TV5 kiểm lại. |\n| C06 | Kiến trúc DW / TV3 | Q11 | NOT_RUN | Chưa đối chiếu toàn bộ sơ đồ với deployment đang chạy. |\n| C07 | ETL / TV3 | Q02;Q06;Q07;Q08;Q09;Q10 | PARTIAL | Nguồn đã có số kỳ vọng độc lập; chưa chạy ETL TV5 trong tuần 1. |\n| C08 | Dimension / TV4;TV3 | Q11 | NOT_RUN | Chưa nghiệm thu Dimension TV5. |\n| C09 | Mô hình OLAP / TV4;TV3 | Q05;Q10;Q11 | NOT_RUN | Chưa kiểm mô hình/database TV5. |\n| C10 | Dashboard/BI / TV4 | Q06;Q07;Q12;Q13 | NOT_RUN | Công bố hoãn theo người dùng; không phải FAIL tuần 1. BI/DAX vẫn chờ giai đoạn tương ứng. |\n| C11 | Tổng kết/hiệu năng/hồ sơ / TV5 | Q14;Q15 | NOT_RUN | Test plan và sổ lỗi đã tạo; chưa benchmark hay nghiệm thu gói nộp cuối kỳ. |\n\n## Điều kiện chuyển PASS\n\nMỗi tiêu chí cần test đã thực chạy đúng phạm vi, expected/actual, hash/kỳ/filter, evidence và reviewer. File hiện diện hoặc chủ task tự báo 100% không tự được tính nghiệm thu. Không ký thay TV1, không tự sửa kết quả owner.\n\nL5-01 là **sản phẩm kế hoạch QA**, đã được TV1 nghiệm thu DONE/PASS ngày 29/11/2026 sau khi đủ 15 test và 11 tiêu chí. [Nguồn xác nhận](../evidence/TV5_week1/TV1_acceptance_20261129.md). C11 của toàn môn còn benchmark/lessons/release, nên không được đổi C11 thành PASS chỉ vì test plan đã xong.\n\nQ13/L5-03 chuyển tới cuối dự án theo quyết định người dùng. Công bố chưa PASS; thay đổi lịch không làm ảnh hưởng việc bàn giao tuần 1.\n"
    },
    {
      "id": "audit",
      "title": "Audit nguồn độc lập TV5",
      "path": "reports/qa_tv2_profiling_review.md",
      "meaning": "12 Parquet, 9.181.290 dòng, 6.848 đối chiếu PASS, 0 FAIL; không sửa raw.",
      "sha256": "540e473a91fadc582c58f4a1874c892e92b077e461be878560988b25b39a56b9",
      "text": "# QA độc lập nguồn và Data Dictionary — TV5 tuần 1\n\n**Kết luận trong phạm vi L5-02: PASS phép đo nguồn; miền mã lịch sử còn PARTIAL.** TV1 đã nghiệm thu L5-02 qua tin nhắn trực tiếp ngày 29/11/2026; xem [xác nhận](../evidence/TV5_week1/TV1_acceptance_20261129.md). Không có kết luận thay cho QA DB/ETL/Power BI tuần 2–3 hoặc nghiệm thu toàn bộ Q03.\n\n## Lượt chạy thực tế\n\nOwner: TV5. Thực thi: trợ lý theo yêu cầu TV5, không gán chữ ký cho cá nhân. Reviewer nghiệm thu: **TV1 đã xác nhận L5-02 ngày 29/11/2026** qua tin nhắn trực tiếp.\n\n- Run: `run_20261129_week1_audit`.\n- Thời gian: `2026-11-29T11:19:56.440442+07:00` → `2026-11-29T11:20:26.701338+07:00`; 30.261 giây.\n- Môi trường: Python 3.12.14, PyArrow 26.0.1, `macOS-27.2.1-arm64-arm-64bit`. Đây là lượt chạy **macOS**, không ghi là đã chạy trên Windows.\n- Lệnh và stdout thực: [evidence/TV5_week1/run_20261129_week1_audit/command_output.txt](../evidence/TV5_week1/run_20261129_week1_audit/command_output.txt).\n- Manifest môi trường, input/script SHA-256: [summary.json](../evidence/TV5_week1/run_20261129_week1_audit/summary.json).\n\n```sh\n.qa/tv5_week1_venv/bin/python tests/tv5_source_audit.py \\\n  --raw Group13_HR_Management_Dataset --run-id run_20261129_week1_audit\n```\n\nKhi chạy lại, đổi run-id. Không lấy stdout lượt cũ làm minh chứng lượt mới.\n\n## Phương pháp độc lập\n\nTự tính SHA-256 và schema hash, quét mọi batch của mọi cột trong 12 file bằng PyArrow, so số dòng quét với footer. Không dùng SQL/code đo của TV2 và không dùng metadata TV1 làm actual. Sau khi đo mới so với `docs/03_source_inventory.csv`, manifest, crosscheck TV1, file/column profile và quality tổng hợp của TV2, cùng 64 mục Dictionary.\n\nPhân loại rời nhau: NULL; chuỗi rỗng sau trim ASCII space; REDACTED sau trim và không phân biệt hoa thường. Mẫu số tỷ lệ là số dòng của đúng file/family, không lấy tổng ba family. `count` được kiểm parse và giá trị thực, không đoán từ tên cột. Mã giữ kiểu string và được đếm riêng khi có số 0 đầu.\n\n## Inventory và tổng kiểm\n\n| Family | File | Số dòng quét | Version | Lệch kỳ |\n|---|---:|---:|---|---:|\n| Employment | 4 | 9.057.997 | v4 | 0 |\n| Accessions | 4 | 30.782 | v5 | 269 |\n| Separations | 4 | 92.511 | v5 | 324 |\n| Tổng | 12 | 9.181.290 | baseline cố định | 593 |\n\nTổng **301.504.795 byte**. 9.181.290 là tổng bản ghi qua bốn kỳ, không phải người duy nhất.\n\n| File | Dòng quét | Cột | Khác tháng file | SHA-256 so manifest/TV1 |\n|---|---:|---:|---:|---|\n| employment_202503_v4.parquet | 2.289.192 | 64 | 0 | Khớp |\n| employment_202504_v4.parquet | 2.271.969 | 64 | 0 | Khớp |\n| employment_202505_v4.parquet | 2.255.056 | 64 | 0 | Khớp |\n| employment_202506_v4.parquet | 2.241.780 | 64 | 0 | Khớp |\n| accessions_202503_v5.parquet | 4.862 | 68 | 53 | Khớp |\n| accessions_202504_v5.parquet | 7.153 | 68 | 43 | Khớp |\n| accessions_202505_v5.parquet | 8.813 | 68 | 53 | Khớp |\n| accessions_202506_v5.parquet | 9.954 | 68 | 120 | Khớp |\n| separations_202503_v5.parquet | 22.061 | 69 | 63 | Khớp |\n| separations_202504_v5.parquet | 24.088 | 69 | 61 | Khớp |\n| separations_202505_v5.parquet | 26.415 | 69 | 54 | Khớp |\n| separations_202506_v5.parquet | 19.947 | 69 | 146 | Khớp |\n\nToàn bộ 12 file có `count = 1`, không có count sai/NULL/REDACTED và SUM(count) bằng số dòng quét. Mọi chuỗi tháng hợp lệ; 593 event lệch kỳ được giữ trong nguồn. Không sửa/xóa các dòng này.\n\n**6.848/6.848 phép đối chiếu đo nguồn PASS, 0 FAIL.** Có 804 file-field, 201 family-field và 64 mục Dictionary được đo/đối chiếu. Xem [checks.csv](../evidence/TV5_week1/run_20261129_week1_audit/checks.csv); các test source của Q05/Q07/Q09 chỉ là phạm vi nguồn, không bao trùm toàn bộ mô hình/ETL/BI.\n\n## NULL, rỗng và REDACTED — ví dụ trường pay\n\n| Family | Mẫu số | NULL | Rỗng | REDACTED | REDACTED / mẫu số |\n|---|---:|---:|---:|---:|---:|\n| accessions | 30.782 | 507 | 0 | 11.125 | 36.141251% |\n| employment | 9.057.997 | 13.221 | 0 | 4.180.091 | 46.148072% |\n| separations | 92.511 | 1.108 | 0 | 30.415 | 32.877171% |\n\nCác trường khác nằm trong [column_profile.csv](../evidence/TV5_week1/run_20261129_week1_audit/column_profile.csv) và [column_quality_aggregated.csv](../evidence/TV5_week1/run_20261129_week1_audit/column_quality_aggregated.csv). Tỷ lệ TV2 làm tròn 4 chữ số được so với tolerance 0,000051 điểm phần trăm; Dictionary 6 chữ số với 0,00000051. Các số đếm nguyên được so chính xác.\n\n## Review nghĩa trường\n\nĐã tải và đọc workbook [FWD Data Dictionary chính thức](https://data.opm.gov/FWD%20Data%20Dictionary.xlsx). [Provenance + SHA-256](../evidence/TV5_week1/reference/provenance.json) và [64 dòng review](qa_dictionary_semantics_review.csv) có locator từng dòng Sheet1, nghĩa nguồn, diễn giải và trạng thái.\n\n- 61 mục raw (tính cả cùng field ở các family) có định nghĩa và họ áp dụng phù hợp; 3 `report_month` là derived theo tên file/manifest.\n- `count`: giá trị 1 để đếm; snapshot không cộng nhiều kỳ để suy người duy nhất.\n- `personnel_action_effective_date_yyyymm`: tháng có hiệu lực, không ghi đè bằng report month.\n- `annualized_adjusted_basic_pay`: basic pay cùng supplement, áp pay cap, annualized; không tự gọi là toàn bộ thu nhập, không điền 0 cho REDACTED.\n- `grade`: quan hệ cấp bậc trong cùng pay plan; không chấp nhận FK Grade toàn cục.\n- Agency cấp cao của FWD không được tự coi đã có miền đầy đủ từ mẫu Agency EHRI; code definitions không thay miền giá trị theo kỳ.\n\n**Giới hạn:** FWD tải ngày 29/11/2026 xác minh định nghĩa hiện công bố, không chứng minh mọi mã có hiệu lực ở 03–06/2025. Trạng thái PARTIAL/UNSUPPORTED trong manifest codebook vẫn được giữ. Đây là phát hiện/giới hạn bàn giao TV2; không sửa nguồn TV2 để biến thành VERIFIED.\n\n## Đầu ra và tính toàn vẹn\n\n- [Inventory TV5](03_inventory_crosscheck.csv), [review số liệu Dictionary](qa_dictionary_data_review.csv), [review ngữ nghĩa](qa_dictionary_semantics_review.csv).\n- [Raw immutability](../evidence/TV5_week1/run_20261129_week1_audit/raw_immutability.csv): SHA-256, size, mtime trước/sau quét đều giữ nguyên cho 12 file.\n- Input và script hash ở summary. [Sổ phát hiện](qa_issue_log.csv) giữ giới hạn codebook và quyết định hoãn công bố.\n\n**Trạng thái L5-02: DONE/PASS, TV1 xác nhận ngày 29/11/2026.** Ghi nhận dựa trên [xác nhận trực tiếp](../evidence/TV5_week1/TV1_acceptance_20261129.md); giới hạn miền mã và QA tuần sau giữ nguyên.\n"
    },
    {
      "id": "qa-check",
      "title": "Kiểm tra gói hồ sơ",
      "path": "evidence/TV5_week1/package_verification.txt",
      "meaning": "L5-01/L5-02 đã được TV1 nghiệm thu DONE/PASS ngày 29/11/2026. L5-03 hoãn; các việc tuần 2–3 giữ trạng thái riêng.",
      "sha256": "6ab20c5fc6d30f028e87f12ede49148ff9ac038dac4ee56bd38afd7432f32621",
      "text": "TV5 WEEK-1 PACKAGE VERIFICATION\n2026-11-30T15:43:38.031183+07:00\nPASS Non-empty required file: tests/test_plan.md\nPASS Non-empty required file: tests/test_cases_q01_q15.csv\nPASS Non-empty required file: reports/11_criteria_readiness.md\nPASS Non-empty required file: reports/qa_acceptance_matrix.csv\nPASS Non-empty required file: reports/qa_issue_log.csv\nPASS Non-empty required file: reports/qa_tv2_profiling_review.md\nPASS Non-empty required file: reports/03_inventory_crosscheck.csv\nPASS Non-empty required file: reports/qa_dictionary_data_review.csv\nPASS Non-empty required file: reports/qa_dictionary_semantics_review.csv\nPASS Non-empty required file: reports/qa_powerbi_publish.md\nPASS Non-empty required file: tests/publication_precheck.md\nPASS Non-empty required file: reports/TV5_week1_summary.md\nPASS Non-empty required file: tests/tv5_source_audit.py\nPASS Non-empty required file: evidence/TV5_week1/README.md\nPASS Non-empty required file: evidence/TV5_week1/requirements-qa.txt\nPASS Non-empty required file: evidence/TV5_week1/reference/provenance.json\nPASS Non-empty required file: evidence/TV5_week1/reference/FWD_Data_Dictionary_20261129.xlsx\nPASS Non-empty required file: evidence/TV5_week1/tracker_update_preservation.json\nPASS LATEST_RUN points to unchanged summary\nPASS Check count reconciles to actual CSV rows\nPASS Unique check IDs\nPASS PASS count reconciles to CSV\nPASS Executed measurements have zero failures\nPASS Full scope: 12 files, 9,181,290 rows and 301,504,795 bytes\nPASS Family totals match baseline\nPASS 593 differing event months retained\nPASS Audit input/code unchanged: docs/03_source_inventory.csv\nPASS Audit input/code unchanged: data/manifest/sha256.txt\nPASS Audit input/code unchanged: docs/03_data_dictionary.csv\nPASS Audit input/code unchanged: evidence/TV1_week2/baseline_crosscheck.csv\nPASS Audit input/code unchanged: evidence/TV2_week1/TV2_Data_Quality_Phan_Tich_V1/file_summary.csv\nPASS Audit input/code unchanged: evidence/TV2_week1/TV2_Data_Quality_Phan_Tich_V1/column_profile.csv\nPASS Audit input/code unchanged: evidence/TV2_week1/TV2_Data_Quality_Phan_Tich_V1/column_quality_aggregated.csv\nPASS Audit input/code unchanged: tests/tv5_source_audit.py\nPASS Coverage is all 804 file-field profiles, without duplicates\nPASS 201 family-field profiles available\nPASS Summed per-file scanned rows\nPASS Every file count is numeric 1 and sum=counted rows\nPASS 12 before/after hashes and metadata prove raw immutability during scan\nPASS Current raw still matches audited hash: employment_202503_v4.parquet\nPASS Current raw still matches audited hash: employment_202504_v4.parquet\nPASS Current raw still matches audited hash: employment_202505_v4.parquet\nPASS Current raw still matches audited hash: employment_202506_v4.parquet\nPASS Current raw still matches audited hash: accessions_202503_v5.parquet\nPASS Current raw still matches audited hash: accessions_202504_v5.parquet\nPASS Current raw still matches audited hash: accessions_202505_v5.parquet\nPASS Current raw still matches audited hash: accessions_202506_v5.parquet\nPASS Current raw still matches audited hash: separations_202503_v5.parquet\nPASS Current raw still matches audited hash: separations_202504_v5.parquet\nPASS Current raw still matches audited hash: separations_202505_v5.parquet\nPASS Current raw still matches audited hash: separations_202506_v5.parquet\nPASS 64 distinct dictionary review entries\nPASS 61 raw definitions and 3 derived report-month contracts\nPASS All dictionary data measurements match\nPASS Official dictionary snapshot hash is preserved\nPASS Exact official worksheet locators for every raw definition\nPASS Exactly Q01–Q15, no missing or duplicate test\nPASS Every test has all mandatory fields, including actual/steps/owner/status/evidence\nPASS No unexecuted full-scope tests mislabeled PASS\nPASS Partial scopes are explicit for dictionary/domain, model, time and ETL\nPASS Publication deferred by current user instruction\nPASS Exactly C01–C11 with owners, criteria and evidence\nPASS Course criteria not falsely accepted from plan/source-only results\nPASS Issue log has complete owner/severity/expected/actual/reproduction/deadline/retest\nPASS Publication is not a week-1 FAIL or blocker\nPASS Tracker has no unrelated cell/formula changes across all original sheets\nPASS Tracker sheet order and native feature counts are preserved\nPASS Dashboard source hash matches current tracker\nPASS TV1 confirmation covers exactly two week-1 tasks\nPASS Confirmed tasks are DONE/PASS with TV1 and matching computed acceptance\nPASS Acceptance update preserves unrelated cells, native formulas, styles and features\nPASS Week-2 publication preserves the complete authorized tracker hash chain\nPASS Week-2 publication preserves native features, formulas, self-reports and assigned reviewers\nPASS L1-01 review continues the authorized tracker hash chain\nPASS L1-01 review preserves unrelated cells, formulas/features, self-reports and assigned reviewers\nPASS Closing L1-01 does not falsely complete official schedule verification or public publication\nPASS TV4 review changes only authorized acceptance fields and preserves formulas/features/self-reports\nPASS Accepting TV4 feasibility/design does not accept public publication\nPASS PR review tracker update preserves unrelated cells, formulas and native features\nPASS Final Google Sheets sync preserves unrelated values, existing formulas and native workbook features\nPASS Dashboard records publication as deferred, not a blocker\nPASS Partial prototype/ERD reviews do not falsely accept full week-2/3 work\nPASS Local handoff link resolves: tests/test_plan.md -> ../evidence/TV5_week1/TV1_acceptance_20261129.md\nPASS Local handoff link resolves: tests/test_plan.md -> test_cases_q01_q15.csv\nPASS Local handoff link resolves: tests/test_plan.md -> ../reports/qa_issue_log.csv\nPASS Local handoff link resolves: reports/11_criteria_readiness.md -> qa_acceptance_matrix.csv\nPASS Local handoff link resolves: reports/11_criteria_readiness.md -> ../evidence/TV5_week1/TV1_acceptance_20261129.md\nPASS Local handoff link resolves: reports/qa_tv2_profiling_review.md -> ../evidence/TV5_week1/TV1_acceptance_20261129.md\nPASS Local handoff link resolves: reports/qa_tv2_profiling_review.md -> ../evidence/TV5_week1/run_20261129_week1_audit/command_output.txt\nPASS Local handoff link resolves: reports/qa_tv2_profiling_review.md -> ../evidence/TV5_week1/run_20261129_week1_audit/summary.json\nPASS Local handoff link resolves: reports/qa_tv2_profiling_review.md -> ../evidence/TV5_week1/run_20261129_week1_audit/checks.csv\nPASS Local handoff link resolves: reports/qa_tv2_profiling_review.md -> ../evidence/TV5_week1/run_20261129_week1_audit/column_profile.csv\nPASS Local handoff link resolves: reports/qa_tv2_profiling_review.md -> ../evidence/TV5_week1/run_20261129_week1_audit/column_quality_aggregated.csv\nPASS Local handoff link resolves: reports/qa_tv2_profiling_review.md -> ../evidence/TV5_week1/reference/provenance.json\nPASS Local handoff link resolves: reports/qa_tv2_profiling_review.md -> qa_dictionary_semantics_review.csv\nPASS Local handoff link resolves: reports/qa_tv2_profiling_review.md -> 03_inventory_crosscheck.csv\nPASS Local handoff link resolves: reports/qa_tv2_profiling_review.md -> qa_dictionary_data_review.csv\nPASS Local handoff link resolves: reports/qa_tv2_profiling_review.md -> qa_dictionary_semantics_review.csv\nPASS Local handoff link resolves: reports/qa_tv2_profiling_review.md -> ../evidence/TV5_week1/run_20261129_week1_audit/raw_immutability.csv\nPASS Local handoff link resolves: reports/qa_tv2_profiling_review.md -> qa_issue_log.csv\nPASS Local handoff link resolves: reports/qa_tv2_profiling_review.md -> ../evidence/TV5_week1/TV1_acceptance_20261129.md\nPASS Local handoff link resolves: reports/qa_powerbi_publish.md -> ../tests/publication_precheck.md\nPASS Local handoff link resolves: reports/TV5_week1_summary.md -> ../evidence/TV5_week1/TV1_acceptance_20261129.md\nPASS Local handoff link resolves: reports/TV5_week1_summary.md -> ../evidence/TV5_week1/TV1_acceptance_20261129.md\nPASS Local handoff link resolves: reports/TV5_week1_summary.md -> TV5_week1_technical_review.md\nPASS Local handoff link resolves: reports/TV5_week1_summary.md -> ../tests/test_plan.md\nPASS Local handoff link resolves: reports/TV5_week1_summary.md -> ../tests/test_cases_q01_q15.csv\nPASS Local handoff link resolves: reports/TV5_week1_summary.md -> 11_criteria_readiness.md\nPASS Local handoff link resolves: reports/TV5_week1_summary.md -> qa_issue_log.csv\nPASS Local handoff link resolves: reports/TV5_week1_summary.md -> qa_tv2_profiling_review.md\nPASS Local handoff link resolves: reports/TV5_week1_summary.md -> 03_inventory_crosscheck.csv\nPASS Local handoff link resolves: reports/TV5_week1_summary.md -> qa_dictionary_semantics_review.csv\nPASS Local handoff link resolves: reports/TV5_week1_summary.md -> qa_powerbi_publish.md\nPASS Local handoff link resolves: reports/TV5_week1_summary.md -> ../tests/publication_precheck.md\nPASS Local handoff link resolves: reports/TV5_week1_summary.md -> ../evidence/TV5_week1/README.md\nPASS Local handoff link resolves: reports/TV5_week1_summary.md -> TV5_status_review_20261129.md\nPASS Local handoff link resolves: evidence/TV5_week1/README.md -> TV1_acceptance_20261129.md\nPASS Local handoff link resolves: evidence/TV5_week1/README.md -> ../../reports/TV5_upstream_week1_review.md\nPASS Local handoff link resolves: evidence/TV5_week1/README.md -> upstream_review_20261129/results.json\nPASS Local handoff link resolves: evidence/TV5_week1/README.md -> upstream_review_20261129/source_replay/summary.json\nPASS Local handoff link resolves: evidence/TV5_week1/README.md -> upstream_review_20261129/database_replay.json\nPASS Local handoff link resolves: evidence/TV5_week1/README.md -> upstream_review_20261129/tracker_preservation.json\nPASS Local handoff link resolves: evidence/TV5_week1/README.md -> run_20261129_week1_audit/command_output.txt\nPASS Local handoff link resolves: evidence/TV5_week1/README.md -> run_20261129_week1_audit/summary.json\nPASS Local handoff link resolves: evidence/TV5_week1/README.md -> run_20261129_week1_audit/inventory_crosscheck.csv\nPASS Local handoff link resolves: evidence/TV5_week1/README.md -> run_20261129_week1_audit/checks.csv\nPASS Local handoff link resolves: evidence/TV5_week1/README.md -> run_20261129_week1_audit/column_profile.csv\nPASS Local handoff link resolves: evidence/TV5_week1/README.md -> run_20261129_week1_audit/column_quality_aggregated.csv\nPASS Local handoff link resolves: evidence/TV5_week1/README.md -> run_20261129_week1_audit/dictionary_data_review.csv\nPASS Local handoff link resolves: evidence/TV5_week1/README.md -> run_20261129_week1_audit/raw_immutability.csv\nPASS Local handoff link resolves: evidence/TV5_week1/README.md -> reference/FWD_Data_Dictionary_20261129.xlsx\nPASS Local handoff link resolves: evidence/TV5_week1/README.md -> reference/provenance.json\nPASS Local handoff link resolves: evidence/TV5_week1/README.md -> reference/FWD_definitions_reviewed.csv\nPASS Local handoff link resolves: evidence/TV5_week1/README.md -> L1-03_review.md\nPASS Local handoff link resolves: evidence/TV5_week1/README.md -> requirements-qa.txt\nPASS Local handoff link resolves: evidence/TV5_week1/README.md -> ../../tests/test_plan.md\nPASS Local handoff link resolves: evidence/TV5_week1/README.md -> ../../reports/qa_powerbi_publish.md\nPASS Local handoff link resolves: evidence/TV5_week1/README.md -> ../../reports/TV5_week1_technical_review.md\nPASS Local handoff link resolves: evidence/TV5_week1/README.md -> ../../reports/TV5_status_review_20261129.md\nPASS Local handoff link resolves: evidence/TV5_week1/README.md -> final_review_20261129/decision.json\nPASS Local handoff link resolves: evidence/TV5_week1/README.md -> final_review_20261129/tracker_sync.json\nTOTAL 141; PASS 141; FAIL 0\nThis validates retained evidence and handoff coverage, not formal human acceptance.\n"
    },
    {
      "id": "mvp",
      "title": "MVP Power BI tháng 04/2025",
      "path": "docs/11_mvp_k01_result.md",
      "meaning": "TV4 đã restore và có số SQL/DAX, còn chờ kiểm độc lập TV5.",
      "sha256": "7c11e89b894500649fda35f14c70be08fc8802e82272ecdb34e99bc8bed844a1",
      "text": "# Kết quả MVP Power BI: K01, K06, K07 tháng 04/2025 (L4-05/L4-06)\n\n**Task:** L4-05/L4-06 · Owner: TV4 · Review: TV3, TV5\n**Ngày thực hiện:** 23–25/11/2026 (cập nhật 25/11/2026)\n**Trạng thái:** REVIEW. Chưa PASS: chờ TV5 đối soát SQL–DAX độc lập và TV3 xác nhận kết quả trên Windows.\n**Phạm vi:** kỳ 202504, bản dữ liệu tổng hợp của TV3 (Mart và Dimension). Chưa có dữ liệu nhiều tháng.\n\n## 1. Môi trường và dữ liệu nhận\n\n| Mục | Giá trị |\n|---|---|\n| Nhánh / commit nhận | `tv3/g2-pipeline` · `3b30235` |\n| Dump | `handoff/TV3_G2/workforce_g2.dump`, 20.918 byte |\n| SHA-256 | `837729db8c478d0cd8a08fa7aebb0b1154f67fbfeeeff7e31483ab0a48b3bcfa` (khớp file `.sha256` của TV3) |\n| Máy / hệ điều hành | Windows, PowerShell |\n| PostgreSQL | 18 trên Windows (`pg_restore` 18.6 đọc archive tạo bằng 18.7; restore thành công) |\n| Database | `workforce_g2_tv4`, user `postgres`, `localhost:5432` |\n| Power BI Desktop | Phiên bản hiện tại của Power BI Desktop (bản tháng 11/2026); ghi số phiên bản chính xác từ Help > About nếu reviewer yêu cầu |\n| Chế độ nạp | Import; kết nối không mã hóa (PostgreSQL cục bộ không bật SSL) |\n\n## 2. Restore và SELECT (Windows)\n\n| Kiểm tra | Thực tế | Kỳ vọng (TV3) | Kết quả |\n|---|---:|---:|---|\n| `dw.dim_month` | 3 | 3 | PASS |\n| `dw.dim_agency` | 123 | 123 | PASS |\n| `dw.dim_action_category` | 14 | 14 | PASS |\n| `mart.workforce_monthly` | 114 | 114 | PASS |\n| `mart.personnel_flows_monthly` | 88 | 88 | PASS |\n| K01 (`sql/05_g2_kpi.sql`, 202504) | 2.271.969 | 2.271.969 | PASS |\n| K06 | 7.153 | 7.153 | PASS |\n| K07 | 24.088 | 24.088 | PASS |\n\nBằng chứng: `evidence/TV4_week2/01_checksum_restore.png`, `02_row_counts.png`, `03_sql_kpi.png`.\n\n## 3. Mô hình Power BI\n\nNạp 5 bảng, đổi tên query: `dim_month`, `dim_agency`, `dim_action_category`, `workforce_monthly`, `personnel_flows_monthly`. Tắt tự phát hiện quan hệ; xóa quan hệ tự suy ra từ khóa ngoại `month_key` của `dim_agency` và `dim_action_category`.\n\nBốn quan hệ đang hoạt động, Many to one (\\*:1), Cross-filter Single, từ Dimension tới Mart:\n\n| Dimension (phía 1) | Mart (phía \\*) |\n|---|---|\n| `dim_month[month_key]` | `workforce_monthly[month_key]` |\n| `dim_month[month_key]` | `personnel_flows_monthly[month_key]` |\n| `dim_agency[agency_key]` | `workforce_monthly[agency_key]` |\n| `dim_agency[agency_key]` | `personnel_flows_monthly[agency_key]` |\n\n`dim_action_category` được nạp nhưng chưa nối: Mart hiện không có `category_key`. Hai Mart không nối với nhau. Bằng chứng: `04_model_view.png`.\n\nMeasure:\n```dax\nK01 Headcount  = SUM ( workforce_monthly[headcount] )\nK06 Accessions = SUM ( personnel_flows_monthly[accessions] )\nK07 Separations = SUM ( personnel_flows_monthly[separations] )\n```\n\n## 4. Đối soát SQL–DAX (tháng 202504)\n\n| # | Bộ lọc | Chỉ số | SQL | DAX (Power BI) | Kết quả |\n|---|---|---|---:|---:|---|\n| 1 | Toàn kỳ, không chọn agency | K01 | 2.271.969 | 2.271.969 | PASS |\n| 1 | | K06 | 7.153 | 7.153 | PASS |\n| 1 | | K07 | 24.088 | 24.088 | PASS |\n| 2 | Agency Unknown (`agency_key = 0`) | K01 | 206.687 (số TV3, chưa chạy lại SQL trên máy TV4) | 206.687 | PASS |\n| 2 | | K06 | 1.591 (số TV3) | 1.591 | PASS |\n| 2 | | K07 | 1.936 (số TV3) | 1.936 | PASS |\n| 3 | DEPARTMENT OF THE AIR FORCE (`AF`) | K01 | 170.447 | 170.447 | PASS |\n| 3 | | K06 | 270 | 270 | PASS |\n| 3 | | K07 | 1.269 | 1.269 | PASS |\n| 4 | Bỏ chọn agency sau phép thử 2/3 | K01 | 2.271.969 | 2.271.969 | PASS |\n\nBằng chứng: `05_report_total.png`, `06_report_unknown.png`, `07_report_agency.png`, `08_sql_agency_AF.png`.\n\nSQL phép thử 3 chạy trên `workforce_g2_tv4`:\n```sql\nSELECT 'AF' AS agency,\n  (SELECT sum(headcount) FROM mart.workforce_monthly WHERE month_key=202504 AND agency_code='AF') AS k01,\n  (SELECT sum(accessions) FROM mart.personnel_flows_monthly WHERE month_key=202504 AND agency_code='AF') AS k06,\n  (SELECT sum(separations) FROM mart.personnel_flows_monthly WHERE month_key=202504 AND agency_code='AF') AS k07;\n```\nKết quả: 170447 / 270 / 1269.\nNhóm Unknown được giữ trong tổng toàn kỳ và hiển thị riêng khi lọc. Tháng lọc trực tiếp hai Mart qua `dim_month`, không lọc `dim_agency` theo `month_key`.\n\n## 5. Giới hạn đã biết\n\n- Chỉ có tháng 202504 trong Mart. K02, K03 và các trang so sánh nhiều tháng (D1, D3) chưa dựng được.\n- Mart có grain tháng + agency. Không có category và không có tháng hiệu lực, nên chưa làm được biểu đồ theo loại hành động và góc nhìn theo `effective_month` ở D2. Cần nạp Fact sự kiện hoặc thêm Mart (đề nghị TV3).\n- `dim_agency` có `agency_key` khác nhau theo từng tháng; khi so sánh nhiều tháng phải nhóm theo `agency_code`.\n- Nhóm agency Unknown lớn (206.687 dòng Employment). Nhãn agency/category còn `PARTIAL` theo lookup của TV2.\n- Chỉ có số tổng hợp; không có dữ liệu cấp bản ghi hoặc cột REDACTED/lương trong file PBIX.\n\n## 6. Việc còn lại\n\n- [ ] TV5 đối soát SQL–DAX độc lập (3 phép thử DAX còn PENDING trong báo cáo TV3)\n- [ ] TV3 xác nhận kết quả Windows và trả lời các điểm \"Cần xem lại\" trong `docs/09_bus_matrix.md`\n- [ ] Bổ sung dữ liệu nhiều tháng và (nếu cần) category/tháng hiệu lực để dựng D1–D3 đầy đủ\n- [ ] Cập nhật tracker (L4-05/L4-06) và issue #33 với đường dẫn tài liệu này\n"
    },
    {
      "id": "g2",
      "title": "Bàn giao kỹ thuật G2 của TV3",
      "path": "reports/TV3_week2_summary.md",
      "meaning": "Có pipeline, SQL tests và replay; chưa phải kết quả QA của TV5.",
      "sha256": "a98f61af76bc6393fdb62c2ad7efb8d55fd4e6c08d63d2da2d5d833cb7d58e32",
      "text": "# Bàn giao tuần 2 của TV3\n\nNhánh `tv3/g2-pipeline` triển khai MVP tháng 04/2025 dựa trên đầu vào TV2 commit `8f9ea8d26b529381ce4d6bf69ee2d9f7e3536448`, tích hợp từ `main` commit `f109bbff05726cce6f231ee9644a170b51251f4e`. [Runbook](../docs/07_runbook.md) ghi cách chạy và bàn giao. [Thiết kế G2](../docs/TV3_g2_model_decisions.md) ghi các lựa chọn kỹ thuật cần TV4 review.\n\n**Trạng thái cập nhật 23/11/2026: REVIEW** tại [PR nháp #43](https://github.com/Linhlss/KDL-2026.1---Nhom13/pull/43). Mô hình **PROPOSED, chờ TV4**; tích hợp và kết luận G2 **chờ TV4/TV5**. [TV4 nhận dump và mô hình Power BI đề xuất](../handoff/TV3_G2/README.md); [TV5 replay PowerShell trên QA riêng](../handoff/TV3_G2/TV5_REPLAY.md). Bằng chứng chạy Mac của TV3 chưa thay thế bằng chứng Windows hoặc kết luận QA độc lập.\n\n| Task | Trạng thái bàn giao | Sản phẩm | Review còn cần |\n| --- | --- | --- | --- |\n| L3-05 · DDL nguồn/ODS/audit | REVIEW | [DDL](../sql/00_raw_ref_ods_ddl.sql), 7 schema, PK nguồn và metadata file | TV2 đối chiếu ERD, TV5 replay DDL trên DB sạch |\n| L3-06 · J00/J01 ba nguồn | REVIEW | Entrypoint pipeline, kiểm manifest và COPY theo batch, log theo file/run | TV5 kiểm trực tiếp Parquet, checksum, số dòng, ordinal và xử lý lỗi |\n| J02 · Chuẩn hóa | REVIEW | Giữ raw, thêm typed count/pay, time roles và DQ | TV2 review quy tắc, TV5 kiểm before–after |\n| L3-04 · Review ERD | REVIEW | [Biên bản cập nhật G2](../docs/TV3_week1_erd_review.md) theo audit/mapping TV2 | TV5 kiểm lineage và quan hệ khóa độc lập |\n| L3-07 · DW/Mart | PROPOSED · chờ TV4 | [3 Fact/Dimension](../sql/03_dw_ddl.sql), [2 Mart](../sql/04_create_marts.sql) | TV4 giao bus matrix/catalog và duyệt grain, Unknown, time roles; TV5 kiểm PK/FK |\n| L3-08 · MVP tích hợp | REVIEW phần TV3 · chờ TV4/TV5 | Luồng tháng 04, [SQL K01/K06/K07](../sql/05_g2_kpi.sql) và gói chuyển DB | TV4 tự restore/kết nối PBIX, TV5 đối soát SQL–DAX và ký kết quả |\n| L3-09 · Sơ đồ | REVIEW | Architecture, ETL data flow và DW physical overall cùng bản xem | TV4/TV5 đối chiếu với DDL và hệ thống chạy |\n\n## Phạm vi và điều kiện nghiệm thu\n\nĐã chạy ba file MVP Employment v4, Accessions v5 và Separations v5 của kỳ 202504 trên PostgreSQL cục bộ. [Đầu ra chạy thực](../evidence/TV3_week2/01_pipeline_run.txt), [log nạp](07_load_log.csv), [before–after](07_before_after.csv) và [reconciliation SQL](07_reconciliation.csv) ghi kết quả và phạm vi.\n\nInventory và manifest 12 file được tiếp nhận theo commit TV2. TV3 quét lại metadata và tính lại SHA-256 cục bộ cho đúng ba file 202504 dùng trong MVP. Chín file các kỳ còn lại chưa được TV3 tính lại hash hoặc nạp trong lượt chạy G2 này; audit đủ bốn kỳ trong đầu vào vẫn thuộc gói bằng chứng TV2.\n\n| Họ | Nguồn = Staging = ODS = Fact | Tổng measure tại Mart | Khác biệt khóa ODS–Fact | Dòng lệch kỳ được giữ |\n| --- | ---: | ---: | ---: | ---: |\n| Employment | 2.271.969 | 2.271.969 | 0 | 0 |\n| Accessions | 7.153 | 7.153 | 0 | 43 |\n| Separations | 24.088 | 24.088 | 0 | 61 |\n\n`mart.workforce_monthly` có 114 nhóm và `mart.personnel_flows_monthly` có 88 nhóm trong lượt chạy tháng 04. K01/K06/K07 khớp tổng nguồn tại SQL. Các kết quả này do TV3 chạy; xác nhận SQL–DAX và review độc lập đang chờ TV4/TV5.\n\nĐã chạy lại bằng mã tại commit `36c50ad71024f356d4c9ed944377e623c217639f`. J01/J02 của cả ba file ghi SKIPPED, rebuild model giữ nguyên tổng và J06 có 18 phép kiểm SQL PASS. Ba dòng đối soát DAX giữ trạng thái PENDING. [Bằng chứng chạy lại](../evidence/TV3_week2/05_repeat_pipeline.txt) và CSV log ghi run_id cùng code version.\n\nKiểm hồi quy dùng dữ liệu tổng hợp và database riêng đã PASS các trường hợp lookup agency trùng/khác nhãn được chuyển Unknown, giữ kỳ khác khi build lại, chạy lại model giữ tổng số, count lỗi chặn build và bảo toàn Mart trước đó. Test nguồn cũng PASS rerun SKIPPED, file thiếu, checksum sai, sai version trong manifest, COPY lỗi rollback và audit FAIL còn tồn tại. [Bằng chứng regression](../evidence/TV3_week2/04_model_regression.txt) phân biệt các fixture với lượt chạy dữ liệu thật.\n\n[Đối soát trực tiếp Parquet–ODS](../evidence/TV3_week2/07_source_direct_crosscheck.txt) khớp trên cả ba file về tổng dòng, `count`, NULL/rỗng/REDACTED ở pay, mã nghề có số 0 đầu và số dòng khác kỳ. Script tái hiện nằm trong [gói bằng chứng](../evidence/TV3_week2/reconcile_sources.py). Đây là phép kiểm TV3 thực hiện để TV5 tiếp tục replay độc lập.\n\nSeparations đã được bổ sung vào prototype tuần 1 với 24.088 dòng, có [log mới riêng](TV3_week2_prototype_log.csv) và [đầu ra chạy](../evidence/TV3_week2/03_separations_prototype.txt). Hồ sơ tuần 1 được giữ theo lượt chạy cũ.\n\nĐã tạo `workforce_g2_transfer`, dump chuyển riêng tại `db_dumps/workforce_g2.dump` và kiểm restore trên Mac vào `workforce_g2_restore_check`. Bản chuyển có 3 dòng month, 123 dòng agency, 14 dòng category, 114 dòng workforce Mart và 88 dòng flows Mart. K01/K06/K07 sau restore lần lượt là 2.271.969, 7.153 và 24.088. [Bằng chứng copy/restore và SHA-256 dump](../evidence/TV3_week2/06_transfer_restore.txt) cùng [SQL KPI](../evidence/TV3_week2/02_sql_kpi.txt) phục vụ TV4/TV5 kiểm lại. TV4 vẫn cần tự restore trên Windows và chạy Power BI.\n\n**Bổ sung bàn giao ngày 23/11/2026.** Bản dump đã tạo trước đó nằm trong thư mục local bị Git bỏ qua nên TV4 chưa nhận được khi clone nhánh. Đã bổ sung [workforce_g2.dump](../handoff/TV3_G2/workforce_g2.dump), [checksum](../handoff/TV3_G2/workforce_g2.dump.sha256) và [hướng dẫn restore trên Windows](../handoff/TV3_G2/README.md) vào nhánh để TV4 tải trực tiếp.\n\nPhần agency/category trong DW dùng lookup dẫn xuất TV2 đã gate READY, kèm Unknown và mã gốc. Trạng thái xác minh miền mã vẫn PARTIAL. Mô hình thực thi hiện tại giữ grain một dòng nguồn cho từng Fact và phạm vi Dimension theo tháng. TV4 cần duyệt các quyết định này khi giao bus matrix/catalog.\n\n**Giới hạn agency cần TV2/TV4 review.** Có 206.687 dòng Employment, 1.591 dòng Accessions và 1.936 dòng Separations vào nhóm agency Unknown vì khóa chưa có một nhãn READY trong lookup TV2 theo kỳ. Tổng toàn kỳ vẫn được giữ. Bộ lọc agency dùng nhãn Dimension chỉ tách được các nhóm đã qua gate; phần Unknown cần đối chiếu mã gốc ở ODS/Fact và xử lý trước khi kết luận theo từng agency.\n\n**Giới hạn grain Mart.** Hai Mart chỉ hỗ trợ tháng/cơ quan. `dim_action_category` có trong dump để review miền mã; Mart không có category key nên chưa hỗ trợ slicer category. TV4 cần thống nhất grain và bảng tổng hợp bổ sung trước khi triển khai phân tích category.\n\n## Bổ sung khả năng replay ngày 23/11/2026\n\nPipeline có `--report-dir`, giữ mặc định `reports/` và cho TV5 ghi riêng dưới `.qa/`. `--database`/`--raw-dir` ưu tiên CLI, rồi `PGDATABASE`/`RAW_DATA_DIR` trong `.env`, cuối cùng dùng mặc định cũ. Đường dẫn tương đối tính từ thư mục chạy. J06 chặn tháng thiếu bất kỳ family active/LOADED nào, ghi CSV và audit FAIL. Trình đối soát trực tiếp từ chối tháng không hợp lệ hoặc inventory không đủ ba family trước khi kết luận thành công.\n\nCác CSV và bằng chứng lượt bàn giao cũ được giữ nguyên. J06 mới bổ sung ba phép kiểm coverage, do đó lượt đạt có **21 PASS + 3 PENDING DAX** thay cho 18 PASS + 3 PENDING trong bằng chứng cũ. [Regression replay](../tests/g2_replay_checks.py) kiểm các nhánh lỗi và ưu tiên cấu hình; bằng chứng sửa đổi được lưu riêng trong [09_replay_hardening.txt](../evidence/TV3_week2/09_replay_hardening.txt).\n\n## Đầu vào và người nhận tiếp theo\n\n- **TV4** cung cấp `docs/09_bus_matrix.md`, `docs/08_dimension_catalog.csv` hoặc bản bàn giao theo commit. Review thiết kế SQL, tự SELECT Mart và tạo PBIX trên Windows. Cần ghi SQL và DAX cùng bộ lọc tháng/agency.\n- **TV5** replay nguồn, DDL và ETL trên môi trường riêng. Review checksum, row reconciliation, lineage, lookup không nhân dòng, chạy lại và rollback. Sau đó kiểm KPI SQL–DAX và ghi kết luận G2 độc lập.\n- **TV2** đối chiếu các trường mapping với DDL và review các nhãn PARTIAL/REVIEW, gồm Unknown của agency/subelement theo kỳ.\n- **TV1** điều phối reviewer và kết luận cổng G2 theo bằng chứng của TV4/TV5.\n\nTrạng thái này ghi sản phẩm và phần phụ thuộc của TV3. Mục DONE cần có reviewer cùng kết luận PASS thực tế của nhóm.\n"
    },
    {
      "id": "g3",
      "title": "Bàn giao kỹ thuật G3 của TV3",
      "path": "reports/TV3_week3_summary.md",
      "meaning": "Full baseline, rerun và các giới hạn; chưa chốt nghiệm thu G3.",
      "sha256": "4ce867928b665f7d778c85f94e9dd3eb3c596923fb79ee07f7b3263d3537982c",
      "text": "# Bàn giao tuần 3 của TV3\n\n**REVIEW phần kỹ thuật TV3; G3 chưa được nghiệm thu.** Đã nạp thật đủ 12 Parquet tháng 03–06/2025, build ba Fact và hai Mart theo grain tháng/cơ quan. Mô hình vẫn PROPOSED chờ TV4; Windows/PBIX/SQL–DAX và QA độc lập chờ TV4/TV5.\n\nNhánh `tv3/g3-full-pipeline` kế thừa G2 commit `3b30235`, PR G2 #43 chưa merge tại lúc tạo nhánh. [Runbook G3](../docs/TV3_week3_runbook.md), [quyết định mô hình](../docs/TV3_g3_model_review.md) và [sơ đồ](../diagrams/10_g3_full_pipeline.svg) ghi scope/dependency. Kế hoạch nguồn: Ke_hoach_Tuan_3_TV3_Nhom13.docx, phiên bản 1.0 ngày 23/11/2026.\n\n| Task | Trạng thái | Sản phẩm thực chạy |\n| --- | --- | --- |\n| L3-10 | REVIEW | 12 file Source=Staging=ODS; [counts](week3/07_file_counts.csv), [audit](week3/07_load_log.csv), [before–after](week3/07_before_after.csv) |\n| L3-11 | REVIEW thực thi; model PROPOSED | 3 Fact, khóa/FK/time roles, [catalog quan sát](week3/08_dimension_observed.csv), [quality checks](week3/09_quality_checks.csv) |\n| L3-12 | REVIEW tháng/cơ quan | Workforce Mart 510 nhóm và flows Mart 361 nhóm đủ bốn kỳ; Mart category (D2) 1697 nhóm; Mart K10 104 dòng; [KPI SQL](week3/05_kpi_monthly.csv); nghề/địa điểm/cấp bậc chờ TV2 audit |\n| L3-13 | REVIEW tự kiểm | [J06](week3/07_reconciliation.csv), [rerun May](week3/TV3_week3_rerun_results.csv), [failure tests](../evidence/TV3_week3/02_source_regression.txt); TV5 độc lập chờ xác nhận |\n\n| Tháng | Employment | Accessions | Separations | K02 | K08 |\n| --- | ---: | ---: | ---: | ---: | ---: |\n| 202503 | 2289192 | 4862 | 22061 | NULL | -17199 |\n| 202504 | 2271969 | 7153 | 24088 | -17223 | -16935 |\n| 202505 | 2255056 | 8813 | 26415 | -16913 | -17602 |\n| 202506 | 2241780 | 9954 | 19947 | -13276 | -9993 |\n\nTổng dòng Fact: Employment 9,057,997; Accessions 30,782; Separations 92,511. Tổng 9,181,290 bản ghi qua các kỳ, không phải số người duy nhất.\n\n**Kiểm chứng:** 84 J06 PASS + 12 DAX PENDING; 152 kiểm raw/ODS, ordinal, time role và FK PASS. Giữ 593 event khác kỳ (269 Accessions, 324 Separations), riêng May 107. PK/UNIQUE/FK đều validated; lookup không nhân/mất dòng. [Chất lượng theo file và Unknown](week3/09_source_quality.csv) ghi số thực đo.\n\n**Rerun May thật:** ba file được J00 kiểm lại, sáu J01/J02 SKIPPED, J03–J05 rebuild May rồi J06 đủ bốn kỳ. Cả 17 bảng có cùng count/digest trước–sau, gồm stable Dim keys và Fact/Mart mọi tháng; source identity toàn baseline giữ nguyên. Audit được thêm run mới. Mã/cột/thứ tự digest ghi trong runbook. Không gọi nhánh skip là đã thử replacement.\n\nDimension thực đo: dw.dim_month = 9 dòng, dw.dim_agency = 521 dòng, dw.dim_action_category = 53 dòng. Unknown key=0; nhãn dẫn xuất PARTIAL, riêng 28 khóa Agency–tháng TV2 đã duyệt nhãn EHRI là REVIEWED_TV2; Agency Unknown = 0 dòng trên 12 file. Các tháng hiệu lực ngoài bốn kỳ vẫn có Dimension; không cắt event.\n\n**Bàn giao TV4:** [workforce_g3.dump](../handoff/TV3_G3/workforce_g3.dump), [SHA-256](../handoff/TV3_G3/workforce_g3.dump.sha256) và [lệnh restore](../handoff/TV3_G3/README.md) đã có trong repo; ba Dimension và hai Mart; [bằng chứng chuyển/restore](../evidence/TV3_week3/06_transfer_restore.txt) ghi SHA-256, 9/493/53/486/340 dòng và KPI cả bốn kỳ. Đã so toàn bộ nội dung bảng sau restore trên PostgreSQL 18 cùng máy; Windows và Power BI chưa chạy. Raw/config và dump cục bộ không commit; ngoại lệ đúng bản aggregate G3 đã kiểm trong handoff/TV3_G3/.\n\n**Kiểm thử lỗi:** fixture QA kiểm file thiếu, checksum/version/hash thay dưới cùng tên, schema không hỗ trợ, lỗi COPY giữa transaction, rollback và audit FAIL; model chặn count != 1 và giữ Mart cũ. Test mới phát hiện thay đổi trường nghiệp vụ dù tổng không đổi. Không sửa raw thật; replacement thành công với file republish thật NOT_TESTED.\n\nGiữ nguyên byte của 20 báo cáo G2. CSV G3 ở reports/week3; QA riêng dùng --report-dir .qa/TV5_G3/<run>. [Run manifest](week3/run_manifest.json) ghi code/inventory SHA-256 và thời gian; lượt full chạy trên working tree có hash mã chính xác để đối chiếu commit sau.\n\n**Nhận xét:** phần TV3 có đủ dữ liệu, code, log, SQL và lệnh replay để gửi review. Chưa có căn cứ ghi G3 DONE/PASS: TV4 còn duyệt catalog/grain/nhận Mart và TV5 còn kết luận độc lập. Chi tiết và owner trong [danh sách còn mở](TV3_week3_open_items.csv). Các ID G3-Dxx là mục theo dõi nội bộ, không phải số issue GitHub.\n\nTracker L3-10…13 và H07 chỉ chuyển REVIEW; 100% là tự báo phần kỹ thuật đã nộp, kết quả review vẫn CHUA_REVIEW và nghiệm thu vẫn 0. TV1 điền lịch/chốt G3. [Hồ sơ bằng chứng](../evidence/TV3_week3/) có regression, full run, SQL và restore; người nhận tự ghi actual và phạm vi đã chạy, không chép kết luận TV3 thành QA độc lập.\n\n[Nhận xét lại theo từng mục kế hoạch](../evidence/TV3_week3/10_final_review.md) đối chiếu T01–T09, L3-10…13, H07 và các giới hạn còn mở trước khi đẩy repo.\n"
    },
    {
      "id": "recon",
      "title": "Đối soát SQL/DAX G3",
      "path": "reports/week3/07_reconciliation.csv",
      "meaning": "Phân biệt PASS SQL do TV3 chạy và DAX còn PENDING.",
      "sha256": "f81c7a39e09a397e445084dea994e4f20172421379d931ef4eb3ac7eed21a505",
      "text": "family,report_month,file_id,check,expected,actual,status,reviewer,test_id,input_version,layer_table,grain_filter,delta,evidence,tested_at\nemployment,202503,1,active_loaded_sources,1,1,PASS,TV3; PENDING TV5,T01/T02/T05,v4:75f9cb39d89600f61d8469749f60c5e84a9bf1d53d53f8c40369f6f65c0d4058,active_loaded_sources,employment/report_month=202503/active LOADED,0,monthly/202503/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\naccessions,202503,2,active_loaded_sources,1,1,PASS,TV3; PENDING TV5,T01/T02/T05,v5:71b9eee724556594cc11c284ade80200aff9a8cccb2b722e795c8d750c9b5245,active_loaded_sources,accessions/report_month=202503/active LOADED,0,monthly/202503/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nseparations,202503,3,active_loaded_sources,1,1,PASS,TV3; PENDING TV5,T01/T02/T05,v5:060843bfc41a3cf8dfb36f254e25e303fb912563253ff7cf78ec956aa505701a,active_loaded_sources,separations/report_month=202503/active LOADED,0,monthly/202503/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nemployment,202503,1,staging_rows,2289192,2289192,PASS,TV3; PENDING TV5,T01/T02/T05,v4:75f9cb39d89600f61d8469749f60c5e84a9bf1d53d53f8c40369f6f65c0d4058,staging_rows,employment/report_month=202503/active LOADED,0,monthly/202503/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nemployment,202503,1,ods_rows,2289192,2289192,PASS,TV3; PENDING TV5,T01/T02/T05,v4:75f9cb39d89600f61d8469749f60c5e84a9bf1d53d53f8c40369f6f65c0d4058,ods_rows,employment/report_month=202503/active LOADED,0,monthly/202503/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nemployment,202503,1,dw_rows,2289192,2289192,PASS,TV3; PENDING TV5,T01/T02/T05,v4:75f9cb39d89600f61d8469749f60c5e84a9bf1d53d53f8c40369f6f65c0d4058,dw_rows,employment/report_month=202503/active LOADED,0,monthly/202503/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nemployment,202503,1,ods_fact_lineage_differences,0,0,PASS,TV3; PENDING TV5,T01/T02/T05,v4:75f9cb39d89600f61d8469749f60c5e84a9bf1d53d53f8c40369f6f65c0d4058,ods_fact_lineage_differences,employment/report_month=202503/active LOADED,0,monthly/202503/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nemployment,202503,1,fact_measure,2289192,2289192,PASS,TV3; PENDING TV5,T01/T02/T05,v4:75f9cb39d89600f61d8469749f60c5e84a9bf1d53d53f8c40369f6f65c0d4058,fact_measure,employment/report_month=202503/active LOADED,0,monthly/202503/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nemployment,202503,1,mart_measure,2289192,2289192,PASS,TV3; PENDING TV5,T01/T02/T05,v4:75f9cb39d89600f61d8469749f60c5e84a9bf1d53d53f8c40369f6f65c0d4058,mart_measure,employment/report_month=202503/active LOADED,0,monthly/202503/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nemployment,202503,1,powerbi_dax,2289192,,PENDING,PENDING TV4/TV5,T09,v4:75f9cb39d89600f61d8469749f60c5e84a9bf1d53d53f8c40369f6f65c0d4058,powerbi_dax,employment/report_month=202503/active LOADED,,monthly/202503/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\naccessions,202503,2,staging_rows,4862,4862,PASS,TV3; PENDING TV5,T01/T02/T05,v5:71b9eee724556594cc11c284ade80200aff9a8cccb2b722e795c8d750c9b5245,staging_rows,accessions/report_month=202503/active LOADED,0,monthly/202503/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\naccessions,202503,2,ods_rows,4862,4862,PASS,TV3; PENDING TV5,T01/T02/T05,v5:71b9eee724556594cc11c284ade80200aff9a8cccb2b722e795c8d750c9b5245,ods_rows,accessions/report_month=202503/active LOADED,0,monthly/202503/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\naccessions,202503,2,dw_rows,4862,4862,PASS,TV3; PENDING TV5,T01/T02/T05,v5:71b9eee724556594cc11c284ade80200aff9a8cccb2b722e795c8d750c9b5245,dw_rows,accessions/report_month=202503/active LOADED,0,monthly/202503/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\naccessions,202503,2,ods_fact_lineage_differences,0,0,PASS,TV3; PENDING TV5,T01/T02/T05,v5:71b9eee724556594cc11c284ade80200aff9a8cccb2b722e795c8d750c9b5245,ods_fact_lineage_differences,accessions/report_month=202503/active LOADED,0,monthly/202503/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\naccessions,202503,2,fact_measure,4862,4862,PASS,TV3; PENDING TV5,T01/T02/T05,v5:71b9eee724556594cc11c284ade80200aff9a8cccb2b722e795c8d750c9b5245,fact_measure,accessions/report_month=202503/active LOADED,0,monthly/202503/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\naccessions,202503,2,mart_measure,4862,4862,PASS,TV3; PENDING TV5,T01/T02/T05,v5:71b9eee724556594cc11c284ade80200aff9a8cccb2b722e795c8d750c9b5245,mart_measure,accessions/report_month=202503/active LOADED,0,monthly/202503/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\naccessions,202503,2,powerbi_dax,4862,,PENDING,PENDING TV4/TV5,T09,v5:71b9eee724556594cc11c284ade80200aff9a8cccb2b722e795c8d750c9b5245,powerbi_dax,accessions/report_month=202503/active LOADED,,monthly/202503/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nseparations,202503,3,staging_rows,22061,22061,PASS,TV3; PENDING TV5,T01/T02/T05,v5:060843bfc41a3cf8dfb36f254e25e303fb912563253ff7cf78ec956aa505701a,staging_rows,separations/report_month=202503/active LOADED,0,monthly/202503/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nseparations,202503,3,ods_rows,22061,22061,PASS,TV3; PENDING TV5,T01/T02/T05,v5:060843bfc41a3cf8dfb36f254e25e303fb912563253ff7cf78ec956aa505701a,ods_rows,separations/report_month=202503/active LOADED,0,monthly/202503/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nseparations,202503,3,dw_rows,22061,22061,PASS,TV3; PENDING TV5,T01/T02/T05,v5:060843bfc41a3cf8dfb36f254e25e303fb912563253ff7cf78ec956aa505701a,dw_rows,separations/report_month=202503/active LOADED,0,monthly/202503/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nseparations,202503,3,ods_fact_lineage_differences,0,0,PASS,TV3; PENDING TV5,T01/T02/T05,v5:060843bfc41a3cf8dfb36f254e25e303fb912563253ff7cf78ec956aa505701a,ods_fact_lineage_differences,separations/report_month=202503/active LOADED,0,monthly/202503/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nseparations,202503,3,fact_measure,22061,22061,PASS,TV3; PENDING TV5,T01/T02/T05,v5:060843bfc41a3cf8dfb36f254e25e303fb912563253ff7cf78ec956aa505701a,fact_measure,separations/report_month=202503/active LOADED,0,monthly/202503/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nseparations,202503,3,mart_measure,22061,22061,PASS,TV3; PENDING TV5,T01/T02/T05,v5:060843bfc41a3cf8dfb36f254e25e303fb912563253ff7cf78ec956aa505701a,mart_measure,separations/report_month=202503/active LOADED,0,monthly/202503/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nseparations,202503,3,powerbi_dax,22061,,PENDING,PENDING TV4/TV5,T09,v5:060843bfc41a3cf8dfb36f254e25e303fb912563253ff7cf78ec956aa505701a,powerbi_dax,separations/report_month=202503/active LOADED,,monthly/202503/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nemployment,202504,4,active_loaded_sources,1,1,PASS,TV3; PENDING TV5,T01/T02/T05,v4:d0bfcf7158fbd552469ec2f8df84cb0ec12c51578e6c571aa21d7c32fe203e72,active_loaded_sources,employment/report_month=202504/active LOADED,0,monthly/202504/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\naccessions,202504,5,active_loaded_sources,1,1,PASS,TV3; PENDING TV5,T01/T02/T05,v5:933b33c65b2553867efce924cfe87696ba5152c25d0861b5f1cb085481da72fa,active_loaded_sources,accessions/report_month=202504/active LOADED,0,monthly/202504/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nseparations,202504,6,active_loaded_sources,1,1,PASS,TV3; PENDING TV5,T01/T02/T05,v5:b34e3a68ddd28c912f8bcbd961b3da914d6ca7e94ed20523b364f929bf9c0c5c,active_loaded_sources,separations/report_month=202504/active LOADED,0,monthly/202504/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nemployment,202504,4,staging_rows,2271969,2271969,PASS,TV3; PENDING TV5,T01/T02/T05,v4:d0bfcf7158fbd552469ec2f8df84cb0ec12c51578e6c571aa21d7c32fe203e72,staging_rows,employment/report_month=202504/active LOADED,0,monthly/202504/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nemployment,202504,4,ods_rows,2271969,2271969,PASS,TV3; PENDING TV5,T01/T02/T05,v4:d0bfcf7158fbd552469ec2f8df84cb0ec12c51578e6c571aa21d7c32fe203e72,ods_rows,employment/report_month=202504/active LOADED,0,monthly/202504/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nemployment,202504,4,dw_rows,2271969,2271969,PASS,TV3; PENDING TV5,T01/T02/T05,v4:d0bfcf7158fbd552469ec2f8df84cb0ec12c51578e6c571aa21d7c32fe203e72,dw_rows,employment/report_month=202504/active LOADED,0,monthly/202504/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nemployment,202504,4,ods_fact_lineage_differences,0,0,PASS,TV3; PENDING TV5,T01/T02/T05,v4:d0bfcf7158fbd552469ec2f8df84cb0ec12c51578e6c571aa21d7c32fe203e72,ods_fact_lineage_differences,employment/report_month=202504/active LOADED,0,monthly/202504/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nemployment,202504,4,fact_measure,2271969,2271969,PASS,TV3; PENDING TV5,T01/T02/T05,v4:d0bfcf7158fbd552469ec2f8df84cb0ec12c51578e6c571aa21d7c32fe203e72,fact_measure,employment/report_month=202504/active LOADED,0,monthly/202504/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nemployment,202504,4,mart_measure,2271969,2271969,PASS,TV3; PENDING TV5,T01/T02/T05,v4:d0bfcf7158fbd552469ec2f8df84cb0ec12c51578e6c571aa21d7c32fe203e72,mart_measure,employment/report_month=202504/active LOADED,0,monthly/202504/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nemployment,202504,4,powerbi_dax,2271969,,PENDING,PENDING TV4/TV5,T09,v4:d0bfcf7158fbd552469ec2f8df84cb0ec12c51578e6c571aa21d7c32fe203e72,powerbi_dax,employment/report_month=202504/active LOADED,,monthly/202504/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\naccessions,202504,5,staging_rows,7153,7153,PASS,TV3; PENDING TV5,T01/T02/T05,v5:933b33c65b2553867efce924cfe87696ba5152c25d0861b5f1cb085481da72fa,staging_rows,accessions/report_month=202504/active LOADED,0,monthly/202504/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\naccessions,202504,5,ods_rows,7153,7153,PASS,TV3; PENDING TV5,T01/T02/T05,v5:933b33c65b2553867efce924cfe87696ba5152c25d0861b5f1cb085481da72fa,ods_rows,accessions/report_month=202504/active LOADED,0,monthly/202504/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\naccessions,202504,5,dw_rows,7153,7153,PASS,TV3; PENDING TV5,T01/T02/T05,v5:933b33c65b2553867efce924cfe87696ba5152c25d0861b5f1cb085481da72fa,dw_rows,accessions/report_month=202504/active LOADED,0,monthly/202504/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\naccessions,202504,5,ods_fact_lineage_differences,0,0,PASS,TV3; PENDING TV5,T01/T02/T05,v5:933b33c65b2553867efce924cfe87696ba5152c25d0861b5f1cb085481da72fa,ods_fact_lineage_differences,accessions/report_month=202504/active LOADED,0,monthly/202504/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\naccessions,202504,5,fact_measure,7153,7153,PASS,TV3; PENDING TV5,T01/T02/T05,v5:933b33c65b2553867efce924cfe87696ba5152c25d0861b5f1cb085481da72fa,fact_measure,accessions/report_month=202504/active LOADED,0,monthly/202504/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\naccessions,202504,5,mart_measure,7153,7153,PASS,TV3; PENDING TV5,T01/T02/T05,v5:933b33c65b2553867efce924cfe87696ba5152c25d0861b5f1cb085481da72fa,mart_measure,accessions/report_month=202504/active LOADED,0,monthly/202504/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\naccessions,202504,5,powerbi_dax,7153,,PENDING,PENDING TV4/TV5,T09,v5:933b33c65b2553867efce924cfe87696ba5152c25d0861b5f1cb085481da72fa,powerbi_dax,accessions/report_month=202504/active LOADED,,monthly/202504/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nseparations,202504,6,staging_rows,24088,24088,PASS,TV3; PENDING TV5,T01/T02/T05,v5:b34e3a68ddd28c912f8bcbd961b3da914d6ca7e94ed20523b364f929bf9c0c5c,staging_rows,separations/report_month=202504/active LOADED,0,monthly/202504/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nseparations,202504,6,ods_rows,24088,24088,PASS,TV3; PENDING TV5,T01/T02/T05,v5:b34e3a68ddd28c912f8bcbd961b3da914d6ca7e94ed20523b364f929bf9c0c5c,ods_rows,separations/report_month=202504/active LOADED,0,monthly/202504/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nseparations,202504,6,dw_rows,24088,24088,PASS,TV3; PENDING TV5,T01/T02/T05,v5:b34e3a68ddd28c912f8bcbd961b3da914d6ca7e94ed20523b364f929bf9c0c5c,dw_rows,separations/report_month=202504/active LOADED,0,monthly/202504/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nseparations,202504,6,ods_fact_lineage_differences,0,0,PASS,TV3; PENDING TV5,T01/T02/T05,v5:b34e3a68ddd28c912f8bcbd961b3da914d6ca7e94ed20523b364f929bf9c0c5c,ods_fact_lineage_differences,separations/report_month=202504/active LOADED,0,monthly/202504/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nseparations,202504,6,fact_measure,24088,24088,PASS,TV3; PENDING TV5,T01/T02/T05,v5:b34e3a68ddd28c912f8bcbd961b3da914d6ca7e94ed20523b364f929bf9c0c5c,fact_measure,separations/report_month=202504/active LOADED,0,monthly/202504/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nseparations,202504,6,mart_measure,24088,24088,PASS,TV3; PENDING TV5,T01/T02/T05,v5:b34e3a68ddd28c912f8bcbd961b3da914d6ca7e94ed20523b364f929bf9c0c5c,mart_measure,separations/report_month=202504/active LOADED,0,monthly/202504/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nseparations,202504,6,powerbi_dax,24088,,PENDING,PENDING TV4/TV5,T09,v5:b34e3a68ddd28c912f8bcbd961b3da914d6ca7e94ed20523b364f929bf9c0c5c,powerbi_dax,separations/report_month=202504/active LOADED,,monthly/202504/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nemployment,202505,7,active_loaded_sources,1,1,PASS,TV3; PENDING TV5,T01/T02/T05,v4:85b6acf57897fc3ee2b707cc680c0e28dc0237d4458b91e35e4fd2ba9e9c7933,active_loaded_sources,employment/report_month=202505/active LOADED,0,monthly/202505/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\naccessions,202505,8,active_loaded_sources,1,1,PASS,TV3; PENDING TV5,T01/T02/T05,v5:a5fdde8b4cec21d42f7381540aa243401797809b2efad6cddbd562d03fe99c4d,active_loaded_sources,accessions/report_month=202505/active LOADED,0,monthly/202505/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nseparations,202505,9,active_loaded_sources,1,1,PASS,TV3; PENDING TV5,T01/T02/T05,v5:fdff45b1db43d8f76fb49a41950c46c2386f687c85326eb70281401370f891e0,active_loaded_sources,separations/report_month=202505/active LOADED,0,monthly/202505/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nemployment,202505,7,staging_rows,2255056,2255056,PASS,TV3; PENDING TV5,T01/T02/T05,v4:85b6acf57897fc3ee2b707cc680c0e28dc0237d4458b91e35e4fd2ba9e9c7933,staging_rows,employment/report_month=202505/active LOADED,0,monthly/202505/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nemployment,202505,7,ods_rows,2255056,2255056,PASS,TV3; PENDING TV5,T01/T02/T05,v4:85b6acf57897fc3ee2b707cc680c0e28dc0237d4458b91e35e4fd2ba9e9c7933,ods_rows,employment/report_month=202505/active LOADED,0,monthly/202505/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nemployment,202505,7,dw_rows,2255056,2255056,PASS,TV3; PENDING TV5,T01/T02/T05,v4:85b6acf57897fc3ee2b707cc680c0e28dc0237d4458b91e35e4fd2ba9e9c7933,dw_rows,employment/report_month=202505/active LOADED,0,monthly/202505/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nemployment,202505,7,ods_fact_lineage_differences,0,0,PASS,TV3; PENDING TV5,T01/T02/T05,v4:85b6acf57897fc3ee2b707cc680c0e28dc0237d4458b91e35e4fd2ba9e9c7933,ods_fact_lineage_differences,employment/report_month=202505/active LOADED,0,monthly/202505/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nemployment,202505,7,fact_measure,2255056,2255056,PASS,TV3; PENDING TV5,T01/T02/T05,v4:85b6acf57897fc3ee2b707cc680c0e28dc0237d4458b91e35e4fd2ba9e9c7933,fact_measure,employment/report_month=202505/active LOADED,0,monthly/202505/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nemployment,202505,7,mart_measure,2255056,2255056,PASS,TV3; PENDING TV5,T01/T02/T05,v4:85b6acf57897fc3ee2b707cc680c0e28dc0237d4458b91e35e4fd2ba9e9c7933,mart_measure,employment/report_month=202505/active LOADED,0,monthly/202505/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nemployment,202505,7,powerbi_dax,2255056,,PENDING,PENDING TV4/TV5,T09,v4:85b6acf57897fc3ee2b707cc680c0e28dc0237d4458b91e35e4fd2ba9e9c7933,powerbi_dax,employment/report_month=202505/active LOADED,,monthly/202505/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\naccessions,202505,8,staging_rows,8813,8813,PASS,TV3; PENDING TV5,T01/T02/T05,v5:a5fdde8b4cec21d42f7381540aa243401797809b2efad6cddbd562d03fe99c4d,staging_rows,accessions/report_month=202505/active LOADED,0,monthly/202505/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\naccessions,202505,8,ods_rows,8813,8813,PASS,TV3; PENDING TV5,T01/T02/T05,v5:a5fdde8b4cec21d42f7381540aa243401797809b2efad6cddbd562d03fe99c4d,ods_rows,accessions/report_month=202505/active LOADED,0,monthly/202505/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\naccessions,202505,8,dw_rows,8813,8813,PASS,TV3; PENDING TV5,T01/T02/T05,v5:a5fdde8b4cec21d42f7381540aa243401797809b2efad6cddbd562d03fe99c4d,dw_rows,accessions/report_month=202505/active LOADED,0,monthly/202505/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\naccessions,202505,8,ods_fact_lineage_differences,0,0,PASS,TV3; PENDING TV5,T01/T02/T05,v5:a5fdde8b4cec21d42f7381540aa243401797809b2efad6cddbd562d03fe99c4d,ods_fact_lineage_differences,accessions/report_month=202505/active LOADED,0,monthly/202505/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\naccessions,202505,8,fact_measure,8813,8813,PASS,TV3; PENDING TV5,T01/T02/T05,v5:a5fdde8b4cec21d42f7381540aa243401797809b2efad6cddbd562d03fe99c4d,fact_measure,accessions/report_month=202505/active LOADED,0,monthly/202505/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\naccessions,202505,8,mart_measure,8813,8813,PASS,TV3; PENDING TV5,T01/T02/T05,v5:a5fdde8b4cec21d42f7381540aa243401797809b2efad6cddbd562d03fe99c4d,mart_measure,accessions/report_month=202505/active LOADED,0,monthly/202505/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\naccessions,202505,8,powerbi_dax,8813,,PENDING,PENDING TV4/TV5,T09,v5:a5fdde8b4cec21d42f7381540aa243401797809b2efad6cddbd562d03fe99c4d,powerbi_dax,accessions/report_month=202505/active LOADED,,monthly/202505/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nseparations,202505,9,staging_rows,26415,26415,PASS,TV3; PENDING TV5,T01/T02/T05,v5:fdff45b1db43d8f76fb49a41950c46c2386f687c85326eb70281401370f891e0,staging_rows,separations/report_month=202505/active LOADED,0,monthly/202505/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nseparations,202505,9,ods_rows,26415,26415,PASS,TV3; PENDING TV5,T01/T02/T05,v5:fdff45b1db43d8f76fb49a41950c46c2386f687c85326eb70281401370f891e0,ods_rows,separations/report_month=202505/active LOADED,0,monthly/202505/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nseparations,202505,9,dw_rows,26415,26415,PASS,TV3; PENDING TV5,T01/T02/T05,v5:fdff45b1db43d8f76fb49a41950c46c2386f687c85326eb70281401370f891e0,dw_rows,separations/report_month=202505/active LOADED,0,monthly/202505/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nseparations,202505,9,ods_fact_lineage_differences,0,0,PASS,TV3; PENDING TV5,T01/T02/T05,v5:fdff45b1db43d8f76fb49a41950c46c2386f687c85326eb70281401370f891e0,ods_fact_lineage_differences,separations/report_month=202505/active LOADED,0,monthly/202505/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nseparations,202505,9,fact_measure,26415,26415,PASS,TV3; PENDING TV5,T01/T02/T05,v5:fdff45b1db43d8f76fb49a41950c46c2386f687c85326eb70281401370f891e0,fact_measure,separations/report_month=202505/active LOADED,0,monthly/202505/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nseparations,202505,9,mart_measure,26415,26415,PASS,TV3; PENDING TV5,T01/T02/T05,v5:fdff45b1db43d8f76fb49a41950c46c2386f687c85326eb70281401370f891e0,mart_measure,separations/report_month=202505/active LOADED,0,monthly/202505/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nseparations,202505,9,powerbi_dax,26415,,PENDING,PENDING TV4/TV5,T09,v5:fdff45b1db43d8f76fb49a41950c46c2386f687c85326eb70281401370f891e0,powerbi_dax,separations/report_month=202505/active LOADED,,monthly/202505/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nemployment,202506,10,active_loaded_sources,1,1,PASS,TV3; PENDING TV5,T01/T02/T05,v4:7175959b3a5fdf059baf80597699a16f3e15a4038414f78399cb543852161fd4,active_loaded_sources,employment/report_month=202506/active LOADED,0,monthly/202506/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\naccessions,202506,11,active_loaded_sources,1,1,PASS,TV3; PENDING TV5,T01/T02/T05,v5:7e8456a8b5b8313d5e1763ca5cd685ed7521148c3086298283da900d971ccfab,active_loaded_sources,accessions/report_month=202506/active LOADED,0,monthly/202506/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nseparations,202506,12,active_loaded_sources,1,1,PASS,TV3; PENDING TV5,T01/T02/T05,v5:ae9a452de467c9e144236743b533d1dbc5fc81f3b6f345bce14f94eb76cf423e,active_loaded_sources,separations/report_month=202506/active LOADED,0,monthly/202506/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nemployment,202506,10,staging_rows,2241780,2241780,PASS,TV3; PENDING TV5,T01/T02/T05,v4:7175959b3a5fdf059baf80597699a16f3e15a4038414f78399cb543852161fd4,staging_rows,employment/report_month=202506/active LOADED,0,monthly/202506/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nemployment,202506,10,ods_rows,2241780,2241780,PASS,TV3; PENDING TV5,T01/T02/T05,v4:7175959b3a5fdf059baf80597699a16f3e15a4038414f78399cb543852161fd4,ods_rows,employment/report_month=202506/active LOADED,0,monthly/202506/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nemployment,202506,10,dw_rows,2241780,2241780,PASS,TV3; PENDING TV5,T01/T02/T05,v4:7175959b3a5fdf059baf80597699a16f3e15a4038414f78399cb543852161fd4,dw_rows,employment/report_month=202506/active LOADED,0,monthly/202506/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nemployment,202506,10,ods_fact_lineage_differences,0,0,PASS,TV3; PENDING TV5,T01/T02/T05,v4:7175959b3a5fdf059baf80597699a16f3e15a4038414f78399cb543852161fd4,ods_fact_lineage_differences,employment/report_month=202506/active LOADED,0,monthly/202506/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nemployment,202506,10,fact_measure,2241780,2241780,PASS,TV3; PENDING TV5,T01/T02/T05,v4:7175959b3a5fdf059baf80597699a16f3e15a4038414f78399cb543852161fd4,fact_measure,employment/report_month=202506/active LOADED,0,monthly/202506/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nemployment,202506,10,mart_measure,2241780,2241780,PASS,TV3; PENDING TV5,T01/T02/T05,v4:7175959b3a5fdf059baf80597699a16f3e15a4038414f78399cb543852161fd4,mart_measure,employment/report_month=202506/active LOADED,0,monthly/202506/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nemployment,202506,10,powerbi_dax,2241780,,PENDING,PENDING TV4/TV5,T09,v4:7175959b3a5fdf059baf80597699a16f3e15a4038414f78399cb543852161fd4,powerbi_dax,employment/report_month=202506/active LOADED,,monthly/202506/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\naccessions,202506,11,staging_rows,9954,9954,PASS,TV3; PENDING TV5,T01/T02/T05,v5:7e8456a8b5b8313d5e1763ca5cd685ed7521148c3086298283da900d971ccfab,staging_rows,accessions/report_month=202506/active LOADED,0,monthly/202506/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\naccessions,202506,11,ods_rows,9954,9954,PASS,TV3; PENDING TV5,T01/T02/T05,v5:7e8456a8b5b8313d5e1763ca5cd685ed7521148c3086298283da900d971ccfab,ods_rows,accessions/report_month=202506/active LOADED,0,monthly/202506/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\naccessions,202506,11,dw_rows,9954,9954,PASS,TV3; PENDING TV5,T01/T02/T05,v5:7e8456a8b5b8313d5e1763ca5cd685ed7521148c3086298283da900d971ccfab,dw_rows,accessions/report_month=202506/active LOADED,0,monthly/202506/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\naccessions,202506,11,ods_fact_lineage_differences,0,0,PASS,TV3; PENDING TV5,T01/T02/T05,v5:7e8456a8b5b8313d5e1763ca5cd685ed7521148c3086298283da900d971ccfab,ods_fact_lineage_differences,accessions/report_month=202506/active LOADED,0,monthly/202506/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\naccessions,202506,11,fact_measure,9954,9954,PASS,TV3; PENDING TV5,T01/T02/T05,v5:7e8456a8b5b8313d5e1763ca5cd685ed7521148c3086298283da900d971ccfab,fact_measure,accessions/report_month=202506/active LOADED,0,monthly/202506/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\naccessions,202506,11,mart_measure,9954,9954,PASS,TV3; PENDING TV5,T01/T02/T05,v5:7e8456a8b5b8313d5e1763ca5cd685ed7521148c3086298283da900d971ccfab,mart_measure,accessions/report_month=202506/active LOADED,0,monthly/202506/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\naccessions,202506,11,powerbi_dax,9954,,PENDING,PENDING TV4/TV5,T09,v5:7e8456a8b5b8313d5e1763ca5cd685ed7521148c3086298283da900d971ccfab,powerbi_dax,accessions/report_month=202506/active LOADED,,monthly/202506/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nseparations,202506,12,staging_rows,19947,19947,PASS,TV3; PENDING TV5,T01/T02/T05,v5:ae9a452de467c9e144236743b533d1dbc5fc81f3b6f345bce14f94eb76cf423e,staging_rows,separations/report_month=202506/active LOADED,0,monthly/202506/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nseparations,202506,12,ods_rows,19947,19947,PASS,TV3; PENDING TV5,T01/T02/T05,v5:ae9a452de467c9e144236743b533d1dbc5fc81f3b6f345bce14f94eb76cf423e,ods_rows,separations/report_month=202506/active LOADED,0,monthly/202506/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nseparations,202506,12,dw_rows,19947,19947,PASS,TV3; PENDING TV5,T01/T02/T05,v5:ae9a452de467c9e144236743b533d1dbc5fc81f3b6f345bce14f94eb76cf423e,dw_rows,separations/report_month=202506/active LOADED,0,monthly/202506/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nseparations,202506,12,ods_fact_lineage_differences,0,0,PASS,TV3; PENDING TV5,T01/T02/T05,v5:ae9a452de467c9e144236743b533d1dbc5fc81f3b6f345bce14f94eb76cf423e,ods_fact_lineage_differences,separations/report_month=202506/active LOADED,0,monthly/202506/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nseparations,202506,12,fact_measure,19947,19947,PASS,TV3; PENDING TV5,T01/T02/T05,v5:ae9a452de467c9e144236743b533d1dbc5fc81f3b6f345bce14f94eb76cf423e,fact_measure,separations/report_month=202506/active LOADED,0,monthly/202506/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nseparations,202506,12,mart_measure,19947,19947,PASS,TV3; PENDING TV5,T01/T02/T05,v5:ae9a452de467c9e144236743b533d1dbc5fc81f3b6f345bce14f94eb76cf423e,mart_measure,separations/report_month=202506/active LOADED,0,monthly/202506/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\nseparations,202506,12,powerbi_dax,19947,,PENDING,PENDING TV4/TV5,T09,v5:ae9a452de467c9e144236743b533d1dbc5fc81f3b6f345bce14f94eb76cf423e,powerbi_dax,separations/report_month=202506/active LOADED,,monthly/202506/07_reconciliation.csv,2026-11-27T14:12:07.319676+00:00\n"
    },
    {
      "id": "rerun",
      "title": "Rerun tháng 05",
      "path": "reports/week3/TV3_week3_rerun_results.csv",
      "meaning": "TV3; PENDING independent TV5 trên các dòng kết quả.",
      "sha256": "a44861aa65c2168a943d22e6554ae06228c840dcc8af0c512110cf57b1f4c75b",
      "text": "test_id,table,expected_rows,actual_rows,expected,actual,delta,status,scope,reviewer,tested_at\nT06,raw_meta.source_file,12,12,d9a9761b296e15ab0ebb64be00e7c07cad355a9ad15c182e874b9316703370b4,d9a9761b296e15ab0ebb64be00e7c07cad355a9ad15c182e874b9316703370b4,0,PASS,all persisted months; source identities and all model business columns,TV3; PENDING independent TV5,2026-11-27T14:15:26.398236+00:00\nT06,staging.employment_record,9057997,9057997,4631bf930323f43d5295891e23074474b6c30bf07674bbe375bbcee503c27899,4631bf930323f43d5295891e23074474b6c30bf07674bbe375bbcee503c27899,0,PASS,all persisted months; source identities and all model business columns,TV3; PENDING independent TV5,2026-11-27T14:15:26.398274+00:00\nT06,ods.ods_employment_record,9057997,9057997,4631bf930323f43d5295891e23074474b6c30bf07674bbe375bbcee503c27899,4631bf930323f43d5295891e23074474b6c30bf07674bbe375bbcee503c27899,0,PASS,all persisted months; source identities and all model business columns,TV3; PENDING independent TV5,2026-11-27T14:15:26.398278+00:00\nT06,dw.fact_employment_snapshot,9057997,9057997,6f1768a8e5dcf13f115425dc1182c7760203a56ce0e6edcd82f63c5dbaab385f,6f1768a8e5dcf13f115425dc1182c7760203a56ce0e6edcd82f63c5dbaab385f,0,PASS,all persisted months; source identities and all model business columns,TV3; PENDING independent TV5,2026-11-27T14:15:26.398280+00:00\nT06,staging.accessions_record,30782,30782,ae9e2d9850f50b1207f40413d43a4c81d9fd5f6daf8721db34ff22641ba7f309,ae9e2d9850f50b1207f40413d43a4c81d9fd5f6daf8721db34ff22641ba7f309,0,PASS,all persisted months; source identities and all model business columns,TV3; PENDING independent TV5,2026-11-27T14:15:26.398282+00:00\nT06,ods.ods_accessions_record,30782,30782,ae9e2d9850f50b1207f40413d43a4c81d9fd5f6daf8721db34ff22641ba7f309,ae9e2d9850f50b1207f40413d43a4c81d9fd5f6daf8721db34ff22641ba7f309,0,PASS,all persisted months; source identities and all model business columns,TV3; PENDING independent TV5,2026-11-27T14:15:26.398284+00:00\nT06,dw.fact_accessions,30782,30782,da97844645ea004f3cb0751d28d84cc4d28b65b06e4ece83388103f126ea7f46,da97844645ea004f3cb0751d28d84cc4d28b65b06e4ece83388103f126ea7f46,0,PASS,all persisted months; source identities and all model business columns,TV3; PENDING independent TV5,2026-11-27T14:15:26.398286+00:00\nT06,staging.separations_record,92511,92511,57eeede4bf745f1df4f5a15d7d05304ac8df39cc5ab42b17e65fef52e0607696,57eeede4bf745f1df4f5a15d7d05304ac8df39cc5ab42b17e65fef52e0607696,0,PASS,all persisted months; source identities and all model business columns,TV3; PENDING independent TV5,2026-11-27T14:15:26.398288+00:00\nT06,ods.ods_separations_record,92511,92511,57eeede4bf745f1df4f5a15d7d05304ac8df39cc5ab42b17e65fef52e0607696,57eeede4bf745f1df4f5a15d7d05304ac8df39cc5ab42b17e65fef52e0607696,0,PASS,all persisted months; source identities and all model business columns,TV3; PENDING independent TV5,2026-11-27T14:15:26.398289+00:00\nT06,dw.fact_separations,92511,92511,39d69db00153fa3576498b50392019ba98313037711f46e36fd30e8390c8cb0d,39d69db00153fa3576498b50392019ba98313037711f46e36fd30e8390c8cb0d,0,PASS,all persisted months; source identities and all model business columns,TV3; PENDING independent TV5,2026-11-27T14:15:26.398291+00:00\nT06,dw.dim_month,9,9,4e729881189952437967f146d7c976f1b4b031deda349f1b150b876185a4bdea,4e729881189952437967f146d7c976f1b4b031deda349f1b150b876185a4bdea,0,PASS,all persisted months; source identities and all model business columns,TV3; PENDING independent TV5,2026-11-27T14:15:26.398295+00:00\nT06,dw.dim_agency,521,521,4ff328a9b01d030dcf35bc248daef67f850b3d32cc4371ff2b8001d005654e7f,4ff328a9b01d030dcf35bc248daef67f850b3d32cc4371ff2b8001d005654e7f,0,PASS,all persisted months; source identities and all model business columns,TV3; PENDING independent TV5,2026-11-27T14:15:26.398296+00:00\nT06,dw.dim_action_category,53,53,405bd3b130ca87ae2653fbf240040fcae61b1cb6fa6905007fc1bc725d0b075a,405bd3b130ca87ae2653fbf240040fcae61b1cb6fa6905007fc1bc725d0b075a,0,PASS,all persisted months; source identities and all model business columns,TV3; PENDING independent TV5,2026-11-27T14:15:26.398301+00:00\nT06,mart.workforce_monthly,510,510,c97b05b1a055571fc49cf73584c35e37733a9792fc60f1f083875611e7c5996e,c97b05b1a055571fc49cf73584c35e37733a9792fc60f1f083875611e7c5996e,0,PASS,all persisted months; source identities and all model business columns,TV3; PENDING independent TV5,2026-11-27T14:15:26.398302+00:00\nT06,mart.personnel_flows_monthly,361,361,bd1f4d76712e6d36fb0a55f265cc22989c4973eebef5210deee64cff45d180bc,bd1f4d76712e6d36fb0a55f265cc22989c4973eebef5210deee64cff45d180bc,0,PASS,all persisted months; source identities and all model business columns,TV3; PENDING independent TV5,2026-11-27T14:15:26.398304+00:00\nT06,mart.personnel_flows_category_monthly,1697,1697,10ac79b21eba12783dcf0700ed62664bda0bf7c17dec8438b1c8e0baa6683b3d,10ac79b21eba12783dcf0700ed62664bda0bf7c17dec8438b1c8e0baa6683b3d,0,PASS,all persisted months; source identities and all model business columns,TV3; PENDING independent TV5,2026-11-27T14:15:26.398305+00:00\nT06,mart.dq_coverage_monthly,104,104,e26df76b612f3394382ae5cab28fd70d16cbcb30fd3e7d9d12fbc9d7920dd385,e26df76b612f3394382ae5cab28fd70d16cbcb30fd3e7d9d12fbc9d7920dd385,0,PASS,all persisted months; source identities and all model business columns,TV3; PENDING independent TV5,2026-11-27T14:15:26.398306+00:00\n"
    },
    {
      "id": "open",
      "title": "Phụ thuộc còn mở G3",
      "path": "reports/TV3_week3_open_items.csv",
      "meaning": "G3-D05 chờ TV5 replay và ký kết quả; G3-D06 replacement thật NOT_TESTED.",
      "sha256": "7775a6bb2c1e97f581801b09017cc62fac1fd2ccc02cd28e8613245c32cff6a9",
      "text": "id,owner,status,item,task_id,needed_by\nG3-D01,TV1,OPEN_DEPENDENCY,G2 #43 superseded by TV1 integration branch tv1/g3-integration (TV3 commits kept); close #43 after merge,G2/G3,Trước merge/nghiệm thu G3\nG3-D02,TV4,BLOCKED,\"Approve bus matrix, Dimension catalog, grain and Unknown/time roles\",L3-11 / L4-07..09,Trước duyệt Dimension/grain và nghiệm thu G3\nG3-D03,TV4/TV3,BLOCKED,Occupation/location/grade/category Mart extensions require agreed grain; current Marts month/agency,L3-12 / L4-07..09,Trước mở rộng Mart ngoài tháng/cơ quan\nG3-D04,TV4,NOT_RUN_WINDOWS,\"Receive private full-period dump, refresh PBIX, compare total and actual agency filter with SQL\",H07 / T09,Trước xác nhận TV4 nhận Mart và nghiệm thu G3\nG3-D05,TV5,BLOCKED_ACCEPTANCE,Replay full 12 files and May rerun; sign actual SQL-DAX/QA results,L3-13 / L5-07..09,Trước nghiệm thu G3\nG3-D06,TV2/TV3,NOT_TESTED,Successful replacement with real republish source unavailable; mismatch rejection and skip tested,T08,Trước bật replacement; cần republish thật\nG3-D07,TV2/TV4,PARTIAL_REFERENCE,\"Agency labels PARTIAL or REVIEWED_TV2 (TV2 EHRI label review applied, agency Unknown = 0); HOLD_ORG_SCOPE subelements stay out; official verification pending\",L3-11 / T03,Trước kết luận theo agency/category\n"
    },
    {
      "id": "upstream-review",
      "title": "Kết quả TV5 kiểm tuần 1 của TV2 và TV3",
      "path": "reports/TV5_upstream_week1_review.md",
      "meaning": "Hồ sơ ban đầu 8/9 đạt. L2-02 được kiểm bổ sung và chốt sau PR #62; xem kết luận mới nhất.",
      "text": "# TV5 kiểm các đầu việc tuần 1 của TV2 và TV3\n\n**Chốt 29/11/2026:** Codex xác minh và nghiệm thu 8 task PASS trong phạm vi tuần 1 theo yêu cầu trực tiếp TV1. L2-02 giữ DOING/FAIL. [Quyết định](../evidence/TV5_week1/final_review_20261129/decision.json), [bảng chốt issue](TV5_status_review_20261129.md). Các mô tả quy trình trước chốt bên dưới là lịch sử kiểm kỹ thuật; trạng thái cuối theo CSV/quyết định và tracker đã đồng bộ.\n\n**Ngày kiểm: 29/11/2026. Kết quả: 8/9 task ĐẠT QA, 1/9 CHƯA ĐẠT (L2-02).**\nNgười thực hiện: TV5 — Codex kiểm theo yêu cầu người dùng. Không ghi thay xác nhận cá nhân của TV1, TV2, TV3 hay TV4.\n\n## Cách đọc kết quả\n\n- ĐẠT là đủ điều kiện kiểm của TV5 trong phạm vi đầu việc tuần 1. Không phải toàn bộ tiêu chí C03/C04/C06/C07 đã đạt.\n- Tracker: cập nhật Q=PASS/FAIL, R ghi rõ kiểm bằng Codex; việc đạt giữ REVIEW chờ TV1 chốt DONE. Việc thiếu đầu ra giữ DOING/FAIL. Cột N tự báo và cột J phân công được giữ nguyên.\n- L2-04/L3-04 được kiểm phối hợp theo kế hoạch thực thi; không thay quyết định của reviewer chính đã phân công trong tracker.\n- Công bố công khai tiếp tục hoãn theo người dùng, không phải nguyên nhân chưa đạt trong đợt kiểm này.\n\n## Kết quả theo đầu việc\n\n| Task | Owner | Kết quả TV5 | Kết luận / việc tiếp |\n|---|---|---|---|\n| L2-01 | TV2 | ĐẠT | Đủ 12 file, 9.181.290 dòng. SHA-256, schema và số đo khớp; hai file prototype TV3 thuộc baseline. Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu. |\n| L2-02 | TV2 | CHƯA ĐẠT | Đã có định nghĩa FWD và ZIP EHRI Current/Past. Duty Stations mới có URL/NEED_VERIFY, chưa tìm thấy bản gốc/bản chụp và provenance của dữ liệu đã tải. TV2 lưu bản export/bản chụp Duty Stations và cập nhật manifest: URL, ngày lấy, file, SHA-256, phạm vi áp dụng; TV5 kiểm lại. |\n| L2-03 | TV2 | ĐẠT | 64/64 mục khớp dữ liệu. Đã kiểm lại 61 locator định nghĩa FWD và 3 hợp đồng report_month; NULL/rỗng/REDACTED được tách riêng. Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu. |\n| L2-04 | TV2 | ĐẠT | ERD có PK (file_id, source_row_ordinal), lineage file 1:N, ba grain riêng; ba quan hệ lookup nét đứt/PARTIAL, không nối cá nhân xuyên họ. Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu. |\n| L2-05 | TV2 | ĐẠT | Đủ năm nhánh; các ví dụ 0301/GS/AC/SC tồn tại. Số 43 Accessions lệch tháng và 24.088 Separations khớp nguồn tháng 04. Sơ đồ tách ranh giới bàn giao. Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu. |\n| L3-01 | TV3 | ĐẠT | Cài đúng requirements, pip check đạt. Chạy SQL tạo đủ 7 schema hai lần trong cụm QA riêng; cấu hình mẫu dùng placeholder. Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu. |\n| L3-02 | TV3 | ĐẠT | Nạp 7.153 Accessions, 50.000 Employment và 24.088 Separations. Đối soát 5.348.476 ô, 0 lệch. Rerun, chặn checksum sai và rollback sau COPY đều đạt. Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu. |\n| L3-03 | TV3 | ĐẠT | Có kiến trúc và gói chuyển DB. Bằng chứng TV4 tuần 2 xác nhận Windows workforce_g2_tv4 tại localhost:5432, hash dump khớp, 5 bảng và SELECT 3 KPI đúng. Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu. |\n| L3-04 | TV3 | ĐẠT | Bản G2 ngày 21/11 đã có đầu vào TV2 và trạng thái từng quan hệ. Hai bộ thống kê khóa mẫu đã được TV5 tính lại khớp. DDL không áp FK nghiệp vụ ref chưa xác minh. Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu. |\n\n## Bằng chứng đã chạy\n\n- Nguồn: quét lại độc lập đủ 12 Parquet, 9.181.290 dòng; 6.848/6.848 phép đối chiếu PASS, không sửa raw. [Kết quả](../evidence/TV5_week1/upstream_review_20261129/source_replay/summary.json).\n- Dictionary: 64 mục đối chiếu dữ liệu, 61 định nghĩa tại đúng locator trong FWD và 3 metadata report_month. [Locator](../evidence/TV5_week1/upstream_review_20261129/definition_locator_checks.csv).\n- PostgreSQL: môi trường QA riêng PostgreSQL 17.12 Homebrew/Python 3.12.14, cài đúng requirements; 32/32 kiểm tra đạt. Nạp ba nguồn tháng 04 với Employment giới hạn 50.000 dòng. 5.348.476 ô nguồn–DB khớp, giữ NULL/rỗng/REDACTED/mã số 0 đầu. Chạy lại không tăng dòng; checksum sai bị từ chối; lỗi cố ý sau COPY dữ liệu thật rollback về đúng trạng thái đã commit. [Kết quả](../evidence/TV5_week1/upstream_review_20261129/database_replay.json).\n- Kết nối Windows: đã xem ba ảnh TV4 trong evidence/TV4_week2, kiểm SHA-256 dump đúng 837729db8c478d0cd8a08fa7aebb0b1154f67fbfeeeff7e31483ab0a48b3bcfa. 5 bảng có 3/123/14/114/88 dòng; K01/K06/K07 là 2.271.969/7.153/24.088. [Hồ sơ TV4](../docs/11_mvp_k01_result.md).\n- Luồng nguồn đối chiếu trang chính thức [OPM Data Sources](https://data.opm.gov/resources/data-sources), truy cập 29/11/2026. [Duty Stations](https://data.opm.gov/data-standards/duty-stations) có chức năng Export; chưa thấy bản lưu đã tải trong gói reference TV2. Đây là yêu cầu lưu bản gốc của task, không phải lỗi dữ liệu nguồn.\n\n## Phần chưa đạt và người xử lý\n\n**L2-02 — TV2:** lưu bản export/bản chụp Duty Stations; ghi URL, ngày lấy, đường dẫn, SHA-256 và kỳ áp dụng/giới hạn trong reference_manifest.csv. TV5 kiểm lại tính toàn vẹn và phạm vi. Không coi danh sách hiện tại là bộ mã lịch sử đã VERIFIED.\n**Giới hạn đã biết QA-W1-002 vẫn mở:** các miền mã lịch sử chưa đầy đủ. Việc này tiếp tục ảnh hưởng nghiệm thu quan hệ/coverage/hierarchy ở tuần 2, không làm mất kết quả inventory hoặc định nghĩa đã kiểm.\n\n## Chi tiết phạm vi và tiêu chuẩn\n\n### L2-01 — Inventory và checksum 12 Parquet\n\n- Tiêu chuẩn: Đủ 12 file, đúng phiên bản, rows/columns/bytes/schema/hash; prototype TV3 cùng baseline.\n- Kết quả: **ĐẠT**. Đủ 12 file, 9.181.290 dòng. SHA-256, schema và số đo khớp; hai file prototype TV3 thuộc baseline.\n- Phạm vi: Không xác nhận độ đầy đủ của bảng mã lịch sử hoặc pipeline DB.\n- Tiếp theo: Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu.\n- Sản phẩm: `docs/03_source_inventory.csv`, `data/manifest/sha256.txt`\n- Bằng chứng: `evidence/TV5_week1/upstream_review_20261129/source_replay/summary.json`, `reports/TV5_upstream_week1_review.md`\n\n### L2-02 — Tài liệu OPM và bản gốc có provenance\n\n- Tiêu chuẩn: Có FWD Dictionary, nguồn EHRI Current/Past và Duty Stations đã lưu bản gốc/bản chụp; có URL, ngày lấy, phạm vi và giới hạn.\n- Kết quả: **CHƯA ĐẠT**. Đã có định nghĩa FWD và ZIP EHRI Current/Past. Duty Stations mới có URL/NEED_VERIFY, chưa tìm thấy bản gốc/bản chụp và provenance của dữ liệu đã tải.\n- Phạm vi: Thiếu bản chụp là thiếu đầu ra lưu trữ của task. Các miền mã lịch sử PARTIAL là giới hạn riêng, không tự coi bảng mã hiện tại đúng kỳ 03–06/2025.\n- Tiếp theo: TV2 lưu bản export/bản chụp Duty Stations và cập nhật manifest: URL, ngày lấy, file, SHA-256, phạm vi áp dụng; TV5 kiểm lại.\n- Sản phẩm: `data/reference/README.md`, `data/reference/reference_manifest.csv`\n- Bằng chứng: `evidence/TV5_week1/upstream_review_20261129/source_documents_checks.csv`, `reports/TV5_upstream_week1_review.md`\n\n### L2-03 — Data Dictionary và nghĩa trường\n\n- Tiêu chuẩn: 64 mục dataset–field: ví dụ thực, dtype, mẫu số, missing/REDACTED và định nghĩa; report_month được nhận diện là metadata dẫn xuất.\n- Kết quả: **ĐẠT**. 64/64 mục khớp dữ liệu. Đã kiểm lại 61 locator định nghĩa FWD và 3 hợp đồng report_month; NULL/rỗng/REDACTED được tách riêng.\n- Phạm vi: Đạt định nghĩa và đo chất lượng; không nâng business FK hoặc miền mã lịch sử lên VERIFIED.\n- Tiếp theo: Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu.\n- Sản phẩm: `docs/03_data_dictionary.csv`\n- Bằng chứng: `evidence/TV5_week1/upstream_review_20261129/definition_locator_checks.csv`, `evidence/TV5_week1/upstream_review_20261129/source_replay/dictionary_data_review.csv`, `reports/TV5_upstream_week1_review.md`\n\n### L2-04 — ERD nguồn v0/v1 và PK/FK dự kiến\n\n- Tiêu chuẩn: source_file + ba bảng record, PK kỹ thuật và grain tách biệt; lookup chưa xác minh phải PARTIAL/nét đứt; không có employee_id giả.\n- Kết quả: **ĐẠT**. ERD có PK (file_id, source_row_ordinal), lineage file 1:N, ba grain riêng; ba quan hệ lookup nét đứt/PARTIAL, không nối cá nhân xuyên họ.\n- Phạm vi: Review phối hợp theo kế hoạch thực thi. Reviewer chính trong tracker vẫn TV1; đây là PASS thiết kế tuần 1, không phải PASS toàn bộ C04 hoặc FK DB.\n- Tiếp theo: Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu.\n- Sản phẩm: `diagrams/04_relational_source_erd.drawio`, `docs/04_source_model_handoff.md`\n- Bằng chứng: `evidence/TV5_week1/upstream_review_20261129/source_documents_checks.csv`, `reports/TV5_upstream_week1_review.md`\n\n### L2-05 — Taxonomy và luồng dữ liệu nguồn\n\n- Tiêu chuẩn: Đủ năm nhánh, ví dụ truy được về file/tháng thật; phân biệt quy trình OPM với pipeline nhóm và nhãn dữ liệu trên mũi tên.\n- Kết quả: **ĐẠT**. Đủ năm nhánh; các ví dụ 0301/GS/AC/SC tồn tại. Số 43 Accessions lệch tháng và 24.088 Separations khớp nguồn tháng 04. Sơ đồ tách ranh giới bàn giao.\n- Phạm vi: Không nghiệm thu EDA chuyên sâu hoặc mô hình DW từ kết quả này.\n- Tiếp theo: Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu.\n- Sản phẩm: `docs/03_taxonomy.md`, `diagrams/03_opm_source_flow.drawio`\n- Bằng chứng: `evidence/TV5_week1/upstream_review_20261129/source_documents_checks.csv`, `reports/TV5_upstream_week1_review.md`\n\n### L3-01 — Môi trường PostgreSQL và cấu hình mẫu\n\n- Tiêu chuẩn: Dependencies cài được, cấu hình mẫu không chứa mật khẩu; kết nối được và tạo đủ bảy schema, chạy lại an toàn.\n- Kết quả: **ĐẠT**. Cài đúng requirements, pip check đạt. Chạy SQL tạo đủ 7 schema hai lần trong cụm QA riêng; cấu hình mẫu dùng placeholder.\n- Phạm vi: Kiểm trực tiếp trên macOS/PostgreSQL 17.12. Không tuyên bố vừa cài lại trên Windows hay tái tạo chính xác máy TV3.\n- Tiếp theo: Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu.\n- Sản phẩm: `docs/06_environment_setup.md`, `configs/.env.example`, `sql/01_create_schemas.sql`, `requirements.txt`\n- Bằng chứng: `evidence/TV5_week1/upstream_review_20261129/database_replay.json`, `evidence/TV5_week1/upstream_review_20261129/environment_dependencies.txt`, `reports/TV5_upstream_week1_review.md`\n\n### L3-02 — Prototype ingest, đối soát và chạy lại\n\n- Tiêu chuẩn: Nạp dữ liệu thật đúng hash, row count, ordinal, kiểu text; chạy lại không tăng dòng; lỗi phải giữ trạng thái đã commit.\n- Kết quả: **ĐẠT**. Nạp 7.153 Accessions, 50.000 Employment và 24.088 Separations. Đối soát 5.348.476 ô, 0 lệch. Rerun, chặn checksum sai và rollback sau COPY đều đạt.\n- Phạm vi: Employment chỉ kiểm 50.000 dòng đầu. Không dùng kết quả mẫu để nhận toàn kỳ hoặc toàn bộ pipeline.\n- Tiếp theo: Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu.\n- Sản phẩm: `etl/prototype_ingest.py`, `reports/TV3_week1_prototype_results.md`\n- Bằng chứng: `evidence/TV5_week1/upstream_review_20261129/database_replay.json`, `evidence/TV5_week1/upstream_review_20261129/prototype_load_log.csv`, `reports/TV5_upstream_week1_review.md`\n\n### L3-03 — Kiến trúc và phương án TV4 kết nối\n\n- Tiêu chuẩn: Có file storage/ETL/DB/BI, địa chỉ vận hành và xác nhận TV4 restore/kết nối/SELECT hoặc bằng chứng lỗi.\n- Kết quả: **ĐẠT**. Có kiến trúc và gói chuyển DB. Bằng chứng TV4 tuần 2 xác nhận Windows workforce_g2_tv4 tại localhost:5432, hash dump khớp, 5 bảng và SELECT 3 KPI đúng.\n- Phạm vi: Đã mở và xem ba ảnh Windows, đối chiếu hash dump hiện có. Đây là review bằng chứng đã bàn giao, không phải TV5 vừa điều khiển Windows, và không nghiệm thu SQL–DAX.\n- Tiếp theo: Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu.\n- Sản phẩm: `diagrams/06_architecture_components.drawio`, `docs/06_environment_setup.md`, `handoff/TV3_G2/README.md`\n- Bằng chứng: `docs/11_mvp_k01_result.md`, `evidence/TV4_week2/01_checksum_restore.png`, `evidence/TV4_week2/02_row_counts.png`, `evidence/TV4_week2/03_sql_kpi.png`, `reports/TV5_upstream_week1_review.md`\n\n### L3-04 — Phản biện PK/FK và ERD TV2\n\n- Tiêu chuẩn: Biên bản theo từng quan hệ, phiên bản đầu vào rõ, phân biệt khóa kỹ thuật với business lookup; không áp FK chưa xác minh.\n- Kết quả: **ĐẠT**. Bản G2 ngày 21/11 đã có đầu vào TV2 và trạng thái từng quan hệ. Hai bộ thống kê khóa mẫu đã được TV5 tính lại khớp. DDL không áp FK nghiệp vụ ref chưa xác minh.\n- Phạm vi: Reviewer phối hợp theo kế hoạch thực thi, không đổi cột phân công J. Không nâng PARTIAL/UNSUPPORTED hay tự nhận toàn bộ C04.\n- Tiếp theo: Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu.\n- Sản phẩm: `docs/TV3_week1_erd_review.md`, `docs/04_relationship_audit.csv`\n- Bằng chứng: `evidence/TV5_week1/upstream_review_20261129/database_replay_checks.csv`, `evidence/TV5_week1/upstream_review_20261129/source_documents_checks.csv`, `reports/TV5_upstream_week1_review.md`\n\n## Tái lập\n\n`tests/tv5_upstream_week1_review.py source` chạy source scan trong shadow workspace. `database --config <QA config>` cần cụm PostgreSQL riêng có database workforce_dw. Không dùng configs/.env hay database vận hành của nhóm cho replay.\nSau chạy, `tests/build_tv5_upstream_week1_report.py` tổng hợp kết quả và chặn nếu có lỗi khác chưa xử lý. `--reuse-source-replay` chỉ kiểm lại tài liệu bằng source replay mới của chính đợt này, không tự tạo kết quả source PASS.\n",
      "sha256": "7e7a3c025b6eb6a9c217ddd05f760a01570fa1e67456b66864ecfaa3beaf7336"
    },
    {
      "id": "upstream-source-checks",
      "title": "Chi tiết kiểm nguồn và tài liệu",
      "path": "evidence/TV5_week1/upstream_review_20261129/source_documents_checks.csv",
      "meaning": "Hồ sơ ban đầu 8/9 đạt. L2-02 được kiểm bổ sung và chốt sau PR #62; xem kết luận mới nhất.",
      "text": "task_id,check,expected,actual,result,evidence,reviewer\nL2-01,Independent full scan exits successfully,0,0,PASS,source_command.txt,TV5 — Codex kiểm theo yêu cầu người dùng\nL2-01,12 files and all measurement checks pass,\"[12, 9181290, 6848, 0]\",\"[12, 9181290, 6848, 0]\",PASS,source_replay/summary.json,TV5 — Codex kiểm theo yêu cầu người dùng\nL2-01,TV3 prototype hashes belong to the same TV2 baseline,true,true,PASS,source_replay/inventory_crosscheck.csv; reports/TV3_week1_load_log.csv,TV5 — Codex kiểm theo yêu cầu người dùng\nL2-03,Every dictionary row passes measured examples/types/denominators/quality,64,64,PASS,source_replay/dictionary_data_review.csv,TV5 — Codex kiểm theo yêu cầu người dùng\nL2-03,61 official definition locators and 3 derived month contracts,64,64,PASS,definition_locator_checks.csv,TV5 — Codex kiểm theo yêu cầu người dùng\nL2-02,\"References identify official URL, access date, scope and honest status\",true,true,PASS,data/reference/reference_manifest.csv,TV5 — Codex kiểm theo yêu cầu người dùng\nL2-02,Original EHRI Current/Past tables are retained,true,true,PASS,data/reference/source/ehri_agency_subelement_20261121.zip,TV5 — Codex kiểm theo yêu cầu người dùng\nL2-02,Downloaded Duty Stations original/snapshot with provenance is retained,true,false,FAIL,data/reference/reference_manifest.csv (DUTY); data/reference/source/,TV5 — Codex kiểm theo yêu cầu người dùng\nL2-02,Incomplete historical domains are explicitly PARTIAL/UNSUPPORTED,true,true,PASS,data/reference/verified_codebook_manifest.csv,TV5 — Codex kiểm theo yêu cầu người dùng\nL2-04,\"emp: file lineage, technical composite PK and separate grain\",true,true,PASS,diagrams/04_relational_source_erd.drawio (v1),TV5 — Codex kiểm theo yêu cầu người dùng\nL2-04,\"acc: file lineage, technical composite PK and separate grain\",true,true,PASS,diagrams/04_relational_source_erd.drawio (v1),TV5 — Codex kiểm theo yêu cầu người dùng\nL2-04,\"sep: file lineage, technical composite PK and separate grain\",true,true,PASS,diagrams/04_relational_source_erd.drawio (v1),TV5 — Codex kiểm theo yêu cầu người dùng\nL2-04,Candidate lookup relationships are dashed and labelled PARTIAL,true,true,PASS,diagrams/04_relational_source_erd.drawio (v1),TV5 — Codex kiểm theo yêu cầu người dùng\nL2-04,No invented employee key or record-to-record family join,true,true,PASS,diagrams/04_relational_source_erd.drawio (v1),TV5 — Codex kiểm theo yêu cầu người dùng\nL2-05,Taxonomy includes all five branches with file/month examples,true,true,PASS,docs/03_taxonomy.md,TV5 — Codex kiểm theo yêu cầu người dùng\nL2-05,Taxonomy example employment.occupational_series_code=0301 exists in April raw,true,true,PASS,employment_202504_v4.parquet: 109661 observed rows,TV5 — Codex kiểm theo yêu cầu người dùng\nL2-05,Taxonomy example employment.pay_plan_code=GS exists in April raw,true,true,PASS,employment_202504_v4.parquet: 1501819 observed rows,TV5 — Codex kiểm theo yêu cầu người dùng\nL2-05,Taxonomy example accessions.accession_category_code=AC exists in April raw,true,true,PASS,accessions_202504_v5.parquet: 3899 observed rows,TV5 — Codex kiểm theo yêu cầu người dùng\nL2-05,Taxonomy example separations.separation_category_code=SC exists in April raw,true,true,PASS,separations_202504_v5.parquet: 8806 observed rows,TV5 — Codex kiểm theo yêu cầu người dùng\nL2-05,\"43 April accessions with different effective month and 24,088 separations\",\"[43, 24088]\",\"[43, 24088]\",PASS,source_replay/inventory_crosscheck.csv,TV5 — Codex kiểm theo yêu cầu người dùng\nL2-05,Source flow arrows label data and distinguish group pipeline,true,true,PASS,diagrams/03_opm_source_flow.drawio,TV5 — Codex kiểm theo yêu cầu người dùng\nL3-03,\"Architecture identifies files, ETL, PostgreSQL and Windows Power BI\",true,true,PASS,diagrams/06_architecture_components.drawio,TV5 — Codex kiểm theo yêu cầu người dùng\nL3-03,TV4 confirmed Windows restore/SELECT with matching dump checksum and screenshots,true,true,PASS,docs/11_mvp_k01_result.md; evidence/TV4_week2/01_checksum_restore.png; 02_row_counts.png; 03_sql_kpi.png (visually reviewed),TV5 — Codex kiểm theo yêu cầu người dùng\nL3-04,Latest ERD review supersedes old missing-input blocker,true,true,PASS,docs/TV3_week1_erd_review.md,TV5 — Codex kiểm theo yêu cầu người dùng\nL3-04,Review identifies each relationship and unverified/unsupported limits,true,true,PASS,docs/TV3_week1_erd_review.md,TV5 — Codex kiểm theo yêu cầu người dùng\nL3-04,Source/ODS DDL does not impose unverified business reference FKs,true,true,PASS,sql/00_raw_ref_ods_ddl.sql (static review only; no G2 acceptance),TV5 — Codex kiểm theo yêu cầu người dùng\nALL,Raw sources and submitted profiling inputs remain byte-identical,true,true,PASS,protected_inputs.json,TV5 — Codex kiểm theo yêu cầu người dùng\n",
      "sha256": "b9ee7f1fba7a05a0d77c483c50d2b28a478895b4c6b02385a64bce1b1db2a06f"
    },
    {
      "id": "upstream-db-checks",
      "title": "Chi tiết 32 kiểm tra PostgreSQL",
      "path": "evidence/TV5_week1/upstream_review_20261129/database_replay_checks.csv",
      "meaning": "Hồ sơ ban đầu 8/9 đạt. L2-02 được kiểm bổ sung và chốt sau PR #62; xem kết luận mới nhất.",
      "text": "task_id,check,expected,actual,result,evidence,reviewer\nL3-01,environment_dependencies,0,0,PASS,environment_dependencies.txt,TV5 — Codex kiểm theo yêu cầu người dùng\nL3-01,environment_schemas_1,0,0,PASS,environment_schemas_1.txt,TV5 — Codex kiểm theo yêu cầu người dùng\nL3-01,environment_schemas_2,0,0,PASS,environment_schemas_2.txt,TV5 — Codex kiểm theo yêu cầu người dùng\nL3-01,All seven documented schemas exist,\"[\"\"audit\"\", \"\"dw\"\", \"\"mart\"\", \"\"ods\"\", \"\"raw_meta\"\", \"\"ref\"\", \"\"staging\"\"]\",\"[\"\"audit\"\", \"\"dw\"\", \"\"mart\"\", \"\"ods\"\", \"\"raw_meta\"\", \"\"ref\"\", \"\"staging\"\"]\",PASS,,TV5 — Codex kiểm theo yêu cầu người dùng\nL3-01,Example configuration has placeholders and no embedded password,true,true,PASS,,TV5 — Codex kiểm theo yêu cầu người dùng\nL3-02,load_accessions,0,0,PASS,load_accessions.txt,TV5 — Codex kiểm theo yêu cầu người dùng\nL3-02,\"accessions: count, unique ordinal, bounds, checksum\",\"[7153, 7153, 1, 7153, 0]\",\"[7153, 7153, 1, 7153, 0]\",PASS,,TV5 — Codex kiểm theo yêu cầu người dùng\nL3-02,accessions: all raw fields are preserved as text,\"[[\"\"accession_category\"\", \"\"text\"\"], [\"\"accession_category_code\"\", \"\"text\"\"], [\"\"age_bracket\"\", \"\"text\"\"], [\"\"agency\"\", \"\"text\"\"], [\"\"agency_code\"\", \"\"text\"\"], [\"\"agency_subelement\"\", \"\"text\"\"], [\"\"agency_subelement_code\"\", \"\"text\"\"], [\"\"annualized_adjusted_basic_pay\"\", \"\"text\"\"], [\"\"appointment_not_to_exceed_date\"\", \"\"text\"\"], [\"\"appointment_type\"\", \"\"text\"\"], [\"\"appointment_type_code\"\", \"\"text\"\"], [\"\"bargaining_unit\"\", \"\"text\"\"], [\"\"bargaining_unit_code\"\", \"\"text\"\"], [\"\"bargaining_unit_status\"\", \"\"text\"\"], [\"\"cfo_act_agency_indicator\"\", \"\"text\"\"], [\"\"consolidated_statistical_area\"\", \"\"text\"\"], [\"\"consolidated_statistical_area_code\"\", \"\"text\"\"], [\"\"core_based_statistical_area\"\", \"\"text\"\"], [\"\"core_based_statistical_area_code\"\", \"\"text\"\"], [\"\"count\"\", \"\"text\"\"], [\"\"department\"\", \"\"text\"\"], [\"\"department_code\"\", \"\"text\"\"], [\"\"duty_station_city\"\", \"\"text\"\"], [\"\"duty_station_code\"\", \"\"text\"\"], [\"\"duty_station_country\"\", \"\"text\"\"], [\"\"duty_station_country_code\"\", \"\"text\"\"], [\"\"duty_station_county\"\", \"\"text\"\"], [\"\"duty_station_county_code\"\", \"\"text\"\"], [\"\"duty_station_state\"\", \"\"text\"\"], [\"\"duty_station_state_abbreviation\"\", \"\"text\"\"], [\"\"duty_station_state_country_territory_code\"\", \"\"text\"\"], [\"\"education_level\"\", \"\"text\"\"], [\"\"education_level_bracket\"\", \"\"text\"\"], [\"\"education_level_code\"\", \"\"text\"\"], [\"\"flsa_category\"\", \"\"text\"\"], [\"\"flsa_category_code\"\", \"\"text\"\"], [\"\"grade\"\", \"\"text\"\"], [\"\"length_of_service_years\"\", \"\"text\"\"], [\"\"locality_pay_area\"\", \"\"text\"\"], [\"\"locality_pay_area_code\"\", \"\"text\"\"], [\"\"nsftp_indicator\"\", \"\"text\"\"], [\"\"occupational_category\"\", \"\"text\"\"], [\"\"occupational_category_code\"\", \"\"text\"\"], [\"\"occupational_group\"\", \"\"text\"\"], [\"\"occupational_group_code\"\", \"\"text\"\"], [\"\"occupational_series\"\", \"\"text\"\"], [\"\"occupational_series_code\"\", \"\"text\"\"], [\"\"pathways_group\"\", \"\"text\"\"], [\"\"pay_basis\"\", \"\"text\"\"], [\"\"pay_basis_code\"\", \"\"text\"\"], [\"\"pay_plan\"\", \"\"text\"\"], [\"\"pay_plan_code\"\", \"\"text\"\"], [\"\"personnel_action_effective_date_yyyymm\"\", \"\"text\"\"], [\"\"personnel_office_identifier_code\"\", \"\"text\"\"], [\"\"position_occupied\"\", \"\"text\"\"], [\"\"position_occupied_code\"\", \"\"text\"\"], [\"\"service_computation_date_leave\"\", \"\"text\"\"], [\"\"stem_occupation\"\", \"\"text\"\"], [\"\"stem_occupation_type\"\", \"\"text\"\"], [\"\"step_or_rate_type\"\", \"\"text\"\"], [\"\"step_or_rate_type_code\"\", \"\"text\"\"], [\"\"supervisory_status\"\", \"\"text\"\"], [\"\"supervisory_status_code\"\", \"\"text\"\"], [\"\"tenure\"\", \"\"text\"\"], [\"\"tenure_code\"\", \"\"text\"\"], [\"\"veteran_indicator\"\", \"\"text\"\"], [\"\"work_schedule\"\", \"\"text\"\"], [\"\"work_schedule_code\"\", \"\"text\"\"]]\",\"[[\"\"accession_category\"\", \"\"text\"\"], [\"\"accession_category_code\"\", \"\"text\"\"], [\"\"age_bracket\"\", \"\"text\"\"], [\"\"agency\"\", \"\"text\"\"], [\"\"agency_code\"\", \"\"text\"\"], [\"\"agency_subelement\"\", \"\"text\"\"], [\"\"agency_subelement_code\"\", \"\"text\"\"], [\"\"annualized_adjusted_basic_pay\"\", \"\"text\"\"], [\"\"appointment_not_to_exceed_date\"\", \"\"text\"\"], [\"\"appointment_type\"\", \"\"text\"\"], [\"\"appointment_type_code\"\", \"\"text\"\"], [\"\"bargaining_unit\"\", \"\"text\"\"], [\"\"bargaining_unit_code\"\", \"\"text\"\"], [\"\"bargaining_unit_status\"\", \"\"text\"\"], [\"\"cfo_act_agency_indicator\"\", \"\"text\"\"], [\"\"consolidated_statistical_area\"\", \"\"text\"\"], [\"\"consolidated_statistical_area_code\"\", \"\"text\"\"], [\"\"core_based_statistical_area\"\", \"\"text\"\"], [\"\"core_based_statistical_area_code\"\", \"\"text\"\"], [\"\"count\"\", \"\"text\"\"], [\"\"department\"\", \"\"text\"\"], [\"\"department_code\"\", \"\"text\"\"], [\"\"duty_station_city\"\", \"\"text\"\"], [\"\"duty_station_code\"\", \"\"text\"\"], [\"\"duty_station_country\"\", \"\"text\"\"], [\"\"duty_station_country_code\"\", \"\"text\"\"], [\"\"duty_station_county\"\", \"\"text\"\"], [\"\"duty_station_county_code\"\", \"\"text\"\"], [\"\"duty_station_state\"\", \"\"text\"\"], [\"\"duty_station_state_abbreviation\"\", \"\"text\"\"], [\"\"duty_station_state_country_territory_code\"\", \"\"text\"\"], [\"\"education_level\"\", \"\"text\"\"], [\"\"education_level_bracket\"\", \"\"text\"\"], [\"\"education_level_code\"\", \"\"text\"\"], [\"\"flsa_category\"\", \"\"text\"\"], [\"\"flsa_category_code\"\", \"\"text\"\"], [\"\"grade\"\", \"\"text\"\"], [\"\"length_of_service_years\"\", \"\"text\"\"], [\"\"locality_pay_area\"\", \"\"text\"\"], [\"\"locality_pay_area_code\"\", \"\"text\"\"], [\"\"nsftp_indicator\"\", \"\"text\"\"], [\"\"occupational_category\"\", \"\"text\"\"], [\"\"occupational_category_code\"\", \"\"text\"\"], [\"\"occupational_group\"\", \"\"text\"\"], [\"\"occupational_group_code\"\", \"\"text\"\"], [\"\"occupational_series\"\", \"\"text\"\"], [\"\"occupational_series_code\"\", \"\"text\"\"], [\"\"pathways_group\"\", \"\"text\"\"], [\"\"pay_basis\"\", \"\"text\"\"], [\"\"pay_basis_code\"\", \"\"text\"\"], [\"\"pay_plan\"\", \"\"text\"\"], [\"\"pay_plan_code\"\", \"\"text\"\"], [\"\"personnel_action_effective_date_yyyymm\"\", \"\"text\"\"], [\"\"personnel_office_identifier_code\"\", \"\"text\"\"], [\"\"position_occupied\"\", \"\"text\"\"], [\"\"position_occupied_code\"\", \"\"text\"\"], [\"\"service_computation_date_leave\"\", \"\"text\"\"], [\"\"stem_occupation\"\", \"\"text\"\"], [\"\"stem_occupation_type\"\", \"\"text\"\"], [\"\"step_or_rate_type\"\", \"\"text\"\"], [\"\"step_or_rate_type_code\"\", \"\"text\"\"], [\"\"supervisory_status\"\", \"\"text\"\"], [\"\"supervisory_status_code\"\", \"\"text\"\"], [\"\"tenure\"\", \"\"text\"\"], [\"\"tenure_code\"\", \"\"text\"\"], [\"\"veteran_indicator\"\", \"\"text\"\"], [\"\"work_schedule\"\", \"\"text\"\"], [\"\"work_schedule_code\"\", \"\"text\"\"]]\",PASS,,TV5 — Codex kiểm theo yêu cầu người dùng\nL3-02,accessions: every loaded source cell equals Parquet,0,0,PASS,\"486404 source cells compared; special cases {'REDACTED': 51992, 'NULL': 13273, 'LEADING_ZERO': 30540}\",TV5 — Codex kiểm theo yêu cầu người dùng\nL3-04,accessions: independently reproduce candidate-key review sample counts,\"[54, 265, 2593, 55, 20]\",\"[54, 265, 2593, 55, 20]\",PASS,docs/TV3_week1_erd_review.md (historical sample scope),TV5 — Codex kiểm theo yêu cầu người dùng\nL3-02,sql_checks_accessions,0,0,PASS,sql_checks_accessions.txt,TV5 — Codex kiểm theo yêu cầu người dùng\nL3-02,key_profile_accessions,0,0,PASS,key_profile_accessions.txt,TV5 — Codex kiểm theo yêu cầu người dùng\nL3-02,load_employment,0,0,PASS,load_employment.txt,TV5 — Codex kiểm theo yêu cầu người dùng\nL3-02,\"employment: count, unique ordinal, bounds, checksum\",\"[50000, 50000, 1, 50000, 0]\",\"[50000, 50000, 1, 50000, 0]\",PASS,,TV5 — Codex kiểm theo yêu cầu người dùng\nL3-02,employment: all raw fields are preserved as text,\"[[\"\"age_bracket\"\", \"\"text\"\"], [\"\"agency\"\", \"\"text\"\"], [\"\"agency_code\"\", \"\"text\"\"], [\"\"agency_subelement\"\", \"\"text\"\"], [\"\"agency_subelement_code\"\", \"\"text\"\"], [\"\"annualized_adjusted_basic_pay\"\", \"\"text\"\"], [\"\"appointment_type\"\", \"\"text\"\"], [\"\"appointment_type_code\"\", \"\"text\"\"], [\"\"bargaining_unit\"\", \"\"text\"\"], [\"\"bargaining_unit_code\"\", \"\"text\"\"], [\"\"bargaining_unit_status\"\", \"\"text\"\"], [\"\"cfo_act_agency_indicator\"\", \"\"text\"\"], [\"\"consolidated_statistical_area\"\", \"\"text\"\"], [\"\"consolidated_statistical_area_code\"\", \"\"text\"\"], [\"\"core_based_statistical_area\"\", \"\"text\"\"], [\"\"core_based_statistical_area_code\"\", \"\"text\"\"], [\"\"count\"\", \"\"text\"\"], [\"\"department\"\", \"\"text\"\"], [\"\"department_code\"\", \"\"text\"\"], [\"\"duty_station_city\"\", \"\"text\"\"], [\"\"duty_station_code\"\", \"\"text\"\"], [\"\"duty_station_country\"\", \"\"text\"\"], [\"\"duty_station_country_code\"\", \"\"text\"\"], [\"\"duty_station_county\"\", \"\"text\"\"], [\"\"duty_station_county_code\"\", \"\"text\"\"], [\"\"duty_station_state\"\", \"\"text\"\"], [\"\"duty_station_state_abbreviation\"\", \"\"text\"\"], [\"\"duty_station_state_country_territory_code\"\", \"\"text\"\"], [\"\"education_level\"\", \"\"text\"\"], [\"\"education_level_bracket\"\", \"\"text\"\"], [\"\"education_level_code\"\", \"\"text\"\"], [\"\"flsa_category\"\", \"\"text\"\"], [\"\"flsa_category_code\"\", \"\"text\"\"], [\"\"grade\"\", \"\"text\"\"], [\"\"length_of_service_years\"\", \"\"text\"\"], [\"\"locality_pay_area\"\", \"\"text\"\"], [\"\"locality_pay_area_code\"\", \"\"text\"\"], [\"\"nsftp_indicator\"\", \"\"text\"\"], [\"\"occupational_category\"\", \"\"text\"\"], [\"\"occupational_category_code\"\", \"\"text\"\"], [\"\"occupational_group\"\", \"\"text\"\"], [\"\"occupational_group_code\"\", \"\"text\"\"], [\"\"occupational_series\"\", \"\"text\"\"], [\"\"occupational_series_code\"\", \"\"text\"\"], [\"\"pay_basis\"\", \"\"text\"\"], [\"\"pay_basis_code\"\", \"\"text\"\"], [\"\"pay_plan\"\", \"\"text\"\"], [\"\"pay_plan_code\"\", \"\"text\"\"], [\"\"personnel_office_identifier_code\"\", \"\"text\"\"], [\"\"position_occupied\"\", \"\"text\"\"], [\"\"position_occupied_code\"\", \"\"text\"\"], [\"\"service_computation_date_leave\"\", \"\"text\"\"], [\"\"snapshot_yyyymm\"\", \"\"text\"\"], [\"\"stem_occupation\"\", \"\"text\"\"], [\"\"stem_occupation_type\"\", \"\"text\"\"], [\"\"step_or_rate_type\"\", \"\"text\"\"], [\"\"step_or_rate_type_code\"\", \"\"text\"\"], [\"\"supervisory_status\"\", \"\"text\"\"], [\"\"supervisory_status_code\"\", \"\"text\"\"], [\"\"tenure\"\", \"\"text\"\"], [\"\"tenure_code\"\", \"\"text\"\"], [\"\"veteran_indicator\"\", \"\"text\"\"], [\"\"work_schedule\"\", \"\"text\"\"], [\"\"work_schedule_code\"\", \"\"text\"\"]]\",\"[[\"\"age_bracket\"\", \"\"text\"\"], [\"\"agency\"\", \"\"text\"\"], [\"\"agency_code\"\", \"\"text\"\"], [\"\"agency_subelement\"\", \"\"text\"\"], [\"\"agency_subelement_code\"\", \"\"text\"\"], [\"\"annualized_adjusted_basic_pay\"\", \"\"text\"\"], [\"\"appointment_type\"\", \"\"text\"\"], [\"\"appointment_type_code\"\", \"\"text\"\"], [\"\"bargaining_unit\"\", \"\"text\"\"], [\"\"bargaining_unit_code\"\", \"\"text\"\"], [\"\"bargaining_unit_status\"\", \"\"text\"\"], [\"\"cfo_act_agency_indicator\"\", \"\"text\"\"], [\"\"consolidated_statistical_area\"\", \"\"text\"\"], [\"\"consolidated_statistical_area_code\"\", \"\"text\"\"], [\"\"core_based_statistical_area\"\", \"\"text\"\"], [\"\"core_based_statistical_area_code\"\", \"\"text\"\"], [\"\"count\"\", \"\"text\"\"], [\"\"department\"\", \"\"text\"\"], [\"\"department_code\"\", \"\"text\"\"], [\"\"duty_station_city\"\", \"\"text\"\"], [\"\"duty_station_code\"\", \"\"text\"\"], [\"\"duty_station_country\"\", \"\"text\"\"], [\"\"duty_station_country_code\"\", \"\"text\"\"], [\"\"duty_station_county\"\", \"\"text\"\"], [\"\"duty_station_county_code\"\", \"\"text\"\"], [\"\"duty_station_state\"\", \"\"text\"\"], [\"\"duty_station_state_abbreviation\"\", \"\"text\"\"], [\"\"duty_station_state_country_territory_code\"\", \"\"text\"\"], [\"\"education_level\"\", \"\"text\"\"], [\"\"education_level_bracket\"\", \"\"text\"\"], [\"\"education_level_code\"\", \"\"text\"\"], [\"\"flsa_category\"\", \"\"text\"\"], [\"\"flsa_category_code\"\", \"\"text\"\"], [\"\"grade\"\", \"\"text\"\"], [\"\"length_of_service_years\"\", \"\"text\"\"], [\"\"locality_pay_area\"\", \"\"text\"\"], [\"\"locality_pay_area_code\"\", \"\"text\"\"], [\"\"nsftp_indicator\"\", \"\"text\"\"], [\"\"occupational_category\"\", \"\"text\"\"], [\"\"occupational_category_code\"\", \"\"text\"\"], [\"\"occupational_group\"\", \"\"text\"\"], [\"\"occupational_group_code\"\", \"\"text\"\"], [\"\"occupational_series\"\", \"\"text\"\"], [\"\"occupational_series_code\"\", \"\"text\"\"], [\"\"pay_basis\"\", \"\"text\"\"], [\"\"pay_basis_code\"\", \"\"text\"\"], [\"\"pay_plan\"\", \"\"text\"\"], [\"\"pay_plan_code\"\", \"\"text\"\"], [\"\"personnel_office_identifier_code\"\", \"\"text\"\"], [\"\"position_occupied\"\", \"\"text\"\"], [\"\"position_occupied_code\"\", \"\"text\"\"], [\"\"service_computation_date_leave\"\", \"\"text\"\"], [\"\"snapshot_yyyymm\"\", \"\"text\"\"], [\"\"stem_occupation\"\", \"\"text\"\"], [\"\"stem_occupation_type\"\", \"\"text\"\"], [\"\"step_or_rate_type\"\", \"\"text\"\"], [\"\"step_or_rate_type_code\"\", \"\"text\"\"], [\"\"supervisory_status\"\", \"\"text\"\"], [\"\"supervisory_status_code\"\", \"\"text\"\"], [\"\"tenure\"\", \"\"text\"\"], [\"\"tenure_code\"\", \"\"text\"\"], [\"\"veteran_indicator\"\", \"\"text\"\"], [\"\"work_schedule\"\", \"\"text\"\"], [\"\"work_schedule_code\"\", \"\"text\"\"]]\",PASS,,TV5 — Codex kiểm theo yêu cầu người dùng\nL3-02,employment: every loaded source cell equals Parquet,0,0,PASS,\"3200000 source cells compared; special cases {'LEADING_ZERO': 202417, 'REDACTED': 320196, 'NULL': 3018}\",TV5 — Codex kiểm theo yêu cầu người dùng\nL3-04,employment: independently reproduce candidate-key review sample counts,\"[31, 426, 16004, 55, 0]\",\"[31, 426, 16004, 55, 0]\",PASS,docs/TV3_week1_erd_review.md (historical sample scope),TV5 — Codex kiểm theo yêu cầu người dùng\nL3-02,sql_checks_employment,0,0,PASS,sql_checks_employment.txt,TV5 — Codex kiểm theo yêu cầu người dùng\nL3-02,key_profile_employment,0,0,PASS,key_profile_employment.txt,TV5 — Codex kiểm theo yêu cầu người dùng\nL3-02,load_separations,0,0,PASS,load_separations.txt,TV5 — Codex kiểm theo yêu cầu người dùng\nL3-02,\"separations: count, unique ordinal, bounds, checksum\",\"[24088, 24088, 1, 24088, 0]\",\"[24088, 24088, 1, 24088, 0]\",PASS,,TV5 — Codex kiểm theo yêu cầu người dùng\nL3-02,separations: all raw fields are preserved as text,\"[[\"\"age_bracket\"\", \"\"text\"\"], [\"\"agency\"\", \"\"text\"\"], [\"\"agency_code\"\", \"\"text\"\"], [\"\"agency_subelement\"\", \"\"text\"\"], [\"\"agency_subelement_code\"\", \"\"text\"\"], [\"\"annualized_adjusted_basic_pay\"\", \"\"text\"\"], [\"\"appointment_not_to_exceed_date\"\", \"\"text\"\"], [\"\"appointment_type\"\", \"\"text\"\"], [\"\"appointment_type_code\"\", \"\"text\"\"], [\"\"bargaining_unit\"\", \"\"text\"\"], [\"\"bargaining_unit_code\"\", \"\"text\"\"], [\"\"bargaining_unit_status\"\", \"\"text\"\"], [\"\"cfo_act_agency_indicator\"\", \"\"text\"\"], [\"\"consolidated_statistical_area\"\", \"\"text\"\"], [\"\"consolidated_statistical_area_code\"\", \"\"text\"\"], [\"\"core_based_statistical_area\"\", \"\"text\"\"], [\"\"core_based_statistical_area_code\"\", \"\"text\"\"], [\"\"count\"\", \"\"text\"\"], [\"\"department\"\", \"\"text\"\"], [\"\"department_code\"\", \"\"text\"\"], [\"\"drp_indicator\"\", \"\"text\"\"], [\"\"duty_station_city\"\", \"\"text\"\"], [\"\"duty_station_code\"\", \"\"text\"\"], [\"\"duty_station_country\"\", \"\"text\"\"], [\"\"duty_station_country_code\"\", \"\"text\"\"], [\"\"duty_station_county\"\", \"\"text\"\"], [\"\"duty_station_county_code\"\", \"\"text\"\"], [\"\"duty_station_state\"\", \"\"text\"\"], [\"\"duty_station_state_abbreviation\"\", \"\"text\"\"], [\"\"duty_station_state_country_territory_code\"\", \"\"text\"\"], [\"\"education_level\"\", \"\"text\"\"], [\"\"education_level_bracket\"\", \"\"text\"\"], [\"\"education_level_code\"\", \"\"text\"\"], [\"\"flsa_category\"\", \"\"text\"\"], [\"\"flsa_category_code\"\", \"\"text\"\"], [\"\"grade\"\", \"\"text\"\"], [\"\"length_of_service_years\"\", \"\"text\"\"], [\"\"locality_pay_area\"\", \"\"text\"\"], [\"\"locality_pay_area_code\"\", \"\"text\"\"], [\"\"nsftp_indicator\"\", \"\"text\"\"], [\"\"occupational_category\"\", \"\"text\"\"], [\"\"occupational_category_code\"\", \"\"text\"\"], [\"\"occupational_group\"\", \"\"text\"\"], [\"\"occupational_group_code\"\", \"\"text\"\"], [\"\"occupational_series\"\", \"\"text\"\"], [\"\"occupational_series_code\"\", \"\"text\"\"], [\"\"pathways_group\"\", \"\"text\"\"], [\"\"pay_basis\"\", \"\"text\"\"], [\"\"pay_basis_code\"\", \"\"text\"\"], [\"\"pay_plan\"\", \"\"text\"\"], [\"\"pay_plan_code\"\", \"\"text\"\"], [\"\"personnel_action_effective_date_yyyymm\"\", \"\"text\"\"], [\"\"personnel_office_identifier_code\"\", \"\"text\"\"], [\"\"position_occupied\"\", \"\"text\"\"], [\"\"position_occupied_code\"\", \"\"text\"\"], [\"\"separation_category\"\", \"\"text\"\"], [\"\"separation_category_code\"\", \"\"text\"\"], [\"\"service_computation_date_leave\"\", \"\"text\"\"], [\"\"stem_occupation\"\", \"\"text\"\"], [\"\"stem_occupation_type\"\", \"\"text\"\"], [\"\"step_or_rate_type\"\", \"\"text\"\"], [\"\"step_or_rate_type_code\"\", \"\"text\"\"], [\"\"supervisory_status\"\", \"\"text\"\"], [\"\"supervisory_status_code\"\", \"\"text\"\"], [\"\"tenure\"\", \"\"text\"\"], [\"\"tenure_code\"\", \"\"text\"\"], [\"\"veteran_indicator\"\", \"\"text\"\"], [\"\"work_schedule\"\", \"\"text\"\"], [\"\"work_schedule_code\"\", \"\"text\"\"]]\",\"[[\"\"age_bracket\"\", \"\"text\"\"], [\"\"agency\"\", \"\"text\"\"], [\"\"agency_code\"\", \"\"text\"\"], [\"\"agency_subelement\"\", \"\"text\"\"], [\"\"agency_subelement_code\"\", \"\"text\"\"], [\"\"annualized_adjusted_basic_pay\"\", \"\"text\"\"], [\"\"appointment_not_to_exceed_date\"\", \"\"text\"\"], [\"\"appointment_type\"\", \"\"text\"\"], [\"\"appointment_type_code\"\", \"\"text\"\"], [\"\"bargaining_unit\"\", \"\"text\"\"], [\"\"bargaining_unit_code\"\", \"\"text\"\"], [\"\"bargaining_unit_status\"\", \"\"text\"\"], [\"\"cfo_act_agency_indicator\"\", \"\"text\"\"], [\"\"consolidated_statistical_area\"\", \"\"text\"\"], [\"\"consolidated_statistical_area_code\"\", \"\"text\"\"], [\"\"core_based_statistical_area\"\", \"\"text\"\"], [\"\"core_based_statistical_area_code\"\", \"\"text\"\"], [\"\"count\"\", \"\"text\"\"], [\"\"department\"\", \"\"text\"\"], [\"\"department_code\"\", \"\"text\"\"], [\"\"drp_indicator\"\", \"\"text\"\"], [\"\"duty_station_city\"\", \"\"text\"\"], [\"\"duty_station_code\"\", \"\"text\"\"], [\"\"duty_station_country\"\", \"\"text\"\"], [\"\"duty_station_country_code\"\", \"\"text\"\"], [\"\"duty_station_county\"\", \"\"text\"\"], [\"\"duty_station_county_code\"\", \"\"text\"\"], [\"\"duty_station_state\"\", \"\"text\"\"], [\"\"duty_station_state_abbreviation\"\", \"\"text\"\"], [\"\"duty_station_state_country_territory_code\"\", \"\"text\"\"], [\"\"education_level\"\", \"\"text\"\"], [\"\"education_level_bracket\"\", \"\"text\"\"], [\"\"education_level_code\"\", \"\"text\"\"], [\"\"flsa_category\"\", \"\"text\"\"], [\"\"flsa_category_code\"\", \"\"text\"\"], [\"\"grade\"\", \"\"text\"\"], [\"\"length_of_service_years\"\", \"\"text\"\"], [\"\"locality_pay_area\"\", \"\"text\"\"], [\"\"locality_pay_area_code\"\", \"\"text\"\"], [\"\"nsftp_indicator\"\", \"\"text\"\"], [\"\"occupational_category\"\", \"\"text\"\"], [\"\"occupational_category_code\"\", \"\"text\"\"], [\"\"occupational_group\"\", \"\"text\"\"], [\"\"occupational_group_code\"\", \"\"text\"\"], [\"\"occupational_series\"\", \"\"text\"\"], [\"\"occupational_series_code\"\", \"\"text\"\"], [\"\"pathways_group\"\", \"\"text\"\"], [\"\"pay_basis\"\", \"\"text\"\"], [\"\"pay_basis_code\"\", \"\"text\"\"], [\"\"pay_plan\"\", \"\"text\"\"], [\"\"pay_plan_code\"\", \"\"text\"\"], [\"\"personnel_action_effective_date_yyyymm\"\", \"\"text\"\"], [\"\"personnel_office_identifier_code\"\", \"\"text\"\"], [\"\"position_occupied\"\", \"\"text\"\"], [\"\"position_occupied_code\"\", \"\"text\"\"], [\"\"separation_category\"\", \"\"text\"\"], [\"\"separation_category_code\"\", \"\"text\"\"], [\"\"service_computation_date_leave\"\", \"\"text\"\"], [\"\"stem_occupation\"\", \"\"text\"\"], [\"\"stem_occupation_type\"\", \"\"text\"\"], [\"\"step_or_rate_type\"\", \"\"text\"\"], [\"\"step_or_rate_type_code\"\", \"\"text\"\"], [\"\"supervisory_status\"\", \"\"text\"\"], [\"\"supervisory_status_code\"\", \"\"text\"\"], [\"\"tenure\"\", \"\"text\"\"], [\"\"tenure_code\"\", \"\"text\"\"], [\"\"veteran_indicator\"\", \"\"text\"\"], [\"\"work_schedule\"\", \"\"text\"\"], [\"\"work_schedule_code\"\", \"\"text\"\"]]\",PASS,,TV5 — Codex kiểm theo yêu cầu người dùng\nL3-02,separations: every loaded source cell equals Parquet,0,0,PASS,\"1662072 source cells compared; special cases {'NULL': 47309, 'LEADING_ZERO': 92691, 'REDACTED': 126966}\",TV5 — Codex kiểm theo yêu cầu người dùng\nL3-02,sql_checks_separations,0,0,PASS,sql_checks_separations.txt,TV5 — Codex kiểm theo yêu cầu người dùng\nL3-02,key_profile_separations,0,0,PASS,key_profile_separations.txt,TV5 — Codex kiểm theo yêu cầu người dùng\nL3-02,rerun_accessions,0,0,PASS,rerun_accessions.txt,TV5 — Codex kiểm theo yêu cầu người dùng\nL3-02,Successful rerun preserves all rows and values,\"[7153, \"\"ef98a42ce1370ae5062903ed5f1f3865\"\"]\",\"[7153, \"\"ef98a42ce1370ae5062903ed5f1f3865\"\"]\",PASS,,TV5 — Codex kiểm theo yêu cầu người dùng\nL3-02,reject_wrong_checksum,1,1,PASS,reject_wrong_checksum.txt,TV5 — Codex kiểm theo yêu cầu người dùng\nL3-02,Wrong checksum leaves previous committed target unchanged,\"[7153, \"\"ef98a42ce1370ae5062903ed5f1f3865\"\"]\",\"[7153, \"\"ef98a42ce1370ae5062903ed5f1f3865\"\"]\",PASS,,TV5 — Codex kiểm theo yêu cầu người dùng\nL3-02,Injected post-COPY failure actually occurs,true,true,PASS,,TV5 — Codex kiểm theo yêu cầu người dùng\nL3-02,Transaction rollback restores all previous committed rows,\"[7153, \"\"ef98a42ce1370ae5062903ed5f1f3865\"\"]\",\"[7153, \"\"ef98a42ce1370ae5062903ed5f1f3865\"\"]\",PASS,,TV5 — Codex kiểm theo yêu cầu người dùng\nL3-01,environment_final_tables,0,0,PASS,environment_final_tables.txt,TV5 — Codex kiểm theo yêu cầu người dùng\n",
      "sha256": "dfe0cfa55fe4ebb69866397cd25d29216f111f33c4eb10e1c2e65dfb053af29a"
    },
    {
      "id": "final-decisions",
      "title": "Kết luận toàn bộ TV5 và issue đã chốt",
      "path": "reports/TV5_status_review_20261129.md",
      "meaning": "Hồ sơ ban đầu 8/9 đạt. L2-02 được kiểm bổ sung và chốt sau PR #62; xem kết luận mới nhất.",
      "text": "# Xác minh công việc TV5 và chốt issue — 29/11/2026\n\n> **Cập nhật sau bản ghi này:** [review PR #60/#61/#62](PR_60_61_62_review_20261129.md) đã kiểm đạt Duty Stations bổ sung, chốt L2-02/#8 DONE/PASS và nhận phần backend/review ETL. Những kết quả 8/9 và thiếu Duty Stations bên dưới là lịch sử trước PR #62; được giữ để truy vết, không phải trạng thái hiện tại.\n\nCodex rà soát và chốt trong phạm vi được TV1 yêu cầu trực tiếp. Hai task L5-01/L5-02 đã có xác nhận TV1 trước đó; không tạo chữ ký của thành viên khác. [Quyết định và nguồn ủy quyền](../evidence/TV5_week1/final_review_20261129/decision.json).\n\n## Những gì TV5 đã làm\n\n| Phần việc | Kết quả và bằng chứng | Trạng thái cuối |\n|---|---|---|\n| L5-01: kế hoạch và ma trận nghiệm thu | Đủ Q01–Q15, C01–C11, expected/actual/evidence, owner và sổ lỗi. [Test plan](../tests/test_plan.md), [xác nhận TV1](../evidence/TV5_week1/TV1_acceptance_20261129.md). | DONE / PASS, đóng #34 |\n| L5-02: kiểm nguồn và Dictionary | Đủ 12 file, 9.181.290 dòng, 301.504.795 byte; 6.848 phép đo khớp; 64 mục Dictionary, tách NULL/rỗng/REDACTED. [Audit](qa_tv2_profiling_review.md), [review kỹ thuật](TV5_week1_technical_review.md). | DONE / PASS, đóng #35 |\n| Review tuần 1 của TV2 và TV3 | 9 đầu việc, 8 PASS và L2-02 FAIL. Quét nguồn độc lập; 32 kiểm PostgreSQL, đối soát 5.348.476 ô; kiểm rerun/checksum/rollback; xem bằng chứng Windows. [Báo cáo](TV5_upstream_week1_review.md). | Chốt 8 task upstream đạt trong phạm vi tuần 1; không cộng thành 8 task chính TV5 |\n| L5-04: kiểm DB/pipeline | Đã kiểm prototype độc lập: Accessions 7.153, Employment mẫu 50.000, Separations 24.088 và hành vi chạy lại/xử lý lỗi. Chưa kiểm toàn bộ Staging → ODS → Fact → Mart tháng 04. | DOING, #37 mở |\n| L5-05: PK/FK | Đã kiểm thiết kế ERD, grain/khóa kỹ thuật và thống kê khóa mẫu. Chưa có audit độc lập đầy đủ từng quan hệ, HU**, độ phủ, số dòng trước/sau JOIN ở pipeline hiện tại. | DOING, #38 mở |\n| L5-03: công bố | Có checklist và hồ sơ hoãn. Chưa kiểm URL Power BI công khai/ẩn danh/export. | Hoãn, chưa PASS, #36 mở |\n| L5-06…L5-17 | Chưa có bằng chứng TV5 hoàn tất MVP SQL–DAX, full 12-file pipeline, rerun full, 10 KPI, benchmark độc lập, public QA, regression, lessons learned, gói cuối và tổng duyệt. | TODO; #39 còn mở |\n\n## Kiểm chứng lại ở lượt chốt\n\n- Kiểm hồ sơ tuần 1: **131/131 PASS**. Đây là kiểm tính nhất quán và nguồn gốc bằng chứng, không phải 131 test toàn hệ thống đã thực thi.\n- Đối chiếu lại hash 20 đầu vào được bảo vệ: không đổi. Kiểm lại tài liệu nguồn: **26/27 điều kiện PASS**; một điều kiện FAIL đúng là thiếu bản lưu Duty Stations của TV2.\n- Kết quả DB đã lưu: **32/32 PASS**, đúng phạm vi prototype. Không gọi kết quả này là kiểm toàn bộ G2/G3; không tuyên bố vừa kiểm lại Windows.\n\n## Issue đủ điều kiện đóng sau review\n\n| Issue | Task | Phạm vi được chấp nhận |\n|---|---|---|\n| #7 | L2-01 | Inventory, checksum và schema 12 file |\n| #9 | L2-03 | Dictionary và đo chất lượng trường cốt lõi |\n| #10 | L2-04 | ERD thiết kế nguồn; quan hệ chưa xác minh giữ PARTIAL |\n| #11 | L2-05 | Taxonomy và dòng dữ liệu nguồn |\n| #21 | L3-01 | Môi trường/cấu hình mẫu, replay QA PostgreSQL 17.12 |\n| #22 | L3-02 | Prototype và phần Separations tháng 04; Employment chỉ kiểm mẫu |\n| #23 | L3-03 | Kiến trúc, cách bàn giao và bằng chứng TV4 kết nối Windows |\n| #24 | L3-04 | Phản biện ERD và khóa ứng viên, không nghiệm thu business FK full |\n| #34 | L5-01 | Kế hoạch kiểm thử tuần 1 |\n| #35 | L5-02 | Audit nguồn/Dictionary tuần 1 |\n\n**#8 / L2-02 giữ DOING / FAIL:** TV2 cần lưu export/bản chụp Duty Stations và provenance gồm URL, ngày lấy, đường dẫn, SHA-256, phạm vi/kỳ áp dụng. TV5 kiểm lại sau khi bổ sung. R03 vẫn mở; R01 đã được thầy chấp thuận theo TV1.\n\n**Đã xác minh phản hồi GitHub:** cả 10 issue trong bảng đã CLOSED; #8/#36/#37/#38/#39 vẫn OPEN với kết luận cập nhật. [Bản ghi phản hồi đồng bộ](../evidence/TV5_week1/final_review_20261129/github_issue_sync.json).\n\n## Tiến độ và bước tiếp\n\nTV5 vẫn có **2/17 task được nghiệm thu**, **2 task DOING**, **13 task TODO (gồm L5-03 hoãn)**. Trong phạm vi tuần 1–3: 2/9 nghiệm thu. Không đổi mẫu số hoặc tính việc hoãn là PASS.\n\nTV5 tiếp tục #37 kiểm đủ ba file tháng 04 từ nguồn tới Mart; #38 xuất audit từng quan hệ; sau đó #39 đối soát SQL–DAX cùng phiên bản PBIX/filter với TV4. Giữ riêng số tự kiểm của TV3/TV4 và kết quả QA độc lập.\n",
      "sha256": "43eab6689d63cf129a36c0760cede7d84ac0cb9d4297f1aae81795b06a261edc"
    },
    {
      "id": "issue-sync",
      "title": "10 issue đã đóng và 5 issue giữ mở",
      "path": "evidence/TV5_week1/final_review_20261129/github_issue_sync.json",
      "meaning": "Hồ sơ ban đầu 8/9 đạt. L2-02 được kiểm bổ sung và chốt sau PR #62; xem kết luận mới nhất.",
      "text": "{\n  \"recorded_date\": \"2026-11-29\",\n  \"repository\": \"Linhlss/KDL-2026.1---Nhom13\",\n  \"review_commit\": \"5ee4d27bf4c87038dd2aed699d9e17b4aa18f1c3\",\n  \"closed\": [\n    {\n      \"issue\": 7,\n      \"task\": \"L2-01\",\n      \"state\": \"closed\",\n      \"state_reason\": \"completed\",\n      \"url\": \"https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/7\"\n    },\n    {\n      \"issue\": 9,\n      \"task\": \"L2-03\",\n      \"state\": \"closed\",\n      \"state_reason\": \"completed\",\n      \"url\": \"https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/9\"\n    },\n    {\n      \"issue\": 10,\n      \"task\": \"L2-04\",\n      \"state\": \"closed\",\n      \"state_reason\": \"completed\",\n      \"url\": \"https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/10\"\n    },\n    {\n      \"issue\": 11,\n      \"task\": \"L2-05\",\n      \"state\": \"closed\",\n      \"state_reason\": \"completed\",\n      \"url\": \"https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/11\"\n    },\n    {\n      \"issue\": 21,\n      \"task\": \"L3-01\",\n      \"state\": \"closed\",\n      \"state_reason\": \"completed\",\n      \"url\": \"https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/21\"\n    },\n    {\n      \"issue\": 22,\n      \"task\": \"L3-02\",\n      \"state\": \"closed\",\n      \"state_reason\": \"completed\",\n      \"url\": \"https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/22\"\n    },\n    {\n      \"issue\": 23,\n      \"task\": \"L3-03\",\n      \"state\": \"closed\",\n      \"state_reason\": \"completed\",\n      \"url\": \"https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/23\"\n    },\n    {\n      \"issue\": 24,\n      \"task\": \"L3-04\",\n      \"state\": \"closed\",\n      \"state_reason\": \"completed\",\n      \"url\": \"https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/24\"\n    },\n    {\n      \"issue\": 34,\n      \"task\": \"L5-01\",\n      \"state\": \"closed\",\n      \"state_reason\": \"completed\",\n      \"url\": \"https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/34\"\n    },\n    {\n      \"issue\": 35,\n      \"task\": \"L5-02\",\n      \"state\": \"closed\",\n      \"state_reason\": \"completed\",\n      \"url\": \"https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/35\"\n    }\n  ],\n  \"open\": [\n    {\n      \"issue\": 8,\n      \"status\": \"DOING / FAIL\",\n      \"state\": \"open\",\n      \"url\": \"https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/8\"\n    },\n    {\n      \"issue\": 36,\n      \"status\": \"TODO — HOÃN, CHƯA KIỂM\",\n      \"state\": \"open\",\n      \"url\": \"https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/36\"\n    },\n    {\n      \"issue\": 37,\n      \"status\": \"DOING — MỚI KIỂM PROTOTYPE\",\n      \"state\": \"open\",\n      \"url\": \"https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/37\"\n    },\n    {\n      \"issue\": 38,\n      \"status\": \"DOING — ĐÃ KIỂM THIẾT KẾ/ KHÓA MẪU\",\n      \"state\": \"open\",\n      \"url\": \"https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/38\"\n    },\n    {\n      \"issue\": 39,\n      \"status\": \"TODO — CHƯA CÓ QA SQL–DAX ĐỘC LẬP\",\n      \"state\": \"open\",\n      \"url\": \"https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/39\"\n    }\n  ],\n  \"source\": \"Phản hồi GitHub connector sau mỗi lần cập nhật; không suy từ tracker.\"\n}\n",
      "sha256": "ca6c0374ebc5105b375a0df39e19511b25e127e1e9ed7767ef0d107970eee570"
    },
    {
      "id": "pr-review-followup",
      "title": "Review PR #60/#61/#62 và chốt L2-02",
      "path": "reports/PR_60_61_62_review_20261129.md",
      "meaning": "Kết luận hiện tại; giữ nguyên bằng chứng QA trước đó.",
      "text": "# Review PR #60, #61 và #62 — 29/11/2026\n\n**Người kiểm:** Codex theo yêu cầu trực tiếp của TV1: review kỹ, merge phần đạt, đóng issue đạt và cập nhật tracker. Không ký thay TV2/TV3/TV4/TV5. Kết quả này không phải nghiệm thu toàn bộ G3 hoặc Power BI.\n\n## Phạm vi và kết luận\n\n| PR | Head được kiểm | Kết luận | Nội dung nhận |\n| --- | --- | --- | --- |\n| [#60](https://github.com/Linhlss/KDL-2026.1---Nhom13/pull/60) | `160f4795476568b1f87f124a8f9115b1c5d76004` | PASS phạm vi backend | Gộp quy tắc TV2/TV1; Mart category; K10 tách coverage chính thức và tra mã DW; SQL tham chiếu, benchmark và gói khôi phục |\n| [#61](https://github.com/Linhlss/KDL-2026.1---Nhom13/pull/61) | `5513bc578a26a1e7e5d2eed5bf884e068bd0c4e2` | PASS phạm vi review ETL/bằng chứng | TV3 kiểm độc lập main và PR60; sửa báo cáo lấy danh mục/số dòng bàn giao thật thay số ghi cứng |\n| [#62](https://github.com/Linhlss/KDL-2026.1---Nhom13/pull/62) | `0fc2b7a437dc5fa22883aadb408768a4a3f3e020` | PASS bổ sung L2-02 | Bản export Duty Stations thật, manifest có URL/ngày/SHA/phạm vi và cảnh báo lịch sử 2025 chưa xác minh |\n\nĐã ghép cả ba head với main `c372e7edc6b1593c1e291e7079468d75f4823860` trong checkout riêng; không xung đột. PR #48 không thuộc lần merge này.\n\n## Kiểm trực tiếp và đối chiếu hồ sơ\n\n- **Chạy mới trên bản ghép:** năm regression `g2_source_checks`, `g2_model_checks`, `g2_replay_checks`, `g3_full_checks`, `g2_coverage_checks` và bộ tình huống độc lập `review_checks`. Cả sáu exit 0. [Kết quả và thời điểm](../evidence/PR_review_606162/regression_results.json), các log cùng thư mục.\n- **Các tình huống được kiểm:** Unknown key 0 giữ trong tổng category; không nhân dòng khi lookup có khóa trùng; mã có số 0 đầu không đổi; NULL/rỗng/REDACTED phân loại riêng; benign label dùng nhãn TV2, HOLD vẫn Unknown; J06 đúng vai trò tháng; FULL JOIN giữ cơ quan chỉ có event; Mart sai và snapshot tham chiếu trùng khóa phải từ chối/rollback; DDL chuyển giao lệch phải bị chặn; K10 audit sai SHA bị từ chối và mẫu số 0 không sinh tỷ lệ.\n- **Hồ sơ full-run độc lập của TV3 trong PR61:** đối chiếu manifest, exit code, count, digest và hash bảy file ETL của PR60 với đúng mã đã ghép. Main: 84 J06 PASS + 12 DAX PENDING, 152 quality PASS, rerun 15/15. PR60: 84 + 12, 152 PASS, rerun 17/17. Fact lần lượt 9.057.997 / 30.782 / 92.511 dòng; 15 phạm vi chung không đổi. Đây là kiểm lại hồ sơ full-run của TV3, không gọi là một lượt nạp mới 12 file do Codex thực hiện trong lần review này.\n- **Kiểm DB đầy đủ hiện có:** SQL08 chạy chỉ đọc trên DB G3 giữ lại của PR60. **Khôi phục thật vào DB tạm:** aggregate dump và schema SQL đều exit 0; không sửa DB dự án. [Kết quả artifact](../evidence/PR_review_606162/artifact_results.json).\n- **Dump:** SHA-256 `3b467c0049ac56ba973ebea4952486d4052631cb71baf99d421c456c9b66dbd7`, 53.139 byte. Bảy bảng sau restore có 9 / 521 / 53 / 510 / 361 / 1.697 / 104 dòng, theo thứ tự danh mục chuyển giao. Tổng category bằng K06/K07 cả bốn kỳ. K10 có 104 dòng, chỉ 2 dòng có tỷ lệ chính thức và 20 dòng có số đo tra mã DW. Không chuyển các giá trị DW gần 100% thành VERIFIED.\n- **Duty Stations:** SHA-256 `eb44e38e597b0f8e6798ad69462ebe22aef0649065f690c59d297d49737dc523`, 2.151.113 byte; US 43.161 dòng, Other 4.642 dòng; 47.803 mã duy nhất lưu dạng text, dài 9 ký tự, 5.371 mã bắt đầu bằng 0. Manifest ghi nguồn chính thức và giới hạn kỳ áp dụng. Không đổi `duty_station_code` lịch sử 2025 từ PARTIAL sang VERIFIED.\n- **Benchmark:** kiểm lại đủ 18 lần đo, 6 nhóm × 3 lần và median khớp CSV/JSON; cùng máy/cấu hình. Kết quả có cả trường hợp index Employment chậm hơn, không hứa mọi index đều tăng tốc. Chưa thay cho TV5 replay benchmark.\n\n**Kiểm số bảng trong báo cáo:** diff riêng PR61 có ngữ cảnh cũ “15 bảng”, nhưng bản ghép giữ đúng thay đổi từ PR60 dùng `len(rerun)`. Mã sau merge đã mô tả theo số thực tế, không cần sửa thêm.\n\n## Chốt issue theo đúng điều kiện nhận\n\n| Issue | Xử lý sau merge | Căn cứ / phần còn thiếu |\n| --- | --- | --- |\n| [#8](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/8), L2-02 | Đóng; DONE/PASS | Bổ sung đã kiểm Duty Stations, nguồn/provenance đủ phạm vi task. TV1 chốt qua Codex; giữ reviewer phân công TV5 trong tracker và giữ cột N tự báo |\n| [#50](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/50) | Đóng | TV3 đã xác nhận bảy thay đổi, chạy regression/full-run riêng, PR61 sửa lỗi biên bản còn sót; TV1 review kỹ thuật đạt |\n| [#53](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/53) | Đóng | TV2 xác nhận nghiệp vụ/K10 và TV3 xác nhận ETL, giữ đủ cả hai logic, regression và full-run đạt; PR60 được nhận |\n| [#51](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/51) | Đóng phạm vi đầu vào category | Backend PASS; TV4 xác nhận grain/restore đúng dump và dùng category trong [PR48 tại 3af3ec6](https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/3af3ec6d97d2b48aa267db866200d458f0a7fd1e/docs/12_week3_result.md). Đã mở kiểm ảnh checksum và bảng category tháng 04, khớp 7.153/24.088. Ghi lại căn cứ ở #32/#51, không nghiệm thu toàn dashboard |\n| [#52](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/52) | REVIEW, giữ mở | Contract K10 đã chốt lại ở #53, backend PASS. Còn nghiệm thu hiển thị/chú thích D1–D3 và TV5 đối chiếu tháng bằng SQL Fact |\n| [#54](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/54) | REVIEW, giữ mở | SQL tham chiếu có; 74 dòng đối soát chung vẫn PENDING_TV4, DAX chưa điền/nghiệm thu độc lập |\n| [#55](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/55) | REVIEW, giữ mở | Có benchmark của TV1, TV5 chưa replay độc lập theo điều kiện nhận |\n| [#56](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/56) | REVIEW, giữ mở | Dump/schema restore PASS. Còn kiểm runbook end-to-end trên Windows bởi người nhận, không suy ra từ restore aggregate |\n\nKhông đóng #37–#39 hoặc #59 từ các PR này. Không đánh đồng việc merge với nghiệm thu toàn bộ task L3-10…L3-16. Công bố vẫn hoãn theo quyết định TV1 trước đó.\n\n## Tracker và bước tiếp theo\n\nL2-02 chuyển DOING/FAIL → DONE/PASS, nguồn xác nhận **TV1 — Codex review PR #62 theo yêu cầu**. Cột N tự báo và cột J phân công giữ nguyên. L3-10…L3-16 cập nhật link/bằng chứng và phần chờ, giữ REVIEW cho đến khi đủ điều kiện task. Tổng toàn nhóm **16 DONE, 26 REVIEW, 14 DOING, 36 TODO**, tức **16/92 task được nghiệm thu (17,4%)**. Đây là tỷ lệ task, không phải ước lượng lượng công sức đã làm.\n\nTracker repo và snapshot dữ liệu biểu đồ được cập nhật cùng commit. Google Sheets không được ghi là đã đồng bộ khi phiên hiện tại không có kết nối; xem [biên nhận đồng bộ](../evidence/PR_review_606162/tracker_sync.json). Giữ nguyên link Google Sheets, không tạo bản thay thế.\n\nTV4 đã nhận đầu vào category; tiếp tục chốt #52 và dashboard đầy đủ; TV5 replay/đối soát đúng phạm vi #37–#39 và benchmark #55; TV3 hỗ trợ #54/#56. TV2 tiếp tục miền mã lịch sử PARTIAL, không cần làm lại bản lưu Duty Stations đã được nhận.\n",
      "sha256": "f92caeb30e845e57d19f9780bfe9f970bea022a5ffb9325232d4b86b97629ac4"
    },
    {
      "id": "tv4-week1-review",
      "title": "TV4 tuần 1: ba task đã nghiệm thu",
      "path": "reports/TV4_week1_review_20261130.md",
      "meaning": "Thử khả năng/thiết kế/bus matrix nháp; public vẫn hoãn, L4-04 còn DOING.",
      "text": "# Nghiệm thu ba task tuần 1 của TV4 — 30/11/2026\n\n**Nguồn ủy quyền:** TV1 yêu cầu trong hội thoại: “Review nốt 3 task tuần 1 của TV4… cái nào đạt thì đóng issue và cập nhật tracker… public vẫn hoãn đến khi hoàn thiện dự án.” **Người kiểm:** Codex theo yêu cầu TV1. Không tạo xác nhận cá nhân mới của TV2/TV3/TV5.\n\nĐối chiếu main `858b8acdbe8000dec51a61787ac5969636d9f2d5`, sản phẩm TV4 đã merge từ các tuần trước, và phản hồi TV2/TV4 ở #32. Bản TV4 tuần 3 `3af3ec6` được đọc làm ngữ cảnh, không merge PR #48 trong lần này. Không chạy Power BI mới hoặc tạo link public.\n\n## Kết luận theo task\n\n| Task | Kết quả | Sản phẩm và lý do nhận |\n|---|---|---|\n| **L4-01 / #12** | **DONE/PASS thử khả năng công bố** | Có báo cáo thử số tổng hợp; ảnh Desktop báo Publishing Success và ảnh Service chặn tạo embed code; tài liệu đã nêu lựa chọn xử lý. Điều kiện task cho phép ảnh lỗi kèm phương án. Đã ghi rõ public chưa được nghiệm thu và hoãn theo TV1 |\n| **L4-02 / #31** | **DONE/PASS thiết kế D1–D3 sau chỉnh sửa** | Đủ persona, câu hỏi, KPI, kỳ đo, filter, bố cục, tương tác, DAX/SQL dự kiến và câu chuyện. Đã chỉnh nhầm kỳ D2, nhóm thiếu kỳ, phạm vi chiều chưa bật và ba SVG dùng để triển khai. Không nhận đây là ba dashboard đã hoàn thiện |\n| **L4-03 / phần tuần 1 của #32** | **DONE/PASS nhóm Dimension và bus matrix nháp** | Ba Fact giữ grain và khóa truy vết; 11 liên kết Fact–Dimension và 8 liên kết Dimension–Mart khớp DDL. Mặc định snapshot/report đúng vai trò, Unknown và trạng thái nhãn còn giới hạn được giữ. Đã sửa K09 và phạm vi Mart. Catalog/SCD tuần 2 chưa được nghiệm thu |\n\n**Phần còn lại của issue gộp #32 được chuyển sang [#63 — L4-04](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/63).** L4-04 vẫn DOING; không biến đóng issue tuần 1 thành hoàn tất L4-04 hoặc L4-05. Các điều kiện xác nhận catalog/SCD/chiều chưa kiểm của TV2–TV3 tiếp tục tại #63.\n\n## Bằng chứng đã mở kiểm\n\n- [`published_to_service.png`](../evidence/TV4_week1/published_to_service.png) thực tế là ảnh **Desktop** có báo cáo `test_publish` và hộp thoại **Publishing to Power BI: Success**. Tên file không phải chứng minh ảnh chụp giao diện Service; tài liệu đã sửa mô tả cho đúng.\n- [`publish_blocked.png`](../evidence/TV4_week1/publish_blocked.png) là ảnh **Service**, báo cáo `test_publish` và thông báo cần quản trị viên bật tạo mã nhúng. Chứng minh kết quả bị chặn trong lần thử cũ; không suy ra trạng thái hiện tại của mọi tài khoản/tenant.\n- Ba PNG wireframe gốc do TV4 nộp được mở kiểm, giữ nguyên byte để truy vết. Ba bản SVG mới [D1](../diagrams/10_wireframe_D1.svg), [D2](../diagrams/10_wireframe_D2.svg), [D3](../diagrams/10_wireframe_D3.svg) được tạo từ bố cục/ý nghĩa đã có, render và kiểm từng ảnh: chữ đọc được, không bị cắt.\n- [`docs/10_dashboard_specs.md`](../docs/10_dashboard_specs.md), [`docs/09_bus_matrix.md`](../docs/09_bus_matrix.md), [Dimension groups](../diagrams/08_dimension_groups.drawio) được đối chiếu [DDL DW](../sql/03_dw_ddl.sql) và [DDL Mart](../sql/04_create_marts.sql). Không đổi ETL, SQL thực thi hoặc schema.\n- Số dòng/baseline dẫn từ [bản dump đã được kiểm restore](../evidence/PR_review_606162/artifact_results.json): Dim 9/521/53, Mart 510/361/1.697/104. Lượt này không ghi là đã restore/nạp lại toàn pipeline.\n\n## Những điểm phát hiện và đã chỉnh khi review\n\n| Trước chỉnh | Bản được chốt |\n|---|---|\n| Chân PNG D2 ghi “mỗi điểm là snapshot” | SVG D2 ghi tháng báo cáo, **lượt hành động**, K08 khác K02. PNG gốc giữ làm lịch sử, không dùng làm hướng dẫn hiện hành |\n| PNG D1/D3 cho thấy nghề/cấp bậc/địa điểm và K09 như có thể bật ngay | Bố cục hiện tại chỉ Month/Agency và category cho D2. Nghề/địa điểm/cấp bậc, heatmap và K09 ghi rõ đang chờ |\n| Bus matrix viết K09 từ Employment “hoặc hai Fact sự kiện” | K09 **chỉ hai snapshot Employment**; chưa bật trước khi xử lý nhóm vắng kỳ/Unknown và đối soát tổng |\n| SQL minh họa D3 tự COALESCE headcount thiếu thành 0 | Giữ NULL/BLANK và cột trạng thái thiếu kỳ; chỉ COALESCE mã để ghép hai phía |\n| Mẫu tìm tháng trước có thể nhảy qua tháng lịch thiếu | Đặc tả yêu cầu đúng tháng lịch liền trước; thiếu kỳ đó trả BLANK. Đo DAX thật vẫn thuộc task tiếp theo |\n| Mô tả cũ chỉ có 2 Mart, category chưa dùng được, Unknown 9,1% | Bus matrix/spec ghi đúng 4 Mart, 8 quan hệ; category Mart đã có. Baseline dump mới Unknown = 0; quy tắc vẫn giữ key 0 khi phát sinh |\n| K10 lẫn độ tra mã trong DW với coverage chính thức | Tách VERIFIED/COMPLETE, eligible 0 hoặc chưa xác minh trả BLANK; dw_* riêng, không chịu lọc agency/category |\n| Tài liệu có checklist ảnh `desktop_report.png` chưa tồn tại và mô tả sai ảnh Service | Mô tả đúng hai ảnh thực có; Desktop đã thể hiện ngay trong ảnh Success, không bịa thêm ảnh |\n| Trạng thái R02 đòi giải quyết tài khoản ngay | Chốt thử khả năng ở L4-01; **hoãn public và kiểm ẩn danh tới khi hoàn thiện dự án** |\n\nCác chỉnh sửa này thuộc tài liệu/thiết kế do Codex thực hiện trong lượt review theo yêu cầu TV1. Không trình bày như TV4 đã tự sửa toàn bộ trước review. Sản phẩm gốc và ảnh gốc vẫn có trong Git history/repo.\n\n## Kết quả kiểm và tracker\n\n[43 điều kiện](../evidence/TV4_week1/review_20261130/review_checks.json) bao gồm đối chiếu DDL/khóa, ảnh gốc giữ nguyên, các giới hạn nghiệp vụ, liên kết và kiểm hình trực quan. Không phải 43 ca chạy Power BI/SQL–DAX; không có nghiệm thu runtime mới trong lượt này.\n\nBa dòng L4-01…03 chuyển REVIEW → DONE, Q=PASS, người chốt **TV1 — Codex review theo yêu cầu 30/11/2026**. Giữ cột N tự báo, J phân công và mọi công thức. L4-04 giữ DOING với link #63; L5-03 giữ TODO/hoãn và chưa PASS.\n\nSau cập nhật: **19 DONE, 23 REVIEW, 14 DOING, 36 TODO** trên 92 task. Tuần 1 **19/21 DONE (90,5%)**; còn L1-01 REVIEW và L5-03 hoãn. TV4 đạt đủ **3/3 task tuần 1**, không phải hoàn tất toàn bộ phần Power BI.\n\nTracker trong repo và snapshot dữ liệu biểu đồ được đồng bộ theo [biên nhận](../evidence/TV4_week1/review_20261130/tracker_sync.json). Google Sheets và website đang xuất bản không được ghi là đã đồng bộ khi phiên này chưa có kết nối; bản file Excel có đường dẫn tải ổn định được bàn giao riêng.\n\n## Public vẫn hoãn\n\nL5-03 / [#36](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/36), Q13 và kiểm công bố cuối kỳ **chưa PASS**. Việc chốt L4-01 không có nghĩa người ngoài đã xem được báo cáo. Khi dự án hoàn thiện, TV4 chuẩn bị model tổng hợp và phương án publish; TV5 kiểm ẩn danh/model/export theo [checklist](../tests/publication_precheck.md), TV1 mới chốt kết quả công bố. Không thay đổi quyền truy cập, tạo tài khoản hoặc tạo mã nhúng trong lần review này.\n",
      "sha256": "dbe831a21dba189bd3034729d261b27ef30f46aba948ae1bc099290fa4981d04"
    },
    {
      "id": "tv1-scope-review",
      "title": "L1-01: phạm vi và board đã nghiệm thu",
      "path": "reports/L1_01_review_20261130.md",
      "meaning": "Task chuẩn bị đã đạt; #64 thông báo/lịch vẫn mở, public vẫn hoãn.",
      "text": "# Review L1-01 — phạm vi và bảng công việc, 30/11/2026\n\n**Yêu cầu TV1:** review phần còn thiếu của L1-01, hoàn thiện phần có thể làm và đưa lên repo; public vẫn hoãn. **Người kiểm/thực hiện:** Codex theo yêu cầu TV1; không ghi TV4/TV2/TV5 đã ký thay. Base đã kiểm: `587d236bf5fd215c7e32d6901c34c278eac770a2`.\n\n## Kết luận\n\n**L1-01 DONE/PASS trong phạm vi bản quyết định và bảng công việc** sau các cập nhật bên dưới. Điều kiện nhận ban đầu là tài liệu có trạng thái quyết định, người chịu trách nhiệm, đề tài, ba dashboard, baseline, ngưỡng dung lượng, ưu tiên, vai trò và lịch trình bày dự kiến.\n\nIssue #1 sau review 28/11 yêu cầu đồng bộ scope/board với sản phẩm hiện có và tiếp tục theo dõi thông báo hành chính; cho phép tách phần sau sang issue riêng nếu gắn link. Đã làm đúng phương án này: [#64](https://github.com/Linhlss/KDL-2026.1---Nhom13/issues/64) **vẫn TODO/NEED_CONFIRMATION**, không coi việc chuyển issue là đã xác minh hạn/lịch.\n\n## Những gì đã hoàn thiện được\n\n| Phần | Trước review | Sau cập nhật |\n|---|---|---|\n| [Phạm vi](../docs/00_scope_decisions.md) | REVIEW từ 11/11, còn “chưa triển khai”, tối thiểu 2 Mart; không thể hiện rõ sản phẩm hiện có | Có quyết định/owner/bằng chứng; giữ mục tiêu ít nhất 2 Mart, ghi **đã xây 4 Mart**, 12 file/3 Fact; tách phần đã chạy và phần chưa nghiệm thu |\n| Baseline và xác nhận giảng viên | Đã có 100 MB và chấp thuận ERD | Giữ đúng hai xác nhận; đối chiếu 301.504.795 byte và 9.181.290 bản ghi qua kỳ với inventory/log. Không yêu cầu hỏi lại, không coi thầy đã xác minh mọi khóa |\n| D1–D3 và giới hạn | Mục tiêu tổng quát, dễ nhầm với dashboard đã xong | Ghi đúng thiết kế hiện tại: D1 một snapshot, D2 lượt tháng báo cáo/category, D3 hai snapshot; K09 chỉ Employment/tạm ẩn, K05/chiều chưa có bảng chưa bật; K10 official khác dw_* |\n| [Board](../docs/00_task_board.md) | Nhiều lớp trạng thái cũ xen nhau, các bảng còn ghi task/PR đã qua là đang chờ | Một board hiện hành, task tuần 1 và tổng nhóm khớp tracker; việc tiếp theo theo vai trò và issue. [Bản cũ](../docs/history/00_task_board_before_L1_01_20261130.md) giữ để truy vết, đổi đường dẫn tương đối theo vị trí lưu |\n| Lịch và phân công | 39 ngày nhưng chưa có lịch thật; chưa có khung thời lượng trình bày rõ | Giữ 39 ngày tương đối và TV1–TV5; khung tập trình bày **40 phút** có phần của từng người. Không tự đặt ngày khởi động/hạn nộp hoặc coi thời lượng mẫu 20252 là lịch lớp hiện hành |\n| Mở rộng | Có thể đọc nhầm loader baseline thành tự tìm kỳ mới | P1 vẫn là tự phát hiện/nhận kỳ mới và kiểm chất lượng, **chưa triển khai tự phát hiện từ nguồn**; P2 lệch kỳ vẫn chỉ dự kiến |\n| Các tài liệu dẫn đường | Course requirements còn trỏ theo dõi hành chính vào #1; lịch 18/11 dễ bị hiểu là hiện hành | Chuyển chỗ theo dõi sang #64, đánh dấu lịch giao G2 cũ là lịch sử; sửa phần hiện trạng README. Không sửa nội dung trích nguồn giảng viên |\n| Public | Các tài liệu cũ có phần yêu cầu thử/giải quyết ngay | Giữ quyết định hoãn đến khi toàn bộ dự án hoàn thiện; L5-03/#36 vẫn chưa kiểm/PASS công bố |\n\nKhung trình bày 40 phút là đề xuất của nhóm cho lúc tổng duyệt, không phải thông báo ngày/giờ/thời lượng chính thức của giảng viên. Ảnh gốc xác nhận ERD/100 MB chưa có trong hồ sơ được ghi rõ, không bịa ngày hoặc bằng chứng.\n\n## Bạn còn cần cung cấp gì?\n\nCác mục sau **chưa có nguồn đủ để xác nhận**, được giao TV1 tại #64:\n\n1. Thông báo học kỳ hiện hành; nguồn và ngày nhận, để đối chiếu workbook 20252 còn áp dụng thế nào.\n2. Hạn, kênh, định dạng/tên file nộp báo cáo cá nhân và báo cáo nhóm.\n3. Lịch trình bày chính thức và ngày khởi động thực tế nhóm đã thống nhất để ánh xạ Ngày 1–39.\n\nGiữ NEED_CONFIRMATION cho mục chưa có nguồn. Không suy từ tên repo “2026.1”, ngày sửa file hoặc T0 giao gói việc. Đây là phần theo dõi còn mở của TV1, dù task chuẩn bị phạm vi/board đã đủ điều kiện nhận. TV5 review đối chiếu khi có thông tin.\n\n## Tracker và giới hạn nghiệm thu\n\nL1-01 chuyển REVIEW → DONE, Q=PASS, người chốt **TV1 — Codex review theo yêu cầu 30/11/2026**; N tự báo và J phân công giữ nguyên. Ghi theo dõi #64 ở L1-01/L1-03, không thêm ID hoặc đổi mẫu số 92 task. [Biên nhận thay đổi](../evidence/TV1_week1/L1_01_review_20261130/tracker_sync.json) lưu phạm vi ô và hash trước/sau.\n\nSau cập nhật: **20 DONE, 22 REVIEW, 14 DOING, 36 TODO**. Tuần 1: **20/21 DONE (95,2%)**; toàn bộ 20 task đang thực hiện đã được nhận, còn L5-03 là task chủ động hoãn. Không ghi 21/21, không tự chốt G1/G2/G3 hoặc C01–C11 từ tổng task; thông báo hành chính #64 và QA các tuần sau vẫn còn.\n\n[Các đối chiếu đã thực hiện](../evidence/TV1_week1/L1_01_review_20261130/review_checks.json) kiểm nội dung, số liệu, vai trò, lịch tương đối, link và trạng thái theo dõi. Đây là review hồ sơ/phạm vi; không nạp lại dữ liệu hoặc chạy Power BI/public trong lượt này. Tracker trong repo/snapshot biểu đồ được cập nhật; Google Sheets và website đang xuất bản chưa được ghi là đã đồng bộ khi phiên chưa có kết nối.\n",
      "sha256": "995f76cf69b5d86d7fd185265c57d7e34e37dade4c9b9beae5d34a9b38e5d48e"
    },
    {
      "id": "week2-acceptance",
      "title": "Nghiệm thu tuần 2: 10/22 task",
      "path": "reports/Week2_acceptance_20261130.md",
      "meaning": "Codex theo ủy quyền TV1; giữ riêng xác nhận bàn giao và QA các thành viên.",
      "text": "# Nghiệm thu các task tuần 2 ngày 30/11/2026\n\nTV1 yêu cầu đưa các kết quả đã kiểm trên bản riêng lên repo. Người thực hiện và review: **Codex theo ủy quyền TV1**. Giữ người review được phân công ở cột J; không ghi thay chữ ký TV3/TV4/TV5.\n\n**Kết quả: 30/92 task DONE/PASS; tuần 1: 20/21, tuần 2: 10/22.** Public Power BI vẫn hoãn. Các kết quả dưới đây dựa trên lượt kiểm đã thực hiện với baseline `ad9595c`, không phải một lần nạp lại raw toàn bộ trong phiên xuất bản.\n\n## Các phần đã chốt\n\n| Task | Sản phẩm | Tracker | Issue |\n|---|---|---|---|\n| L1-08 | [Định nghĩa KPI K01–K10 v1](../docs/02_kpi_dictionary.csv) | DONE/PASS | — |\n| L2-06 | [Audit quan hệ trên bốn kỳ](../docs/04_relationship_audit.csv) | DONE/PASS | #16 |\n| L2-08 | [ERD nguồn v1](../diagrams/04_relational_source_erd.drawio) | DONE/PASS | #18 (gộp) |\n| L2-09 | [Source-to-target mapping v1](../docs/04_source_to_target_mapping.csv) | DONE/PASS | #18 (gộp) |\n| L2-10 | [EDA và notebook](../notebooks/01_eda.ipynb) | DONE/PASS | #20 |\n| L3-05 | [DDL Staging/ODS và metadata](../sql/00_raw_ref_ods_ddl.sql) | DONE/PASS | #25 |\n| L3-06 | [J00/J01 nạp nguồn và log](../etl/g2_pipeline.py) | DONE/PASS | #26 |\n| L3-07 | [DDL ba Fact, Dimension và Mart](../sql/03_dw_ddl.sql) | DONE/PASS | #28 |\n| L3-08 | [MVP ba nguồn đến Mart và gói bàn giao](../handoff/TV3_G2/README.md) | DONE/PASS | #29 (còn xác nhận riêng) |\n| L3-09 | [Bộ sơ đồ kiến trúc, ETL, DW vật lý](../diagrams/09_dw_physical_overall.drawio) | DONE/PASS | #30 |\n\n## Trạng thái issue và điều kiện còn mở\n\n- Đóng #16, #20, #25, #26, #28, #30 theo đúng phạm vi kỹ thuật đã nhận. #28 có grain/Unknown/time role do TV4 xác nhận ở #32, PK/FK có kiểm độc lập và bộ sơ đồ L3-09 đã đồng bộ.\n- #18 giữ REVIEW: ERD L2-08 và mapping L2-09 đã đạt; còn xác nhận TV3/TV4 nhận **phiên bản mapping v1 mới**. Không ký nhận thay các thành viên.\n- #29 giữ REVIEW: backend MVP L3-08 đã đạt và dump được restore/đối soát độc lập; issue có thêm điều kiện TV5 tự chạy KPI và nhận bàn giao. Chưa có bằng chứng cá nhân cho điều kiện đó; L5-06 vẫn TODO.\n- #33 giữ REVIEW: L4-05 cần sửa mô tả tháng/lookup_state; L4-06 cần file PBIX đúng phiên bản để mở, refresh và kiểm slicer/DAX độc lập. Ảnh thật đã có và số ảnh khớp SQL, không kết luận TV4 chưa chạy.\n- #17/#19/#27/#37–#39/#63/#64 và các task tuần sau giữ điều kiện nghiệm thu riêng. EDA được nhận không tự hoàn thành slide L2-11, quy tắc chất lượng khác hoặc QA của TV5.\n\n## Bằng chứng theo task\n\n<a id=\"l1-08\"></a>\n\n### L1-08 — Định nghĩa KPI K01–K10 v1\n\n**DONE/PASS.** Chốt 10 KPI; K10 có eligibility, VERIFIED/COMPLETE, BLANK/0, đơn vị và SQL đối chiếu; K05/K09 chưa bật. Chín ca biên K10 và số nguồn/SQL đạt.\n\n[Sản phẩm](../docs/02_kpi_dictionary.csv) · [Kết quả và log kiểm](../evidence/TV1_week2/completion_20261130/completion_checks.json)\n\n<a id=\"l2-06\"></a>\n\n### L2-06 — Audit quan hệ trên bốn kỳ\n\n**DONE/PASS.** Đọc lại 12 Parquet, kiểm metadata và SHA-256: 301.504.795 byte, 9.181.290 dòng. Tái tạo 140 dòng audit, so 3.780 ô và không có sai biệt. Truy vấn độc lập 104 phạm vi file/quan hệ khớp các số NULL/empty/REDACTED, distinct và code→label. Có script DuckDB tái chạy được; bộ kiểm reference/duplicate/orphan/K10, 24 ca lineage và ca J02 tám dòng đạt.\n\n[Sản phẩm](../docs/04_relationship_audit.csv) · [Kết quả và log kiểm](../evidence/TV1_week2/review_20261130/review_results.json)\n\n<a id=\"l2-08\"></a>\n\n### L2-08 — ERD nguồn v1\n\n**DONE/PASS.** Trang ERD v1 dùng đúng tên ba bảng ODS của DDL main; source_file có PK file_id/UQ sha256, mỗi ODS dùng PK (file_id, source_row_ordinal) và FK file_id→source_file. Ba quan hệ file–ODS ghi cardinality 1:N. Nét đứt thể hiện lookup ứng viên PARTIAL, không trình bày như FK đã xác minh. Đã mở ảnh SVG render, đọc draw.io và đối chiếu ràng buộc trong PostgreSQL tạo từ DDL main.\n\n[Sản phẩm](../diagrams/04_relational_source_erd.drawio) · [Kết quả và log kiểm](../evidence/TV1_week2/review_20261130/review_results.json)\n\n<a id=\"l2-09\"></a>\n\n### L2-09 — Source-to-target mapping v1\n\n**DONE/PASS.** Đồng bộ 228 dòng mapping và generator; sửa 32 dòng Dimension theo READY/benign REVIEW; đủ 50 cột DW, 127 SQL và 100 kiểm lookup đạt.\n\n[Sản phẩm](../docs/04_source_to_target_mapping.csv) · [Kết quả và log kiểm](../evidence/TV1_week2/completion_20261130/completion_checks.json)\n\n<a id=\"l2-10\"></a>\n\n### L2-10 — EDA và notebook\n\n**DONE/PASS.** Chạy nguyên hai ô code của notebook trên bản sao cô lập với đủ 12 Parquet thật. Giữ output thực trong notebook bằng chứng. Sáu CSV báo cáo tái tạo khớp, ba SVG đã render; tính độc lập E và đóng góp χ² ở cả 242 ô của hai bảng chéo, đối chiếu trực tiếp ô VA × 0301 từ raw. Bảy chiều DQ, Pareto toàn agency, histogram, MoM và hạn chế suy luận có đủ.\n\n[Sản phẩm](../notebooks/01_eda.ipynb) · [Kết quả và log kiểm](../evidence/TV1_week2/remaining_review_20261130/review_results.json)\n\n<a id=\"l3-05\"></a>\n\n### L3-05 — DDL Staging/ODS và metadata\n\n**DONE/PASS.** Bộ source/model/replay/coverage khởi tạo được DDL trong DB sạch và tự xóa DB thử. Đủ bảy schema, ba Staging/ODS, source_file, load_run và dq_issue. PK file_id/ordinal và FK được PostgreSQL xác thực; không có employee_id giả. Ca thiếu file/checksum/COPY lỗi ghi FAIL và giữ dữ liệu hợp lệ. Tách Staging raw và ODS typed/DQ được mô tả trong runbook.\n\n[Sản phẩm](../sql/00_raw_ref_ods_ddl.sql) · [Kết quả và log kiểm](../evidence/TV1_week2/remaining_review_20261130/review_results.json)\n\n<a id=\"l3-06\"></a>\n\n### L3-06 — J00/J01 nạp nguồn và log\n\n**DONE/PASS.** Entrypoint g2_pipeline gộp các job thay cho các tên module dự kiến; không cần tạo script rỗng. Đọc ba file 04, SHA-256 khớp inventory và source_file active/LOADED. Source/Staging/ODS/Fact giữ 2.271.969, 7.153 và 24.088 dòng, PK và ordinal 1..N; so thêm 30 dòng đầu/cuối. Bộ kiểm xác nhận chạy lại không trùng, thiếu file/checksum/schema/version sai hoặc COPY lỗi có audit và rollback. Log thật có expected/actual/status theo job/file.\n\n[Sản phẩm](../etl/g2_pipeline.py) · [Kết quả và log kiểm](../evidence/TV1_week2/remaining_review_20261130/review_results.json)\n\n<a id=\"l3-07\"></a>\n\n### L3-07 — DDL ba Fact, Dimension và Mart\n\n**DONE/PASS.** Nhận riêng phần DDL ba Fact, ba Dimension month/agency/action category và hai Mart nền (cùng hai Mart bổ sung hiện có). TV4 đã xác nhận grain một dòng nguồn, key 0 và ba vai trò tháng ở bình luận #32; phần hierarchy chưa có căn cứ không được thêm. Kiểm PK/FK, natural keys, lineage/time roles, Unknown, rerun và category/K10 bằng regression đạt; không nối Fact–Fact. L4-04 catalog/SCD, L4-05 logic và L3-09 bộ sơ đồ vẫn riêng.\n\n[Sản phẩm](../sql/03_dw_ddl.sql) · [Kết quả và log kiểm](../evidence/TV1_week2/remaining_review_20261130/review_results.json)\n\n<a id=\"l3-08\"></a>\n\n### L3-08 — MVP ba nguồn đến Mart và gói bàn giao\n\n**DONE/PASS.** Đối chiếu raw với DB dự án ở transaction READ ONLY trên đủ 2.303.210 dòng tháng 04 qua các tầng; so PK/FK, count, pay states, mã có số 0 đầu và report/effective month. Restore độc lập đúng dump G2 837729… vào DB tạm đạt, SQL toàn kỳ/Unknown/AF khớp ảnh TV4. Có dump/hash, hướng dẫn Windows và truy vấn cho TV4. Đây là review đầu ra backend và bản restore, không phải lượt nạp raw mới hoặc nghiệm thu DAX/G2 toàn nhóm.\n\n[Sản phẩm](../handoff/TV3_G2/README.md) · [Kết quả và log kiểm](../evidence/TV1_week2/remaining_review_20261130/review_results.json)\n\n<a id=\"l3-09\"></a>\n\n### L3-09 — Bộ sơ đồ kiến trúc, ETL, DW vật lý\n\n**DONE/PASS.** PNG 5200 × 5440 khớp draw.io G3 và SQL: 3 Fact, 3 Dimension, 4 Mart; 22 bảng, 50 cột DW/38 cột Mart, 21 PK/33 FK. Nhúng XML có SHA-256 trùng; không cắt bảng/chữ. Hai sơ đồ G2 giữ đúng phạm vi lịch sử.\n\n[Sản phẩm](../diagrams/09_dw_physical_overall.drawio) · [Kết quả và log kiểm](../evidence/TV3_week2/L3_09_review_20261130/L3_09_acceptance.json)\n\n<a id=\"l4-05\"></a>\n\n### L4-05 — Mô hình logic DW\n\n**REVIEW/FAIL.** Đúng ba grain, khóa kỹ thuật, Dim dùng chung và không có cạnh Fact–Fact. Chưa nhận bản sơ đồ hiện hành vì mô tả effective_month là inactive/USERELATIONSHIP trong DW, trong khi FK PostgreSQL không có active/inactive và PBI hiện dùng Mart chưa chứa effective month. Hộp Fact event ghi lookup_state chung thay vì hai trường vật lý agency_lookup_state/category_lookup_state; cần sửa hoặc chú giải rõ. Không yêu cầu hoàn tất các chiều đã hoãn để sửa hai điểm này.\n\n[Sản phẩm](../diagrams/09_dw_logical.drawio) · [Kết quả và log kiểm](../evidence/TV1_week2/remaining_review_20261130/review_results.json)\n\n<a id=\"l4-06\"></a>\n\n### L4-06 — PBIX MVP và SQL–DAX\n\n**REVIEW/FAIL.** Đã mở ảnh Power BI thật total/AF; số hiển thị khớp SQL độc lập sau restore cùng dump G2. DAX SUM được nêu trong hồ sơ. PR48 nói rõ PBIX giữ ngoài repo; workspace không có PBIX/PBIP/PBIT hoặc link tải trong PR/#33. Chưa thể mở file bàn giao, refresh/thay đổi-reset slicer và kiểm thực thi DAX độc lập. FAIL ở điều kiện bàn giao/nghiệm thu, không kết luận dashboard chưa từng chạy. TV4 gửi đúng PBIX kèm hash/phiên bản qua kênh riêng; public vẫn hoãn.\n\n[Sản phẩm](../docs/11_mvp_k01_result.md) · [Kết quả và log kiểm](../evidence/TV1_week2/remaining_review_20261130/review_results.json)\n\n## Cách đọc bằng chứng\n\n[Kiểm ban đầu](../evidence/TV1_week2/review_20261130/README.md) → [hoàn thiện KPI/mapping](../evidence/TV1_week2/completion_20261130/README.md) → [kiểm các task tuần 2 còn lại](../evidence/TV1_week2/remaining_review_20261130/README.md) → [hoàn thiện sơ đồ L3-09](../evidence/TV3_week2/L3_09_review_20261130/README.md). Các log có dòng “repo giữ nguyên” mô tả trạng thái tại lượt kiểm riêng trước khi được TV1 cho phép xuất bản.\n\nĐã phân biệt metadata/raw, database chỉ đọc, restore dump, dữ liệu thử và kiểm SQL; không dùng các bước đó để tuyên bố đã thực thi DAX. Các script bên trong bằng chứng là bản lưu của lượt chạy; lệnh triển khai hiện hành lấy từ runbook repo.\n\nSố tháng 04/2025: headcount **2.271.969**, thay đổi tháng trước **−17.223**; Accessions **7.153**, Separations **24.088**, Event Difference **−16.935**. Hai chênh lệch là hai phép đo khác nhau.\n\nGoogle Sheets và website đang xuất bản chưa được cập nhật trong lần đưa kết quả lên repo. Bản snapshot dashboard trong repo đọc tracker mới. Công bố Power BI vẫn hoãn.\n\n## Đã đọc lại trên GitHub\n\nMain đã nhận commit `a511774`; 138 blob đã cập nhật và workbook tải lại từ GitHub khớp hoàn toàn với bản đã kiểm. #16/#20/#25/#26/#28/#30 đã CLOSED với nhãn DONE; #18/#29/#33 vẫn OPEN/REVIEW. Các issue tuần 1 đã đóng được đồng bộ nhãn DONE. [Kết quả đọc lại](../evidence/TV1_week2/publication_20261130/github_readback.json) · [Trạng thái issue sau cập nhật](../evidence/TV1_week2/publication_20261130/github_issue_sync.json).\n",
      "sha256": "474c140f24b68eaa89e4843a95158ebbf14061f177781692929bdcdb5d4fab72"
    }
  ],
  "upstreamStats": {
    "sqlPass": 84,
    "daxPending": 12,
    "rerunPass": 17
  },
  "weeks": [
    {
      "week": 1,
      "total": 3,
      "done": 2,
      "acceptedPercent": 66.66666666666667,
      "selfPercent": 66.66666666666667,
      "submitted": 2,
      "deferred": 1,
      "verified": 2,
      "active": 2,
      "verifiedPercent": 100.0,
      "verifiedOriginalPercent": 66.66666666666667
    },
    {
      "week": 2,
      "total": 3,
      "done": 0,
      "acceptedPercent": 0.0,
      "selfPercent": 0.0,
      "submitted": 0,
      "deferred": 0,
      "verified": 0,
      "active": 3,
      "verifiedPercent": 0.0,
      "verifiedOriginalPercent": 0.0
    },
    {
      "week": 3,
      "total": 3,
      "done": 0,
      "acceptedPercent": 0.0,
      "selfPercent": 0.0,
      "submitted": 0,
      "deferred": 0,
      "verified": 0,
      "active": 3,
      "verifiedPercent": 0.0,
      "verifiedOriginalPercent": 0.0
    }
  ],
  "sourceRange": "A81:W89",
  "week1Audit": {
    "run_id": "run_20261129_week1_audit",
    "started_at": "2026-11-29T11:19:56.440442+07:00",
    "completed_at": "2026-11-29T11:20:26.701338+07:00",
    "duration_seconds": 30.261,
    "python": "3.12.14 (main, Aug 25 2026, 13:50:33) [Clang 22.1.3 ]",
    "pyarrow": "26.0.1",
    "platform": "macOS-27.2.1-arm64-arm-64bit",
    "command": [
      "tests/tv5_source_audit.py",
      "--raw",
      "Group13_HR_Management_Dataset",
      "--run-id",
      "run_20261129_week1_audit"
    ],
    "raw_root": "/Users/thao/Downloads/DW_BI_Nhom13_2_tai_lieu/Group13_HR_Management_Dataset",
    "files": 12,
    "rows": 9181290,
    "bytes": 301504795,
    "family_rows": {
      "employment": 9057997,
      "accessions": 30782,
      "separations": 92511
    },
    "differing_month_rows": {
      "employment": 0,
      "accessions": 269,
      "separations": 324
    },
    "profile_rows": 804,
    "dictionary_rows": 64,
    "check_count": 6848,
    "pass_count": 6848,
    "fail_count": 0,
    "measurement_status": "PASS",
    "scope": "Source Parquet and comparison to team reports only; no database/Power BI, historical reference-code validity or formal acceptance tested.",
    "input_sha256": {
      "docs/03_source_inventory.csv": "02e46c60625e57502d423e17ebdbe95d52bca6cf32c208e735ebcd1c58556588",
      "data/manifest/sha256.txt": "029f72c1a3398db33ed5b3eda34836f4e0519725463f744095c2c725a07eea3b",
      "docs/03_data_dictionary.csv": "edba5ffe2acebf07732c45332390cae9cb7b421ac866861d5bcdd9c26478378c",
      "evidence/TV1_week2/baseline_crosscheck.csv": "e0766e6cd3f219173c027f46a55b9d72faf4695b39b71cd7891a4a2f9751ea49",
      "evidence/TV2_week1/TV2_Data_Quality_Phan_Tich_V1/file_summary.csv": "1d1c1809c37cf44f8c09b1bbdc9acd7054f32d9d508a6fad59dee988e7b22853",
      "evidence/TV2_week1/TV2_Data_Quality_Phan_Tich_V1/column_profile.csv": "5950fa11ef97c965469a4e1df178bc49493924e0f99edfa71977bf6bd6ebe0e0",
      "evidence/TV2_week1/TV2_Data_Quality_Phan_Tich_V1/column_quality_aggregated.csv": "cb5ec721e141ecd6d62b44db521fe52c4ea1e3fab7938b6ea9c7dc988d14f5da",
      "tests/tv5_source_audit.py": "a60a670d1e8f9f5fdfea520c2e0b7930a8ce379e115e9567c5ea22aa964bcf38"
    }
  },
  "publicationDecision": "Hoãn công bố đến khi hoàn tất toàn bộ theo người dùng ngày 29/11/2026; không là blocker tuần 1.",
  "support": {
    "task": "L1-03",
    "owner": "TV1",
    "reviewer": "TV5 (Minh Châu)",
    "result": "PASS",
    "sourceId": "review",
    "note": "Đã review bản đối chiếu yêu cầu môn học để TV2 dùng làm đầu vào; không xác nhận thay các việc QA khác của TV5."
  },
  "filesAuditScope": "Đối chiếu hồ sơ cục bộ và tái chạy audit nguồn trong workspace tách biệt; không coi hồ sơ chưa commit là đã bàn giao trên GitHub.",
  "technicalReview": {
    "path": "evidence/TV5_week1/review_20261129/review.json",
    "report": "reports/TV5_week1_technical_review.md",
    "result": "PASS",
    "reviewer": "Codex — kiểm tra kỹ thuật theo yêu cầu TV1; không phải chữ ký cá nhân của TV1/TV5",
    "reviewedAt": "2026-11-29T17:41:06.014921+07:00",
    "formalAcceptance": "PASS_BY_TV1"
  },
  "formalAcceptance": {
    "result": "PASS",
    "confirmedBy": "TV1",
    "date": "2026-11-29",
    "source": "evidence/TV5_week1/TV1_acceptance_20261129.md"
  },
  "upstreamReview": {
    "reviewedAt": "2026-11-30T15:43:20.697193+07:00",
    "reviewer": "TV5/Codex: kiểm ban đầu; TV1/Codex: kiểm bổ sung L2-02",
    "report": "reports/PR_60_61_62_review_20261129.md",
    "scope": "TV2 L2-01…L2-05 và TV3 L3-01…L3-04, chỉ phạm vi tuần 1.",
    "passed": 9,
    "failed": 0,
    "total": 9,
    "passedPercent": 100,
    "taskAcceptance": "Chín task tuần 1 upstream đã chốt DONE; L2-02 chốt bổ sung sau PR #62. Không nghiệm thu full pipeline.",
    "sourceChecks": {
      "passed": 6848,
      "failed": 0,
      "rows": 9181290,
      "files": 12
    },
    "databaseChecks": {
      "passed": 32,
      "failed": 0,
      "cells": 5348476
    },
    "referenceIssue": "Bản lưu Duty Stations đã kiểm đạt; hiệu lực mã lịch sử 2025 vẫn PARTIAL.",
    "tasks": [
      {
        "id": "L2-01",
        "row": 29,
        "owner": "TV2",
        "title": "Inventory và checksum 12 Parquet",
        "result": "PASS",
        "expected": "Đủ 12 file, đúng phiên bản, rows/columns/bytes/schema/hash; prototype TV3 cùng baseline.",
        "finding": "Đủ 12 file, 9.181.290 dòng. SHA-256, schema và số đo khớp; hai file prototype TV3 thuộc baseline.",
        "nextAction": "Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu.",
        "products": [
          "docs/03_source_inventory.csv",
          "data/manifest/sha256.txt"
        ],
        "evidence": [
          "evidence/TV5_week1/upstream_review_20261129/source_replay/summary.json",
          "reports/TV5_upstream_week1_review.md"
        ],
        "limits": "Không xác nhận độ đầy đủ của bảng mã lịch sử hoặc pipeline DB.",
        "formalStatus": "DONE / PASS · chốt theo yêu cầu TV1",
        "rawCells": {
          "A29": {
            "value": "L2-01",
            "formula": null,
            "formulaAttributes": null
          },
          "B29": {
            "value": "TV2",
            "formula": null,
            "formulaAttributes": null
          },
          "C29": {
            "value": "Tuần 1",
            "formula": null,
            "formulaAttributes": null
          },
          "D29": {
            "value": 1,
            "formula": null,
            "formulaAttributes": null
          },
          "E29": {
            "value": 3,
            "formula": null,
            "formulaAttributes": null
          },
          "F29": {
            "value": null,
            "formula": "IF(Cai_dat!$B$5=\"\",\"\",Cai_dat!$B$5+E29-1)",
            "formulaAttributes": {}
          },
          "G29": {
            "value": "Tạo inventory 12 Parquet: family, year-month, version, size, rows, columns, SHA-256, schema hash; lưu nguyên trạng",
            "formula": null,
            "formulaAttributes": null
          },
          "H29": {
            "value": "docs/03_source_inventory.csv, data/manifest/sha256.txt",
            "formula": null,
            "formulaAttributes": null
          },
          "I29": {
            "value": "C03",
            "formula": null,
            "formulaAttributes": null
          },
          "J29": {
            "value": "TV5",
            "formula": null,
            "formulaAttributes": null
          },
          "L29": {
            "value": "P0",
            "formula": null,
            "formulaAttributes": null
          },
          "M29": {
            "value": "DONE",
            "formula": null,
            "formulaAttributes": null
          },
          "N29": {
            "value": 100,
            "formula": null,
            "formulaAttributes": null
          },
          "O29": {
            "value": "https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/fa3d73928e2cd89d36416aac992df6bc9b54a3ee/docs/03_source_inventory.csv",
            "formula": null,
            "formulaAttributes": null
          },
          "P29": {
            "value": "https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/main/reports/TV5_status_review_20261129.md",
            "formula": null,
            "formulaAttributes": null
          },
          "Q29": {
            "value": "PASS",
            "formula": null,
            "formulaAttributes": null
          },
          "R29": {
            "value": "TV1 (Codex chốt theo yêu cầu)",
            "formula": null,
            "formulaAttributes": null
          },
          "S29": {
            "value": 1,
            "formula": null,
            "formulaAttributes": {
              "t": "shared",
              "si": "0"
            }
          },
          "T29": {
            "value": "CHỜ NGÀY BẮT ĐẦU",
            "formula": null,
            "formulaAttributes": {
              "t": "shared",
              "ca": "1",
              "si": "1"
            }
          },
          "U29": {
            "value": 46355,
            "formula": null,
            "formulaAttributes": null
          },
          "V29": {
            "value": "Hạn mới theo T0=18/11/2026: 19/11. Số dòng/cột/byte khớp đo lại của TV1. Thiếu docs/03_source_inventory.csv có sha256/schema_hash/source_url và data/manifest/sha256.txt. Issue #7.\nĐồng bộ 29/11/2026: Đã nộp inventory 12 file, SHA-256 và schema hash trong PR #42 đã merge. TV5 đã kiểm nguồn tuần 1; chưa có xác nhận nghiệm thu riêng cho toàn bộ đầu việc này.\nChốt 29/11/2026: TV5 đã kiểm độc lập, Codex xác minh lại và chốt DONE/PASS theo yêu cầu TV1; issue #7. Chỉ nghiệm thu phạm vi tuần 1, không nâng thành PASS full G2/G3 hoặc miền mã lịch sử.",
            "formula": null,
            "formulaAttributes": null
          },
          "W29": {
            "value": "Ghi rõ trong phân công",
            "formula": null,
            "formulaAttributes": null
          }
        },
        "status": "DONE",
        "selfProgress": 100,
        "reviewerExpected": "TV5",
        "checksCount": 3
      },
      {
        "id": "L2-02",
        "row": 30,
        "owner": "TV2",
        "title": "Tài liệu OPM và bản gốc có provenance",
        "result": "PASS",
        "expected": "Có FWD Dictionary, nguồn EHRI Current/Past và Duty Stations đã lưu bản gốc/bản chụp; có URL, ngày lấy, phạm vi và giới hạn.",
        "finding": "PR #62 đã bổ sung Duty Stations: 47.803 mã text duy nhất, SHA/provenance khớp. Codex kiểm độc lập theo yêu cầu TV1; thiếu sót lưu trữ đã khắc phục.",
        "nextAction": "Không cần làm lại L2-02; tiếp tục kiểm miền mã lịch sử 2025 còn PARTIAL.",
        "products": [
          "data/reference/README.md",
          "data/reference/reference_manifest.csv"
        ],
        "evidence": [
          "evidence/TV5_week1/upstream_review_20261129/source_documents_checks.csv",
          "reports/TV5_upstream_week1_review.md",
          "reports/PR_60_61_62_review_20261129.md"
        ],
        "limits": "Thiếu bản chụp là thiếu đầu ra lưu trữ của task. Các miền mã lịch sử PARTIAL là giới hạn riêng, không tự coi bảng mã hiện tại đúng kỳ 03–06/2025.",
        "formalStatus": "DONE · TV1 chốt qua Codex",
        "historicalResult": "FAIL",
        "historicalFinding": "Đã có định nghĩa FWD và ZIP EHRI Current/Past. Duty Stations mới có URL/NEED_VERIFY, chưa tìm thấy bản gốc/bản chụp và provenance của dữ liệu đã tải.",
        "rawCells": {
          "A30": {
            "value": "L2-02",
            "formula": null,
            "formulaAttributes": null
          },
          "B30": {
            "value": "TV2",
            "formula": null,
            "formulaAttributes": null
          },
          "C30": {
            "value": "Tuần 1",
            "formula": null,
            "formulaAttributes": null
          },
          "D30": {
            "value": 2,
            "formula": null,
            "formulaAttributes": null
          },
          "E30": {
            "value": 5,
            "formula": null,
            "formulaAttributes": null
          },
          "F30": {
            "value": null,
            "formula": "IF(Cai_dat!$B$5=\"\",\"\",Cai_dat!$B$5+E30-1)",
            "formulaAttributes": {}
          },
          "G30": {
            "value": "Tải FWD Data Dictionary, EHRI Data Standards current/past values và Duty Stations, ghi URL, ngày tải, file bản gốc",
            "formula": null,
            "formulaAttributes": null
          },
          "H30": {
            "value": "data/reference/README.md, nguồn tham chiếu có provenance; file tải không được lẫn dữ liệu giả",
            "formula": null,
            "formulaAttributes": null
          },
          "I30": {
            "value": "C03",
            "formula": null,
            "formulaAttributes": null
          },
          "J30": {
            "value": "TV5",
            "formula": null,
            "formulaAttributes": null
          },
          "L30": {
            "value": "P0",
            "formula": null,
            "formulaAttributes": null
          },
          "M30": {
            "value": "DONE",
            "formula": null,
            "formulaAttributes": null
          },
          "N30": {
            "value": 0,
            "formula": null,
            "formulaAttributes": null
          },
          "O30": {
            "value": "https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/0fc2b7a437dc5fa22883aadb408768a4a3f3e020/data/reference/README.md",
            "formula": null,
            "formulaAttributes": null
          },
          "P30": {
            "value": "https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/main/reports/PR_60_61_62_review_20261129.md",
            "formula": null,
            "formulaAttributes": null
          },
          "Q30": {
            "value": "PASS",
            "formula": null,
            "formulaAttributes": null
          },
          "R30": {
            "value": "TV1 — Codex review PR #62 theo yêu cầu",
            "formula": null,
            "formulaAttributes": null
          },
          "S30": {
            "value": 1,
            "formula": null,
            "formulaAttributes": {
              "t": "shared",
              "si": "0"
            }
          },
          "T30": {
            "value": "CHỜ NGÀY BẮT ĐẦU",
            "formula": null,
            "formulaAttributes": {
              "t": "shared",
              "ca": "1",
              "si": "1"
            }
          },
          "U30": {
            "value": 46355,
            "formula": null,
            "formulaAttributes": null
          },
          "V30": {
            "value": "Chốt lại sau PR #62: đã kiểm bản export OPM Duty Stations, URL/ngày lấy/SHA/phạm vi; 47.803 mã text duy nhất, giữ số 0 đầu. Khắc phục thiếu bản lưu trong lần QA trước; #8 được đóng. N tự báo và J phân công giữ nguyên. Miền mã lịch sử 03–06/2025 vẫn PARTIAL, không tự VERIFIED.",
            "formula": null,
            "formulaAttributes": null
          },
          "W30": {
            "value": "Ghi rõ trong phân công",
            "formula": null,
            "formulaAttributes": null
          }
        },
        "status": "DONE",
        "selfProgress": 0,
        "reviewerExpected": "TV5",
        "checksCount": 4
      },
      {
        "id": "L2-03",
        "row": 31,
        "owner": "TV2",
        "title": "Data Dictionary và nghĩa trường",
        "result": "PASS",
        "expected": "64 mục dataset–field: ví dụ thực, dtype, mẫu số, missing/REDACTED và định nghĩa; report_month được nhận diện là metadata dẫn xuất.",
        "finding": "64/64 mục khớp dữ liệu. Đã kiểm lại 61 locator định nghĩa FWD và 3 hợp đồng report_month; NULL/rỗng/REDACTED được tách riêng.",
        "nextAction": "Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu.",
        "products": [
          "docs/03_data_dictionary.csv"
        ],
        "evidence": [
          "evidence/TV5_week1/upstream_review_20261129/definition_locator_checks.csv",
          "evidence/TV5_week1/upstream_review_20261129/source_replay/dictionary_data_review.csv",
          "reports/TV5_upstream_week1_review.md"
        ],
        "limits": "Đạt định nghĩa và đo chất lượng; không nâng business FK hoặc miền mã lịch sử lên VERIFIED.",
        "formalStatus": "DONE / PASS · chốt theo yêu cầu TV1",
        "rawCells": {
          "A31": {
            "value": "L2-03",
            "formula": null,
            "formulaAttributes": null
          },
          "B31": {
            "value": "TV2",
            "formula": null,
            "formulaAttributes": null
          },
          "C31": {
            "value": "Tuần 1",
            "formula": null,
            "formulaAttributes": null
          },
          "D31": {
            "value": 3,
            "formula": null,
            "formulaAttributes": null
          },
          "E31": {
            "value": 6,
            "formula": null,
            "formulaAttributes": null
          },
          "F31": {
            "value": null,
            "formula": "IF(Cai_dat!$B$5=\"\",\"\",Cai_dat!$B$5+E31-1)",
            "formulaAttributes": {}
          },
          "G31": {
            "value": "Tạo Data Dictionary từ schema thật: tối thiểu mã agency/department, occupation series/group, duty station, pay plan, grade, tháng, category; kiểm từng tên/định nghĩa",
            "formula": null,
            "formulaAttributes": null
          },
          "H31": {
            "value": "docs/03_data_dictionary.csv, reviewer TV5",
            "formula": null,
            "formulaAttributes": null
          },
          "I31": {
            "value": "C03",
            "formula": null,
            "formulaAttributes": null
          },
          "J31": {
            "value": "TV5",
            "formula": null,
            "formulaAttributes": null
          },
          "K31": {
            "value": "TV5",
            "formula": null,
            "formulaAttributes": null
          },
          "L31": {
            "value": "P0",
            "formula": null,
            "formulaAttributes": null
          },
          "M31": {
            "value": "DONE",
            "formula": null,
            "formulaAttributes": null
          },
          "N31": {
            "value": 100,
            "formula": null,
            "formulaAttributes": null
          },
          "O31": {
            "value": "https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/fa3d73928e2cd89d36416aac992df6bc9b54a3ee/docs/03_data_dictionary.csv",
            "formula": null,
            "formulaAttributes": null
          },
          "P31": {
            "value": "https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/main/reports/TV5_status_review_20261129.md",
            "formula": null,
            "formulaAttributes": null
          },
          "Q31": {
            "value": "PASS",
            "formula": null,
            "formulaAttributes": null
          },
          "R31": {
            "value": "TV1 (Codex chốt theo yêu cầu)",
            "formula": null,
            "formulaAttributes": null
          },
          "S31": {
            "value": 1,
            "formula": null,
            "formulaAttributes": {
              "t": "shared",
              "si": "0"
            }
          },
          "T31": {
            "value": "CHỜ NGÀY BẮT ĐẦU",
            "formula": null,
            "formulaAttributes": {
              "t": "shared",
              "ca": "1",
              "si": "1"
            }
          },
          "U31": {
            "value": 46355,
            "formula": null,
            "formulaAttributes": null
          },
          "V31": {
            "value": "Hạn mới theo T0=18/11/2026: 20/11. Chưa xác minh codebook; cần docs/03_data_dictionary.csv đủ cột theo Kế hoạch mục 3. Issue #9.\nĐồng bộ 29/11/2026: Đã nộp Dictionary 64 mục, ví dụ thật, NULL/rỗng/REDACTED riêng; sửa 423 mã subelement rỗng. TV5 kiểm nguồn không thay cho duyệt mọi FK/miền mã lịch sử.\nChốt 29/11/2026: TV5 đã kiểm độc lập, Codex xác minh lại và chốt DONE/PASS theo yêu cầu TV1; issue #9. Chỉ nghiệm thu phạm vi tuần 1, không nâng thành PASS full G2/G3 hoặc miền mã lịch sử.",
            "formula": null,
            "formulaAttributes": null
          },
          "W31": {
            "value": "Ghi rõ trong phân công",
            "formula": null,
            "formulaAttributes": null
          }
        },
        "status": "DONE",
        "selfProgress": 100,
        "reviewerExpected": "TV5",
        "checksCount": 2
      },
      {
        "id": "L2-04",
        "row": 32,
        "owner": "TV2",
        "title": "ERD nguồn v0/v1 và PK/FK dự kiến",
        "result": "PASS",
        "expected": "source_file + ba bảng record, PK kỹ thuật và grain tách biệt; lookup chưa xác minh phải PARTIAL/nét đứt; không có employee_id giả.",
        "finding": "ERD có PK (file_id, source_row_ordinal), lineage file 1:N, ba grain riêng; ba quan hệ lookup nét đứt/PARTIAL, không nối cá nhân xuyên họ.",
        "nextAction": "Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu.",
        "products": [
          "diagrams/04_relational_source_erd.drawio",
          "docs/04_source_model_handoff.md"
        ],
        "evidence": [
          "evidence/TV5_week1/upstream_review_20261129/source_documents_checks.csv",
          "reports/TV5_upstream_week1_review.md"
        ],
        "limits": "Review phối hợp theo kế hoạch thực thi. Reviewer chính trong tracker vẫn TV1; đây là PASS thiết kế tuần 1, không phải PASS toàn bộ C04 hoặc FK DB.",
        "formalStatus": "DONE / PASS · chốt theo yêu cầu TV1",
        "rawCells": {
          "A32": {
            "value": "L2-04",
            "formula": null,
            "formulaAttributes": null
          },
          "B32": {
            "value": "TV2",
            "formula": null,
            "formulaAttributes": null
          },
          "C32": {
            "value": "Tuần 1",
            "formula": null,
            "formulaAttributes": null
          },
          "D32": {
            "value": 5,
            "formula": null,
            "formulaAttributes": null
          },
          "E32": {
            "value": 7,
            "formula": null,
            "formulaAttributes": null
          },
          "F32": {
            "value": null,
            "formula": "IF(Cai_dat!$B$5=\"\",\"\",Cai_dat!$B$5+E32-1)",
            "formulaAttributes": {}
          },
          "G32": {
            "value": "Phác ERD 3 bảng record, source_file và các bảng ref dự kiến; không vẽ FK nghiệp vụ chưa kiểm",
            "formula": null,
            "formulaAttributes": null
          },
          "H32": {
            "value": "diagrams/04_relational_source_erd.drawio v0 cho TV1 gửi thầy",
            "formula": null,
            "formulaAttributes": null
          },
          "I32": {
            "value": "C04",
            "formula": null,
            "formulaAttributes": null
          },
          "J32": {
            "value": "TV1",
            "formula": null,
            "formulaAttributes": null
          },
          "K32": {
            "value": "TV1",
            "formula": null,
            "formulaAttributes": null
          },
          "L32": {
            "value": "P0",
            "formula": null,
            "formulaAttributes": null
          },
          "M32": {
            "value": "DONE",
            "formula": null,
            "formulaAttributes": null
          },
          "N32": {
            "value": 100,
            "formula": null,
            "formulaAttributes": null
          },
          "O32": {
            "value": "https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/fa3d73928e2cd89d36416aac992df6bc9b54a3ee/diagrams/04_relational_source_erd.drawio",
            "formula": null,
            "formulaAttributes": null
          },
          "P32": {
            "value": "https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/main/reports/TV5_status_review_20261129.md",
            "formula": null,
            "formulaAttributes": null
          },
          "Q32": {
            "value": "PASS",
            "formula": null,
            "formulaAttributes": null
          },
          "R32": {
            "value": "TV1 (Codex chốt theo yêu cầu)",
            "formula": null,
            "formulaAttributes": null
          },
          "S32": {
            "value": 1,
            "formula": null,
            "formulaAttributes": {
              "t": "shared",
              "si": "0"
            }
          },
          "T32": {
            "value": "CHỜ NGÀY BẮT ĐẦU",
            "formula": null,
            "formulaAttributes": {
              "t": "shared",
              "ca": "1",
              "si": "1"
            }
          },
          "U32": {
            "value": 46355,
            "formula": null,
            "formulaAttributes": null
          },
          "V32": {
            "value": "Hạn mới theo T0=18/11/2026: 21/11. TV3 đang BLOCKED ở L3-04 chờ ERD v0. Issue #10.\nĐồng bộ 29/11/2026: Đã có ERD v0/v1; khóa file + ordinal, không employee_id. Quan hệ lookup chưa đủ căn cứ giữ PARTIAL; chấp thuận phương án của thầy không xác minh tự động các FK.\nChốt 29/11/2026: TV5 đã kiểm độc lập, Codex xác minh lại và chốt DONE/PASS theo yêu cầu TV1; issue #10. Chỉ nghiệm thu phạm vi tuần 1, không nâng thành PASS full G2/G3 hoặc miền mã lịch sử.",
            "formula": null,
            "formulaAttributes": null
          },
          "W32": {
            "value": "Ghi rõ trong phân công",
            "formula": null,
            "formulaAttributes": null
          }
        },
        "status": "DONE",
        "selfProgress": 100,
        "reviewerExpected": "TV1",
        "checksCount": 5
      },
      {
        "id": "L2-05",
        "row": 33,
        "owner": "TV2",
        "title": "Taxonomy và luồng dữ liệu nguồn",
        "result": "PASS",
        "expected": "Đủ năm nhánh, ví dụ truy được về file/tháng thật; phân biệt quy trình OPM với pipeline nhóm và nhãn dữ liệu trên mũi tên.",
        "finding": "Đủ năm nhánh; các ví dụ 0301/GS/AC/SC tồn tại. Số 43 Accessions lệch tháng và 24.088 Separations khớp nguồn tháng 04. Sơ đồ tách ranh giới bàn giao.",
        "nextAction": "Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu.",
        "products": [
          "docs/03_taxonomy.md",
          "diagrams/03_opm_source_flow.drawio"
        ],
        "evidence": [
          "evidence/TV5_week1/upstream_review_20261129/source_documents_checks.csv",
          "reports/TV5_upstream_week1_review.md"
        ],
        "limits": "Không nghiệm thu EDA chuyên sâu hoặc mô hình DW từ kết quả này.",
        "formalStatus": "DONE / PASS · chốt theo yêu cầu TV1",
        "rawCells": {
          "A33": {
            "value": "L2-05",
            "formula": null,
            "formulaAttributes": null
          },
          "B33": {
            "value": "TV2",
            "formula": null,
            "formulaAttributes": null
          },
          "C33": {
            "value": "Tuần 1",
            "formula": null,
            "formulaAttributes": null
          },
          "D33": {
            "value": 6,
            "formula": null,
            "formulaAttributes": null
          },
          "E33": {
            "value": 7,
            "formula": null,
            "formulaAttributes": null
          },
          "F33": {
            "value": null,
            "formula": "IF(Cai_dat!$B$5=\"\",\"\",Cai_dat!$B$5+E33-1)",
            "formulaAttributes": {}
          },
          "G33": {
            "value": "Viết taxonomy có ví dụ mã/giá trị từ dataset thật, data flow của nguồn theo tài liệu OPM; ghi mũi tên là dữ liệu, không phải hành động",
            "formula": null,
            "formulaAttributes": null
          },
          "H33": {
            "value": "docs/03_taxonomy.md, diagrams/03_opm_source_flow.drawio",
            "formula": null,
            "formulaAttributes": null
          },
          "I33": {
            "value": "C03",
            "formula": null,
            "formulaAttributes": null
          },
          "J33": {
            "value": "TV5",
            "formula": null,
            "formulaAttributes": null
          },
          "L33": {
            "value": "P0",
            "formula": null,
            "formulaAttributes": null
          },
          "M33": {
            "value": "DONE",
            "formula": null,
            "formulaAttributes": null
          },
          "N33": {
            "value": 100,
            "formula": null,
            "formulaAttributes": null
          },
          "O33": {
            "value": "https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/fa3d73928e2cd89d36416aac992df6bc9b54a3ee/docs/03_taxonomy.md",
            "formula": null,
            "formulaAttributes": null
          },
          "P33": {
            "value": "https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/main/reports/TV5_status_review_20261129.md",
            "formula": null,
            "formulaAttributes": null
          },
          "Q33": {
            "value": "PASS",
            "formula": null,
            "formulaAttributes": null
          },
          "R33": {
            "value": "TV1 (Codex chốt theo yêu cầu)",
            "formula": null,
            "formulaAttributes": null
          },
          "S33": {
            "value": 1,
            "formula": null,
            "formulaAttributes": {
              "t": "shared",
              "si": "0"
            }
          },
          "T33": {
            "value": "CHỜ NGÀY BẮT ĐẦU",
            "formula": null,
            "formulaAttributes": {
              "t": "shared",
              "ca": "1",
              "si": "1"
            }
          },
          "U33": {
            "value": 46355,
            "formula": null,
            "formulaAttributes": null
          },
          "V33": {
            "value": "Hạn mới theo T0=18/11/2026: 25/11; làm sau khi giao ERD v0. Issue #11.\nĐồng bộ 29/11/2026: Đã nộp taxonomy 5 nhánh, ví dụ nguồn và sơ đồ dòng công bố OPM; chờ TV1/TV5 review sản phẩm.\nChốt 29/11/2026: TV5 đã kiểm độc lập, Codex xác minh lại và chốt DONE/PASS theo yêu cầu TV1; issue #11. Chỉ nghiệm thu phạm vi tuần 1, không nâng thành PASS full G2/G3 hoặc miền mã lịch sử.",
            "formula": null,
            "formulaAttributes": null
          },
          "W33": {
            "value": "Ghi rõ trong phân công",
            "formula": null,
            "formulaAttributes": null
          }
        },
        "status": "DONE",
        "selfProgress": 100,
        "reviewerExpected": "TV5",
        "checksCount": 7
      },
      {
        "id": "L3-01",
        "row": 47,
        "owner": "TV3",
        "title": "Môi trường PostgreSQL và cấu hình mẫu",
        "result": "PASS",
        "expected": "Dependencies cài được, cấu hình mẫu không chứa mật khẩu; kết nối được và tạo đủ bảy schema, chạy lại an toàn.",
        "finding": "Cài đúng requirements, pip check đạt. Chạy SQL tạo đủ 7 schema hai lần trong cụm QA riêng; cấu hình mẫu dùng placeholder.",
        "nextAction": "Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu.",
        "products": [
          "docs/06_environment_setup.md",
          "configs/.env.example",
          "sql/01_create_schemas.sql",
          "requirements.txt"
        ],
        "evidence": [
          "evidence/TV5_week1/upstream_review_20261129/database_replay.json",
          "evidence/TV5_week1/upstream_review_20261129/environment_dependencies.txt",
          "reports/TV5_upstream_week1_review.md"
        ],
        "limits": "Kiểm trực tiếp trên macOS/PostgreSQL 17.12. Không tuyên bố vừa cài lại trên Windows hay tái tạo chính xác máy TV3.",
        "formalStatus": "DONE / PASS · chốt theo yêu cầu TV1",
        "rawCells": {
          "A47": {
            "value": "L3-01",
            "formula": null,
            "formulaAttributes": null
          },
          "B47": {
            "value": "TV3",
            "formula": null,
            "formulaAttributes": null
          },
          "C47": {
            "value": "Tuần 1",
            "formula": null,
            "formulaAttributes": null
          },
          "D47": {
            "value": 1,
            "formula": null,
            "formulaAttributes": null
          },
          "E47": {
            "value": 3,
            "formula": null,
            "formulaAttributes": null
          },
          "F47": {
            "value": null,
            "formula": "IF(Cai_dat!$B$5=\"\",\"\",Cai_dat!$B$5+E47-1)",
            "formulaAttributes": {}
          },
          "G47": {
            "value": "Chọn DB chính (mặc định PostgreSQL), tạo cấu hình mẫu và tài liệu cách chạy trên Windows; không commit secrets",
            "formula": null,
            "formulaAttributes": null
          },
          "H47": {
            "value": "configs/.env.example, docs/06_environment_setup.md",
            "formula": null,
            "formulaAttributes": null
          },
          "I47": {
            "value": "C06",
            "formula": null,
            "formulaAttributes": null
          },
          "J47": {
            "value": "TV5",
            "formula": null,
            "formulaAttributes": null
          },
          "L47": {
            "value": "P0",
            "formula": null,
            "formulaAttributes": null
          },
          "M47": {
            "value": "DONE",
            "formula": null,
            "formulaAttributes": null
          },
          "N47": {
            "value": 100,
            "formula": null,
            "formulaAttributes": null
          },
          "O47": {
            "value": "https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/fa3d73928e2cd89d36416aac992df6bc9b54a3ee/configs/.env.example",
            "formula": null,
            "formulaAttributes": null
          },
          "P47": {
            "value": "https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/main/reports/TV5_status_review_20261129.md",
            "formula": null,
            "formulaAttributes": null
          },
          "Q47": {
            "value": "PASS",
            "formula": null,
            "formulaAttributes": null
          },
          "R47": {
            "value": "TV1 (Codex chốt theo yêu cầu)",
            "formula": null,
            "formulaAttributes": null
          },
          "S47": {
            "value": 1,
            "formula": null,
            "formulaAttributes": {
              "t": "shared",
              "si": "2"
            }
          },
          "T47": {
            "value": "CHỜ NGÀY BẮT ĐẦU",
            "formula": null,
            "formulaAttributes": {
              "t": "shared",
              "ca": "1",
              "si": "3"
            }
          },
          "U47": {
            "value": 46355,
            "formula": null,
            "formulaAttributes": null
          },
          "V47": {
            "value": "PostgreSQL 18.7, 7 schema. Chờ TV5 chạy lại (hạn 19/11). Issue #21.\nĐồng bộ 29/11/2026: Đã nộp môi trường/cấu hình mẫu và hướng dẫn. Chờ review bàn giao, không đưa kết nối thật vào tracker.\nChốt 29/11/2026: TV5 đã kiểm độc lập, Codex xác minh lại và chốt DONE/PASS theo yêu cầu TV1; issue #21. Chỉ nghiệm thu phạm vi tuần 1, không nâng thành PASS full G2/G3 hoặc miền mã lịch sử.",
            "formula": null,
            "formulaAttributes": null
          },
          "W47": {
            "value": "Ghi rõ trong phân công",
            "formula": null,
            "formulaAttributes": null
          }
        },
        "status": "DONE",
        "selfProgress": 100,
        "reviewerExpected": "TV5",
        "checksCount": 6
      },
      {
        "id": "L3-02",
        "row": 48,
        "owner": "TV3",
        "title": "Prototype ingest, đối soát và chạy lại",
        "result": "PASS",
        "expected": "Nạp dữ liệu thật đúng hash, row count, ordinal, kiểu text; chạy lại không tăng dòng; lỗi phải giữ trạng thái đã commit.",
        "finding": "Nạp 7.153 Accessions, 50.000 Employment và 24.088 Separations. Đối soát 5.348.476 ô, 0 lệch. Rerun, chặn checksum sai và rollback sau COPY đều đạt.",
        "nextAction": "Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu.",
        "products": [
          "etl/prototype_ingest.py",
          "reports/TV3_week1_prototype_results.md"
        ],
        "evidence": [
          "evidence/TV5_week1/upstream_review_20261129/database_replay.json",
          "evidence/TV5_week1/upstream_review_20261129/prototype_load_log.csv",
          "reports/TV5_upstream_week1_review.md"
        ],
        "limits": "Employment chỉ kiểm 50.000 dòng đầu. Không dùng kết quả mẫu để nhận toàn kỳ hoặc toàn bộ pipeline.",
        "formalStatus": "DONE / PASS · chốt theo yêu cầu TV1",
        "rawCells": {
          "A48": {
            "value": "L3-02",
            "formula": null,
            "formulaAttributes": null
          },
          "B48": {
            "value": "TV3",
            "formula": null,
            "formulaAttributes": null
          },
          "C48": {
            "value": "Tuần 1",
            "formula": null,
            "formulaAttributes": null
          },
          "D48": {
            "value": 3,
            "formula": null,
            "formulaAttributes": null
          },
          "E48": {
            "value": 5,
            "formula": null,
            "formulaAttributes": null
          },
          "F48": {
            "value": null,
            "formula": "IF(Cai_dat!$B$5=\"\",\"\",Cai_dat!$B$5+E48-1)",
            "formulaAttributes": {}
          },
          "G48": {
            "value": "Thử ingest 1 file Accessions + 1 phần Employment thực để kiểm tốc độ/kiểu và cách lấy source ordinal; không sinh bản ghi giả",
            "formula": null,
            "formulaAttributes": null
          },
          "H48": {
            "value": "etl/prototype_ingest.py và log số dòng",
            "formula": null,
            "formulaAttributes": null
          },
          "I48": {
            "value": "C07",
            "formula": null,
            "formulaAttributes": null
          },
          "J48": {
            "value": "TV2 / TV5",
            "formula": null,
            "formulaAttributes": null
          },
          "L48": {
            "value": "P0",
            "formula": null,
            "formulaAttributes": null
          },
          "M48": {
            "value": "DONE",
            "formula": null,
            "formulaAttributes": null
          },
          "N48": {
            "value": 100,
            "formula": null,
            "formulaAttributes": null
          },
          "O48": {
            "value": "https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/fa3d73928e2cd89d36416aac992df6bc9b54a3ee/etl/prototype_ingest.py",
            "formula": null,
            "formulaAttributes": null
          },
          "P48": {
            "value": "https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/main/reports/TV5_status_review_20261129.md",
            "formula": null,
            "formulaAttributes": null
          },
          "Q48": {
            "value": "PASS",
            "formula": null,
            "formulaAttributes": null
          },
          "R48": {
            "value": "TV1 (Codex chốt theo yêu cầu)",
            "formula": null,
            "formulaAttributes": null
          },
          "S48": {
            "value": 1,
            "formula": null,
            "formulaAttributes": {
              "t": "shared",
              "si": "2"
            }
          },
          "T48": {
            "value": "CHỜ NGÀY BẮT ĐẦU",
            "formula": null,
            "formulaAttributes": {
              "t": "shared",
              "ca": "1",
              "si": "3"
            }
          },
          "U48": {
            "value": 46355,
            "formula": null,
            "formulaAttributes": null
          },
          "V48": {
            "value": "Accessions 202504 đủ 7.153; Employment mẫu 50.000. Checksum thuộc baseline (TV1 kiểm). Kế hoạch bổ sung: nạp Separations 202504 = 24.088 trước 20/11. Issue #22.\nĐồng bộ 29/11/2026: Đã nạp prototype Accessions và phần Employment, có đếm dòng/log và kiểm lỗi; chờ review độc lập.\nChốt 29/11/2026: TV5 đã kiểm độc lập, Codex xác minh lại và chốt DONE/PASS theo yêu cầu TV1; issue #22. Chỉ nghiệm thu phạm vi tuần 1, không nâng thành PASS full G2/G3 hoặc miền mã lịch sử.",
            "formula": null,
            "formulaAttributes": null
          },
          "W48": {
            "value": "Ghi rõ trong phân công",
            "formula": null,
            "formulaAttributes": null
          }
        },
        "status": "DONE",
        "selfProgress": 100,
        "reviewerExpected": "TV2 / TV5",
        "checksCount": 24
      },
      {
        "id": "L3-03",
        "row": 49,
        "owner": "TV3",
        "title": "Kiến trúc và phương án TV4 kết nối",
        "result": "PASS",
        "expected": "Có file storage/ETL/DB/BI, địa chỉ vận hành và xác nhận TV4 restore/kết nối/SELECT hoặc bằng chứng lỗi.",
        "finding": "Có kiến trúc và gói chuyển DB. Bằng chứng TV4 tuần 2 xác nhận Windows workforce_g2_tv4 tại localhost:5432, hash dump khớp, 5 bảng và SELECT 3 KPI đúng.",
        "nextAction": "Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu.",
        "products": [
          "diagrams/06_architecture_components.drawio",
          "docs/06_environment_setup.md",
          "handoff/TV3_G2/README.md"
        ],
        "evidence": [
          "docs/11_mvp_k01_result.md",
          "evidence/TV4_week2/01_checksum_restore.png",
          "evidence/TV4_week2/02_row_counts.png",
          "evidence/TV4_week2/03_sql_kpi.png",
          "reports/TV5_upstream_week1_review.md"
        ],
        "limits": "Đã mở và xem ba ảnh Windows, đối chiếu hash dump hiện có. Đây là review bằng chứng đã bàn giao, không phải TV5 vừa điều khiển Windows, và không nghiệm thu SQL–DAX.",
        "formalStatus": "DONE / PASS · chốt theo yêu cầu TV1",
        "rawCells": {
          "A49": {
            "value": "L3-03",
            "formula": null,
            "formulaAttributes": null
          },
          "B49": {
            "value": "TV3",
            "formula": null,
            "formulaAttributes": null
          },
          "C49": {
            "value": "Tuần 1",
            "formula": null,
            "formulaAttributes": null
          },
          "D49": {
            "value": 5,
            "formula": null,
            "formulaAttributes": null
          },
          "E49": {
            "value": 7,
            "formula": null,
            "formulaAttributes": null
          },
          "F49": {
            "value": null,
            "formula": "IF(Cai_dat!$B$5=\"\",\"\",Cai_dat!$B$5+E49-1)",
            "formulaAttributes": {}
          },
          "G49": {
            "value": "Vẽ kiến trúc thành phần sơ bộ có DB, file storage, ETL, BI; ghi chính xác máy chạy DB và cách TV4 kết nối",
            "formula": null,
            "formulaAttributes": null
          },
          "H49": {
            "value": "diagrams/06_architecture_components.drawio v0",
            "formula": null,
            "formulaAttributes": null
          },
          "I49": {
            "value": "C06",
            "formula": null,
            "formulaAttributes": null
          },
          "J49": {
            "value": "TV5",
            "formula": null,
            "formulaAttributes": null
          },
          "K49": {
            "value": "TV4",
            "formula": null,
            "formulaAttributes": null
          },
          "L49": {
            "value": "P0",
            "formula": null,
            "formulaAttributes": null
          },
          "M49": {
            "value": "DONE",
            "formula": null,
            "formulaAttributes": null
          },
          "N49": {
            "value": 100,
            "formula": null,
            "formulaAttributes": null
          },
          "O49": {
            "value": "https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/fa3d73928e2cd89d36416aac992df6bc9b54a3ee/diagrams/06_architecture_components.drawio",
            "formula": null,
            "formulaAttributes": null
          },
          "P49": {
            "value": "https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/main/reports/TV5_status_review_20261129.md",
            "formula": null,
            "formulaAttributes": null
          },
          "Q49": {
            "value": "PASS",
            "formula": null,
            "formulaAttributes": null
          },
          "R49": {
            "value": "TV1 (Codex chốt theo yêu cầu)",
            "formula": null,
            "formulaAttributes": null
          },
          "S49": {
            "value": 1,
            "formula": null,
            "formulaAttributes": {
              "t": "shared",
              "si": "2"
            }
          },
          "T49": {
            "value": "CHỜ NGÀY BẮT ĐẦU",
            "formula": null,
            "formulaAttributes": {
              "t": "shared",
              "ca": "1",
              "si": "3"
            }
          },
          "U49": {
            "value": 46355,
            "formula": null,
            "formulaAttributes": null
          },
          "V49": {
            "value": "Chờ TV4 tự kết nối và chạy SELECT (hạn 20/11). Issue #23.\nĐồng bộ 29/11/2026: Đã có sơ đồ kiến trúc và cách kết nối/nhận dữ liệu; bản cập nhật tích hợp xem runbook G3.\nChốt 29/11/2026: TV5 đã kiểm độc lập, Codex xác minh lại và chốt DONE/PASS theo yêu cầu TV1; issue #23. Chỉ nghiệm thu phạm vi tuần 1, không nâng thành PASS full G2/G3 hoặc miền mã lịch sử.",
            "formula": null,
            "formulaAttributes": null
          },
          "W49": {
            "value": "Ghi rõ trong phân công",
            "formula": null,
            "formulaAttributes": null
          }
        },
        "status": "DONE",
        "selfProgress": 100,
        "reviewerExpected": "TV5",
        "checksCount": 2
      },
      {
        "id": "L3-04",
        "row": 50,
        "owner": "TV3",
        "title": "Phản biện PK/FK và ERD TV2",
        "result": "PASS",
        "expected": "Biên bản theo từng quan hệ, phiên bản đầu vào rõ, phân biệt khóa kỹ thuật với business lookup; không áp FK chưa xác minh.",
        "finding": "Bản G2 ngày 21/11 đã có đầu vào TV2 và trạng thái từng quan hệ. Hai bộ thống kê khóa mẫu đã được TV5 tính lại khớp. DDL không áp FK nghiệp vụ ref chưa xác minh.",
        "nextAction": "Đã nghiệm thu phạm vi tuần 1 theo yêu cầu TV1; tiếp tục các phần tuần sau trong giới hạn đã nêu.",
        "products": [
          "docs/TV3_week1_erd_review.md",
          "docs/04_relationship_audit.csv"
        ],
        "evidence": [
          "evidence/TV5_week1/upstream_review_20261129/database_replay_checks.csv",
          "evidence/TV5_week1/upstream_review_20261129/source_documents_checks.csv",
          "reports/TV5_upstream_week1_review.md"
        ],
        "limits": "Reviewer phối hợp theo kế hoạch thực thi, không đổi cột phân công J. Không nâng PARTIAL/UNSUPPORTED hay tự nhận toàn bộ C04.",
        "formalStatus": "DONE / PASS · chốt theo yêu cầu TV1",
        "rawCells": {
          "A50": {
            "value": "L3-04",
            "formula": null,
            "formulaAttributes": null
          },
          "B50": {
            "value": "TV3",
            "formula": null,
            "formulaAttributes": null
          },
          "C50": {
            "value": "Tuần 1",
            "formula": null,
            "formulaAttributes": null
          },
          "D50": {
            "value": 7,
            "formula": null,
            "formulaAttributes": null
          },
          "E50": {
            "value": 7,
            "formula": null,
            "formulaAttributes": null
          },
          "F50": {
            "value": null,
            "formula": "IF(Cai_dat!$B$5=\"\",\"\",Cai_dat!$B$5+E50-1)",
            "formulaAttributes": {}
          },
          "G50": {
            "value": "Xem ERD TV2 và phản biện PK/FK; cảnh báo điểm code không duy nhất hoặc hierarchy không có chứng cứ",
            "formula": null,
            "formulaAttributes": null
          },
          "H50": {
            "value": "review trên 04_relationship_audit.csv",
            "formula": null,
            "formulaAttributes": null
          },
          "I50": {
            "value": "C04",
            "formula": null,
            "formulaAttributes": null
          },
          "J50": {
            "value": "TV2 / TV1",
            "formula": null,
            "formulaAttributes": null
          },
          "K50": {
            "value": "TV2",
            "formula": null,
            "formulaAttributes": null
          },
          "L50": {
            "value": "P0",
            "formula": null,
            "formulaAttributes": null
          },
          "M50": {
            "value": "DONE",
            "formula": null,
            "formulaAttributes": null
          },
          "N50": {
            "value": 100,
            "formula": null,
            "formulaAttributes": null
          },
          "O50": {
            "value": "https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/fa3d73928e2cd89d36416aac992df6bc9b54a3ee/docs/TV3_week1_erd_review.md",
            "formula": null,
            "formulaAttributes": null
          },
          "P50": {
            "value": "https://github.com/Linhlss/KDL-2026.1---Nhom13/blob/main/reports/TV5_status_review_20261129.md",
            "formula": null,
            "formulaAttributes": null
          },
          "Q50": {
            "value": "PASS",
            "formula": null,
            "formulaAttributes": null
          },
          "R50": {
            "value": "TV1 (Codex chốt theo yêu cầu)",
            "formula": null,
            "formulaAttributes": null
          },
          "S50": {
            "value": 1,
            "formula": null,
            "formulaAttributes": {
              "t": "shared",
              "si": "2"
            }
          },
          "T50": {
            "value": "CHỜ NGÀY BẮT ĐẦU",
            "formula": null,
            "formulaAttributes": {
              "t": "shared",
              "ca": "1",
              "si": "3"
            }
          },
          "U50": {
            "value": 46355,
            "formula": null,
            "formulaAttributes": null
          },
          "V50": {
            "value": "Chờ TV2: ERD v0 (#10) và audit L2-06 (#16), dự kiến 21/11. Issue #24.\nĐồng bộ 29/11/2026: Đã nhận ERD/audit TV2 và cập nhật review G2. Gỡ BLOCKED cũ do chờ ERD; còn chờ duyệt các miền mã PARTIAL, chưa nghiệm thu chính thức.\nChốt 29/11/2026: TV5 đã kiểm độc lập, Codex xác minh lại và chốt DONE/PASS theo yêu cầu TV1; issue #24. Chỉ nghiệm thu phạm vi tuần 1, không nâng thành PASS full G2/G3 hoặc miền mã lịch sử.",
            "formula": null,
            "formulaAttributes": null
          },
          "W50": {
            "value": "Ghi rõ trong phân công",
            "formula": null,
            "formulaAttributes": null
          }
        },
        "status": "DONE",
        "selfProgress": 100,
        "reviewerExpected": "TV2 / TV1",
        "checksCount": 5
      }
    ],
    "historicalPassed": 8,
    "historicalFailed": 1,
    "historicalReviewedAt": "2026-11-29T20:03:38.458165+07:00"
  },
  "tv4Week1Review": {
    "acceptedTasks": [
      "L4-01",
      "L4-02",
      "L4-03"
    ],
    "report": "reports/TV4_week1_review_20261130.md",
    "remainingCatalogIssue": 63,
    "publication": "DEFERRED_BY_USER_UNTIL_PROJECT_COMPLETE"
  },
  "teamWeek1Status": {
    "accepted": 20,
    "total": 21,
    "deferred": [
      "L5-03"
    ],
    "administrativeFollowupIssue": 64,
    "officialScheduleVerified": false,
    "report": "reports/L1_01_review_20261130.md"
  },
  "teamProgress": {
    "date": "2026-11-30",
    "accepted": 30,
    "total": 92,
    "week1": {
      "accepted": 20,
      "total": 21
    },
    "week2": {
      "accepted": 10,
      "total": 22
    },
    "members": [
      {
        "member": "TV1",
        "total": 23,
        "accepted": 7,
        "percent": 30.434782608695652,
        "statuses": {
          "DONE": 7,
          "DOING": 4,
          "TODO": 12
        }
      },
      {
        "member": "TV2",
        "total": 18,
        "accepted": 9,
        "percent": 50.0,
        "statuses": {
          "DONE": 9,
          "DOING": 4,
          "REVIEW": 2,
          "TODO": 3
        }
      },
      {
        "member": "TV3",
        "total": 18,
        "accepted": 9,
        "percent": 50.0,
        "statuses": {
          "DONE": 9,
          "REVIEW": 7,
          "TODO": 1,
          "DOING": 1
        }
      },
      {
        "member": "TV4",
        "total": 16,
        "accepted": 3,
        "percent": 18.75,
        "statuses": {
          "DONE": 3,
          "DOING": 3,
          "REVIEW": 3,
          "TODO": 7
        }
      },
      {
        "member": "TV5",
        "total": 17,
        "accepted": 2,
        "percent": 11.764705882352942,
        "statuses": {
          "DONE": 2,
          "TODO": 13,
          "DOING": 2
        }
      }
    ],
    "weeks": [
      {
        "week": "0,5 tuần cuối",
        "total": 7,
        "accepted": 0,
        "statuses": {
          "TODO": 6,
          "DOING": 1
        }
      },
      {
        "week": "Tuần 1",
        "total": 21,
        "accepted": 20,
        "statuses": {
          "DONE": 20,
          "TODO": 1
        }
      },
      {
        "week": "Tuần 2",
        "total": 22,
        "accepted": 10,
        "statuses": {
          "DOING": 8,
          "DONE": 10,
          "TODO": 2,
          "REVIEW": 2
        }
      },
      {
        "week": "Tuần 3",
        "total": 16,
        "accepted": 0,
        "statuses": {
          "DOING": 5,
          "TODO": 5,
          "REVIEW": 6
        }
      },
      {
        "week": "Tuần 4",
        "total": 15,
        "accepted": 0,
        "statuses": {
          "TODO": 11,
          "REVIEW": 4
        }
      },
      {
        "week": "Tuần 5",
        "total": 11,
        "accepted": 0,
        "statuses": {
          "TODO": 11
        }
      }
    ],
    "source": "Progress_Tracker_DW_BI_Nhom13_5_5_tuan.xlsx",
    "sourceSha256": "d23e1f5b701be54eac0927f08c6fa3e763044341e13e41a4ec2a3a842a0602ab",
    "reviewer": "Codex theo ủy quyền TV1",
    "report": "reports/Week2_acceptance_20261130.md",
    "public": "DEFERRED",
    "googleSheetsUpdated": false,
    "publishedSiteUpdated": false,
    "issuesKeptOpen": [
      18,
      29,
      33
    ],
    "closedIssues": [
      16,
      20,
      25,
      26,
      28,
      30
    ],
    "githubSync": "VERIFIED"
  }
};
