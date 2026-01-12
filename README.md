# 📦 Case Study: Phân tích giỏ hàng với Apriori

## 👥 Thông tin Nhóm

- **Nhóm:**
- **Thành viên:**
  - Ngô Văn Quân
  - Phan Lưu Phong
  - Trần Văn Phong
  - Trần Anh Tú
- **Chủ đề:**
- **Dataset:** Online Retail (UCI)

## Mục tiêu

Mục tiêu của nhóm là:
Trong bài thực hành này, nhóm áp dụng thuật toán Apriori để khai phá các luật
kết hợp từ dữ liệu bán lẻ trực tuyến, từ đó rút ra các insight phục vụ chiến lược bán chéo
và gợi ý sản phẩm.

## 1. Ý tưởng & Feynman Style

Giải thích lại bài toán theo cách **dễ hiểu nhất** (không technical):

- Thuật toán Apriori được sử dụng để tìm:
  1.  Frequent Itemsets
  2.  Association Rules
- Lý do mà thuật toán Apriori phù hợp với bài toán giỏ hàng vì:
  - Dữ liệu giỏ hàng rất "thưa": Mỗi người chỉ mua vài món trong hàng nghìn sản phẩm
  - Apriori thông minh: Nó không kiểm tra tất cả tổ hợp (sẽ mất cả đời!), mà chỉ tập trung vào những nhóm "có tiềm năng"
  - Nguyên lý đơn giản: "Nếu {Bánh mì, Bơ} không phổ biến → thì {Bánh mì, Bơ, Sữa} chắc chắn không phổ biến" → bỏ qua luôn, tiết kiệm thời gian
- Ý tưởng thuật toán (1–2 câu thôi)
  - Apriori lọc dần từ sản phẩm đơn lẻ phổ biến → cặp đôi phổ biến → nhóm 3, nhóm 4... bằng cách chỉ xét những tổ hợp được tạo từ các nhóm nhỏ hơn đã "đậu" trước đó, tránh lãng phí thời gian kiểm tra triệu tỷ tổ hợp vô nghĩa.

## 2. Quy trình Thực hiện

1. Load & làm sạch dữ liệu
2. Tạo ma trận basket
3. Áp dụng Apriori
4. Trích xuất luật
5. Trực quan hóa
6. Phân tích insight

## 3. Tiền xử lý Dữ liệu

- Những bước làm sạch:

  - Loại bỏ các hóa đơn bị hủy
  - Chỉ giữ giao dịch tại United Kingdom
  - Loại bỏ các dòng thiếu CustomerID
  - Loại bỏ giao dịch có số lượng hoặc đơn giá không hợp lệ
  - Chuyển đổi dữ liệu sang dạng giỏ hàng (one-hot encoding)

- Thống kê nhanh:
  - Tổng số luật ban đầu: 3.856
  - Số luật sau khi lọc: 1.794
    ![alt text](image-1.png)

## 4. Áp dụng Apriori

**Tham số sử dụng:**

- `min_support = 0.02`
- `min_threshold = 1.2`
- `max_len = 2`

```python
from mlxtend.frequent_patterns import apriori, association_rules

frequent_itemsets = apriori(basket_df, min_support=0.02, use_colnames=True)
rules = association_rules(frequent_itemsets, metric="lift", min_threshold=1.2)
rules.sort_values("lift", ascending=False, inplace=True)
rules.head()
```

## 5. Trực quan hóa (Visualization)

- 5.1. Top luật theo Lift
  ![alt text](image-2.png)
  => Biểu đồ cho thấy các luật có <b>Lift rất cao (> 70)</b>, chủ yếu thuộc nhóm sản phẩm <b>HERB
  MARKER</b>. Điều này phản ánh mối quan hệ bổ trợ cực mạnh giữa các sản phẩm trong cùng
  nhóm.
- 5.2. Scatter Support vs Confidence
  ![alt text](image-3.png)
  => Biểu đồ thể hiện phần lớn các luật có support thấp nhưng confidence cao. Những luật có Lift
  lớn tập trung ở vùng support thấp, phản ánh các <b>luật niche</b> nhưng mang giá trị dự báo cao.
- 5.3. Network Graph
  ![alt text](image-4.png)
  => Mạng lưới luật kết hợp cho thấy các sản phẩm như <b>HERB MARKER PARSLEY và HERB
  MARKER ROSEMARY</b> đóng vai trò trung tâm, xuất hiện nhiều lần trong các luật với vai
  trò kết nối.

## 6. Insight từ Kết quả

- Insight 1 – Sản phẩm trung tâm
  Các sản phẩm thuộc nhóm HERB MARKER đóng vai trò trung tâm trong hành vi mua sắm.
- Insight 2 – Cơ hội bán chéo
  Các luật có Lift rất cao cho thấy khả năng bán theo combo là rất lớn.
- Insight 3 – Luật niche
  Mặc dù support thấp (~1%), confidence cao (>90%) phản ánh hành vi mua sắm ổn định của
  một phân khúc khách hàng.
- Insight 4 – Luật ít giá trị
  Các luật có confidence cao nhưng lift thấp chủ yếu do sản phẩm vế phải quá phổ biến.
- Insight 5 – Tối ưu tham số
  Việc lựa chọn ngưỡng support hợp lý giúp cân bằng giữa số lượng và chất lượng luật.

## 7. Kết luận & Đề xuất Kinh doanh

    7.1.   Cross-sell (Bán chéo)

    - Tạo combo "Bộ 4 HERB MARKER" (PARSLEY, ROSEMARY, THYME, BASIL) giảm 15-20%
    - Gợi ý tự động trên web: Khi thêm PARSLEY vào giỏ → popup "Khách thường mua thêm ROSEMARY"
    - Email remarketing: Gửi ưu đãi cho khách đã mua PARSLEY nhưng chưa mua ROSEMARY

    7.2.  Sắp xếp hàng trên kệ

    - Đặt cả nhóm HERB MARKER cạnh nhau trên cùng 1 kệ, tầm mắt
    - End-cap displays: Trưng bày combo ở đầu/cuối hàng (vị trí có lượt xem cao)

    7.3.  Khuyến mãi theo mùa

    - Mùa xuân (T3-5): "Mua 2 tặng 1" cho combo HERB MARKER (khách làm vườn)
    - Trước Giáng sinh: Tặng túi quà khi mua combo ≥ 3 món (khách mua quà handmade)
    - Thanh lý kho: Ghép hàng ế với HERB MARKER thành "Mystery Box" giá rẻ
