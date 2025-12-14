# 📦 Case Study: Phân tích giỏ hàng với Apriori

## 👥 Thông tin Nhóm
- **Nhóm:** 
- **Thành viên:** 
  - Triệu Quốc Anh
  - …
- **Chủ đề:** 7.3.2 Chủ đề 2: Tìm sản phẩm trung tâm (Product Hub)
- **Dataset:** Online Retail (UCI)

## Mục tiêu 
Khai thác luật kết hợp từ dữ liệu giỏ hàng để tìm sản phẩm “hub” và gợi ý chiến lược cross‑sell/nghiên cứu bố trí hàng hóa.

## 1. Ý tưởng & Feynman Style
Apriori dùng làm gì?: Apriori tìm những nhóm sản phẩm thường xuất hiện cùng nhau trong các giỏ hàng.
Tại sao phù hợp?: Vì bài toán giỏ hàng là bài toán về “mối liên hệ” giữa sản phẩm — Apriori trực tiếp tìm các tập mục phổ biến và từ đó sinh ra luật dạng A → B.
Ý tưởng thuật toán (1–2 câu): Apriori lặp qua các kích thước tập mục, giữ lại các tập có support đủ lớn rồi dùng tập đó để sinh tập lớn hơn — tận dụng tính chất “con của tập phổ biến cũng phổ biến” để cắt giảm tổ hợp.
## 2. Quy trình Thực hiện
1) Load & làm sạch dữ liệu 
2) Tạo ma trận basket
3) Áp dụng Apriori để tìm frequent itemsets
4) Trích xuất luật bằng association_rules 
5) Trực quan hóa 
6) Phân tích insight & đề xuất bố trí + cross‑sell

## 3. Tiền xử lý Dữ liệu
Những bước làm sạch:
Loại bỏ sản phẩm rỗng: bỏ bản ghi có Description null/empty.
Loại bỏ transaction cancel: bỏ bản ghi có InvoiceNo bắt đầu bằng "C".
Loại bỏ số lượng âm: bỏ/loại trừ các Quantity < 0 (refunds).
Chuẩn hoá tên sản phẩm: trim, lower, loại ký tự thừa; gộp các biến thể nếu cần.
Thống kê nhanh (chạy lệnh để lấy số thực):
Số giao dịch sau lọc:: (chạy đoạn code dưới để tính)
Số sản phẩm duy nhất:: (chạy đoạn code dưới để tính)

## 4. Áp dụng Apriori
**Tham số sử dụng:**
Tham số gợi ý:
min_support = 0.01 (bắt đầu thử), giảm tới 0.002 nếu muốn tìm các combo hiếm hơn.
min_threshold = 1.0 (cho metric = lift) hoặc min_threshold = 0.3 nếu metric = confidence.
max_len = 3 (giới hạn bộ sản phẩm để tránh bùng combinatorial).

```python
from mlxtend.frequent_patterns import apriori, association_rules

frequent_itemsets = apriori(basket_df, min_support=0.002, use_colnames=True)
rules = association_rules(frequent_itemsets, metric="lift", min_threshold=1)
rules.sort_values("lift", ascending=False, inplace=True)
rules.head()
```

## 5. Trực quan hóa (Visualization)
- Hình 1: caption mô tả…
- Hình 2: caption mô tả…


## 6. Insight từ Kết quả
**Insight #1:**  Một vài sản phẩm xuất hiện lặp lại trong rất nhiều luật (appearance_count cao) — ứng viên làm “product hub”.
**Insight #2:**  Sản phẩm X có out_degree cao (nhiều luật A→B bắt nguồn từ X) — X là trigger tốt để kích hoạt cross‑sell.
**Insight #3:**   Sản phẩm Y có in_degree cao (nhiều luật dẫn tới Y) và lift trung bình cao — Y là “điểm đến” nên làm bundle/khuyến mãi.
**Insight #4:**  Có cặp sản phẩm có lift rất lớn nhưng support thấp — cơ hội cho bundle tệp khách hàng cụ thể (VIP hoặc chiến dịch target).
**Insight #5:**   Một số sản phẩm biến thể tên khác nhau phân mảnh luật — cần thống nhất SKU/Description để cải thiện chất lượng luật.

## 7. Kết luận & Đề xuất Kinh doanh
Gợi ý cross‑sell:: triển khai gợi ý realtime “Khách đang xem A → gợi ý B” cho các consequents có confidence cao.
Gợi ý sắp xếp hàng trên kệ:: đặt các cặp sản phẩm có lift/ confidence cao ở kệ gần nhau hoặc làm endcap combos cho sản phẩm hub.
Gợi ý khuyến mãi theo mùa:: dùng luật có support vừa phải + lift cao để tạo bundle ngắn hạn; dùng A/B test để xác nhận uplift.
Vận hành:: ưu tiên hub có margin tốt; kiểm tra tồn kho trước khi thiết kế bundle.

## 8. Link Code & Notebook
- Notebook:
- Repo:

## 9. Slide trình bày
- Link Slide: