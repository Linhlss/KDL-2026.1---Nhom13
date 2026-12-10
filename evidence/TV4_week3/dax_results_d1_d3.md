# TV4 — Kết quả DAX trên dashboard D1–D3 (bản v1)

Nguồn: Power BI Desktop, mô hình `workforce_g3b_tv4` (PostgreSQL), PBIP tại `bi/powerbi/workforce_mvp_g3_d1/`.
Phạm vi: tất cả cơ quan. **Đây là kết quả chạy của TV4, chưa phải tái lập độc lập.** Bằng chứng tái lập của TV5 chưa có trong file này.

## Measure (định nghĩa nằm trong `*.SemanticModel/definition/tables/*.tmdl`)
| Measure | Bảng | Ghi chú |
|---|---|---|
| K01 Headcount | workforce_monthly | SUM(headcount), chỉ trả giá trị khi chọn đúng một tháng |
| K01 Prev, Prev Month Key | dim_action_category | headcount của tháng liền trước có dữ liệu |
| K02 Change | dim_action_category | K01 − K01 Prev |
| K03 MoM % | dim_action_category | K02 / K01 Prev |
| K04 Agency Share | dim_action_category | K01 / K01 toàn bộ cơ quan |
| K06 Accessions, K07 Separations, K08 Event Difference | personnel_flows_monthly | K08 = K06 − K07 |
| K06+K07 Events, K06 Cat, K07 Cat | personnel_flows_category_monthly | theo family / category |
| MoM Status, MoM Color, Period Status, K08 Color, Selected Month | workforce_monthly / personnel_flows_monthly | màu điều kiện và nhãn trạng thái |

## Kết quả đã quan sát
| Chỉ số | Giá trị | Tháng |
|---|---|---|
| K01 | 2,271,969 | 202504 |
| K01 các tháng 03/04/05/06 | 2,289,192 / 2,271,969 / 2,255,056 / 2,241,780 | |
| K02 | −17,223 (04), −16,913 (05), −13,276 (06) | |
| K03 | −0.75% | 202504 |
| K06 | 7,153 | 202504 |
| K07 | 24,088 | 202504 |
| K08 | −16,935 | 202504 |
| K06 các tháng 03–06 | 4,862 / 7,153 / 8,813 / 9,954 | |
| K07 các tháng 03–06 | 22,061 / 24,088 / 26,415 / 19,947 | |
| K08 các tháng 03–06 | −17,199 / −16,935 / −17,602 / −9,993 | |
| AF: K01, K04 | 170,447, 7.5% | 202504 |
| AF: K01 tháng 03 → 04 | 171,750 → 170,447 (−1,303, −0.76%) | |
| Top 10 K01 | VA 471,620 · HS 231,406 · NV 219,664 · AR 219,074 · AF 170,447 · DD 157,496 · DJ 115,576 · TR 114,791 · AG 91,578 · HE 90,360 | 202504 |

## Còn thiếu
- Tái lập độc lập (TV5) và log benchmark: chưa có link.
- Chưa đối chiếu lại bằng truy vấn SQL trực tiếp trên bản D1–D3 mới trong repo này.
