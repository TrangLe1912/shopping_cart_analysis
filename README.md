# Case Study: Phân tích giỏ hàng với Apriori

Phân tích dữ liệu bán lẻ để tìm ra mối quan hệ giữa các sản phẩm thường được mua cùng nhau bằng các kỹ thuật **Association Rule Mining** (Apriori). Project triển khai pipeline đầy đủ từ xử lý dữ liệu → phân tích → khai thác luật → sinh báo cáo.

---

## Thông tin Nhóm

- **Nhóm:** 2
- **Thành viên:**
  - Đinh Hoài Nam
  - Đỗ Trung Kiên
  - Lưu Thế Hưng
- **Chủ đề:**
- **Dataset:** Online Retail (UCI)

---

## Mục tiêu
Mục tiêu của nhóm là: gfatfgxugbcfewgfxncbghxncveby

---

## 1. Ý tưởng & Feynman Style

- Apriori được dùng để tìm ra các sản phẩm phổ biến (frequent itemsets) thỏa mãn một ngưỡng độ phổ biến tối thiểu, gọi là ngưỡng support. Nói đơn giản hơn, Apriori sẽ duyệt qua các kết hợp sản phẩm (các cặp) được mua bán phổ biến và loại bỏ sớm những kết hợp sản phẩm không đạt tần suất xuất hiện tối thiểu.
- Apriori phù hợp cho bài toán vì: thuộc tính Apriori: “Mọi tập con của một tập hợp phổ biến thì cũng phải phổ biến", tức một bộ sản phẩm nào đó được mua bán thường xuyên thì mọi bộ sản phẩm mở rộng từ nó cũng có thể được mua bán thường xuyên.
- ý tưởng thuật toán: 

## 2. Quy trình thực hiện
Các tham số có thể chỉnh trong run_papermill.py:

1) Load & làm sạch dữ liệu  
2) Tạo ma trận basket  
3) Áp dụng Apriori  
4) Trích xuất luật  
5) Trực quan hóa  
6) Phân tích insight  

## 3. Tiền xử lý Dữ liệu

- Những bước làm sạch: 
  - Loại bỏ sản phẩm "rỗng"
  - Loại bỏ các giao dịch bị hủy (InvoiceNo bắt đầu "C")
  - Loại bỏ những mục có Quantity hoặc UnitPrice âm hoặc bằng 0
  - Loại bỏ các dòng CustomerID 
  - Tính tổng giá trị mỗi dòng: Tạo cột mới TotalPrice Quantity × UnitPrice để biết doanh số của từng dòng sản phẩm trong hóa đơn.

- Thống kê nhanh:
  - Số giao dịch sau lọc:
  - Số sản phẩm duy nhất:

## 4. Áp dụng Apriori

**Tham số sử dụng:**

- `min_support = ...`
- `min_threshold = ...`
- `max_len = ... (nếu có)`

```python
from mlxtend.frequent_patterns import apriori, association_rules

frequent_itemsets = apriori(basket_df, min_support=0.002, use_colnames=True)
rules = association_rules(frequent_itemsets, metric="lift", min_threshold=1)
rules.sort_values("lift", ascending=False, inplace=True)
rules.head()
```

## 5. Trực quan hóa 
- Hình 1:
- Hình 2: 

## 6. Insight từ kết quả

## 7.  Kết luận & Đề xuất Kinh doanh

- Gợi ý cross-sell…
- Gợi ý sắp xếp hàng trên kệ…
- Gợi ý khuyến mãi theo mùa…

## 9. Slide trình bày
- Link Slide:


