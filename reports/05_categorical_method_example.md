# Ví dụ Chi-square và Cramér’s V từ Employment 202504

Nguồn là bảng chéo [agency_occupation](05_crosstab_agency_occupation.csv). Ô minh họa có nhóm dòng **VA** và nhóm cột **0301**.

1. Oij = 9,765. Tổng dòng = 471,620. Tổng cột = 109,661. N = 2,271,969.
2. Eij = tổng dòng × tổng cột / N = 22763.65602700.
3. Đóng góp của ô = (Oij − Eij)² / Eij = 7422.58002439.
4. Cộng mọi ô được χ² = 1395108.202648, df = 100.
5. V = sqrt(χ² / [N × min(r−1, c−1)]) = 0.247801.

E nhỏ nhất = 1682.739. Có 0/121 ô E < 5. Cramér’s V phụ thuộc cách phân nhóm. Các mã hiếm được gom vào Other.


## Chọn phương pháp và giới hạn

Agency và Occupational Series là nhãn danh nghĩa. Giá trị số gán cho mã không có khoảng cách định lượng có ý nghĩa. Chỉ đổi cách đánh số nhãn cũng có thể làm hệ số Pearson thay đổi, dù quan hệ giữa các nhóm không đổi. Ví dụ X=Y=[1,2,3] có r=1; đổi mã Y thành [1,3,2] cho r=0,5, trong khi liên hệ phân loại vẫn hoàn hảo.

Vì vậy dùng bảng chéo, kiểm tần số kỳ vọng và báo cáo chi-square/Cramér's V cho các nhãn này. Pearson vẫn có cách dùng hợp lệ với dữ liệu định lượng hoặc biến chỉ báo nhị phân được định nghĩa có chủ đích.

N lớn làm p-value rất nhỏ mà không tự chứng minh tác động lớn. V phụ thuộc cách gom Other và phần dữ liệu đủ điều kiện; đây là liên hệ trong snapshot, không chứng minh nhân quả hoặc đại diện cho phần REDACTED. Cell sau tái tính từ CSV 121 ô thật, rồi kiểm ví dụ đổi mã.


## Minh chứng bàn giao L2-11

[Slide phương pháp](C05_L2_11_method.pptx) trình bày phép tính từ bảng chéo và lý do tránh Pearson trực tiếp trên mã. [Notebook nguồn](../notebooks/01_eda.ipynb) có cell `l211-method-explanation` và `l211-method-output`. [Bản đã thực thi bởi reviewer](../evidence/TV1_week2/final_review_20261202/L2_11_eda_executed.ipynb) giữ output của cả lượt chạy; [kết quả số](../evidence/TV1_week2/final_review_20261202/L2_11_method_result.json) dùng để đối chiếu slide. Thực thi này do Codex, không ghi TV5 đã chạy hoặc ký nghiệm thu.
