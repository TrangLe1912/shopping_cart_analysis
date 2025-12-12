# 📋 HƯỚNG DẪN ĐIỀN CASE STUDY - Apriori Analysis

## 🎯 CÁC PHẦN CẦN ĐIỀN VÀ HƯỚNG DẪN CHI TẾT

---

## **1. Thông tin Nhóm** (Phần đầu)

```
## 👥 Thông Tin Nhóm
- **Nhóm:** [ĐIỀN: Tên nhóm của bạn, ví dụ "Nhóm 5"]
- **Thành viên:** 
  - [ĐIỀN: Tên thành viên 1]
  - [ĐIỀN: Tên thành viên 2]
  - [ĐIỀN: Tên thành viên 3]
- **Chủ đề:** Phân tích Giỏ hàng (Market Basket Analysis) với thuật toán Apriori
- **Dataset:** Online Retail (UCI - UK online retail transactions)
```

---

## **2. Mục tiêu** (1-3 dòng)

```
## Mục tiêu 
Mục tiêu của nhóm là:  
> [ĐIỀN: Một trong các mục tiêu dưới đây]

Ví dụ:
> Khám phá quy luật mua hàng của khách (product associations) để tối ưu hóa 
> chiến lược cross-selling, bundle promotion, và sắp xếp hàng trên kệ.
> Từ đó tăng doanh số và customer satisfaction.
```

---

## **3. Ý tưởng & Feynman Style**

### Cách giải thích dễ hiểu (KHÔNG TECHNICAL):

```
### 💡 Ý tưởng & Feynman Style

**Apriori dùng làm gì?**
[ĐIỀN VĂN BẢN DƯỚI ĐÂY]
Nó giúp tìm ra những sản phẩm nào THƯỜNG được mua cùng nhau.
Ví dụ: Khách mua bánh mì → cũng hay mua bơ
Khách mua máy ảnh → cũng hay mua thẻ nhớ

**Tại sao phù hợp cho bài toán giỏ hàng?**
[ĐIỀN VĂN BẢN DƯỚI ĐÂY]
Vì nó chính xác tìm ra "best seller pairs" - những cặp sản phẩm bán chạy nhất.
Cửa hàng dùng để:
- Bố trí sản phẩm gần nhau trên kệ
- Tạo khuyến mãi bundle "Mua A + B = giảm 20%"
- Training nhân viên "Khi khách mua A, gợi ý B ngay"

**Ý tưởng thuật toán (1-2 câu):**
[ĐIỀN VĂN BẢN DƯỚI ĐÂY]
Apriori quét từng lần qua dữ liệu giỏ hàng:
- Lần 1: Tìm sản phẩm bán chạy (1 item)
- Lần 2: Tìm cặp sản phẩm bán cùng (2 items)
- Lần 3, 4, 5... tiếp tục tìm bộ 3, 4, 5 sản phẩm mua cùng
Rồi từ đó tạo ra "luật" → Nếu mua A thì hay mua B (%)
```

---

## **4. Quy Trình Thực Hiện** (Đã có sẵn, CHỈ CẦN CHECK)

✅ **Quy trình bạn đã làm:**
1. ✅ Load & làm sạch dữ liệu  
2. ✅ Tạo ma trận basket  
3. ✅ Áp dụng Apriori  
4. ✅ Trích xuất luật  
5. ✅ Trực quan hóa  
6. ✅ Phân tích insight  

**Cách ghi:** Chỉ cần confirm là đã làm hết 6 bước

---

## **5. Tiền Xử Lý Dữ Liệu**

### 5a. Những bước làm sạch (CẦN ĐIỀN):

```
### Tiền xử lý Dữ liệu

**Những bước làm sạch:**
- ✅ Loại bỏ sản phẩm "rỗng" (missing Description)
  [LẤY TỬ: Notebook cell "Làm sạch dữ liệu"]
  → Xóa bao nhiêu dòng? Ghi con số

- ✅ Loại bỏ transaction bị cancel (InvoiceNo bắt đầu "C")
  [LẤY TỬ: Notebook cell "Làm sạch dữ liệu"]
  → Xóa bao nhiêu dòng? Ghi con số

- ✅ Loại bỏ số lượng âm (Quantity < 0)
  [LẤY TỬ: Notebook cell "Làm sạch dữ liệu"]
  → Xóa bao nhiêu dòng? Ghi con số

- ✅ Lọc chỉ UK customers
  [LẤY TỬ: Notebook cell "Làm sạch dữ liệu"]
  → Giữ lại bao nhiêu dòng? Ghi con số
```

### 5b. Thống kê nhanh (COPY NGAY TỬ NOTEBOOK):

```
**Thống kê nhanh:**
- **Số giao dịch sau lọc:** [COPY TỬ NOTEBOOK]
  → Cell "Làm sạch dữ liệu", dòng "Số giao dịch: ..."
  → VÍ DỤ: 18,019

- **Số sản phẩm duy nhất:** [COPY TỬ NOTEBOOK]
  → Cell "Làm sạch dữ liệu", dòng "Số sản phẩm: ..."
  → VÍ DỤ: 4,007

- **Số khách hàng:** [COPY TỬ NOTEBOOK]
  → Cell "Làm sạch dữ liệu", dòng "Số khách hàng: ..."
  → VÍ DỤ: 3,921

- **Tổng giá trị giao dịch:** [COPY TỬ NOTEBOOK]
  → Cell "Làm sạch dữ liệu", dòng "Tổng giá trị: £..."
  → VÍ DỤ: £9,025,222.08
```

---

## **6. Áp dụng Apriori**

### 6a. Tham số sử dụng (COPY TỬ NOTEBOOK):

```
**Tham số sử dụng:**
- `min_support = 0.02`        [LẤY TỬ: Cell "Chạy Apriori", dòng min_support_default]
- `min_confidence = 0.5`       [LẤY TỬ: Cell "Chạy Apriori", dòng min_confidence_default]
- `min_lift = 1.0`             [LẤY TỬ: Cell "Chạy Apriori", dòng min_lift_default]
- `max_len = 5`                [LẤY TỬ: Cell "Chạy Apriori", dòng max_len]

**Giải thích tham số:**
- min_support = 2%: Chỉ lấy những cặp sản phẩm mua cùng ít nhất 2% giao dịch
- min_confidence = 50%: Nếu mua A, khả năng mua B >= 50%
- min_lift = 1.0: Độ liên quan >= 1.0x (bất kỳ mối quan hệ)
- max_len = 5: Tối đa tìm bộ 5 sản phẩm mua cùng
```

### 6b. Kết quả sau khi chạy Apriori (COPY TỬ NOTEBOOK):

```
**Kết quả:**
```python
from mlxtend.frequent_patterns import apriori, association_rules

frequent_itemsets = apriori(basket_df, min_support=0.02, use_colnames=True, max_len=5)
rules = association_rules(frequent_itemsets, metric="lift", min_threshold=1.0)
rules.sort_values("lift", ascending=False, inplace=True)

print(f"Frequent Itemsets: {len(frequent_itemsets)}")  # [COPY CON SỐ TỬ NOTEBOOK]
print(f"Association Rules: {len(rules)}")              # [COPY CON SỐ TỬ NOTEBOOK]
print(f"Average Lift: {rules['lift'].mean():.2f}")     # [COPY GIÁ TRỊ TỬ NOTEBOOK]
print(f"Average Confidence: {rules['confidence'].mean():.2%}")  # [COPY TỬ NOTEBOOK]
```

**VÍ DỤ OUTPUT (LẤY TỬ NOTEBOOK):**
```
Frequent Itemsets: 400
Association Rules: 218
Average Lift: 8.29
Average Confidence: 45.29%
```
```

---

## **7. Trực quan hóa (Visualization)**

### 7a. Hình 1 - Bar Chart

```
### Hình 1: Top 20 Association Rules by Lift (Bar Chart)

[CHỤP ẢNH: Từ notebook output của cell "BIỂU ĐỒ 1: Bar Chart"]
📍 VỊ TRÍ CHỤP: Chạy cell "### BIỂU ĐỒ 1: Bar Chart" → xuất hiện đồ thị

**Caption mô tả:**
Biểu đồ này hiển thị 20 luật mua hàng mạnh nhất (Lift cao nhất).
Trục ngang là Lift (mức độ liên quan) - càng cao càng tốt.
Các rule ở trên cùng là những cặp sản phẩm THƯỜNG được mua cùng.
Ví dụ: Lift = 5 nghĩa là khách mua A có khả năng mua B gấp 5 lần bình thường.

**Ứng dụng:** Cửa hàng nên bố trí những sản phẩm này gần nhau trên kệ.
```

### 7b. Hình 2 - Scatter Plot

```
### Hình 2: Support vs Confidence (Bubble size = Lift)

[CHỤP ẢNH: Từ notebook output của cell "BIỂU ĐỒ 2: Scatter Plot"]
📍 VỊ TRÍ CHỤP: Chạy cell "### BIỂU ĐỒ 2: Scatter Plot" → xuất hiện đồ thị

**Caption mô tả:**
Biểu đồ scatter hiển thị mối quan hệ 3 chiều:
- Trục X (Support): Tần suất mua cùng (%) - càng phải càng phổ biến
- Trục Y (Confidence): Độ chắc chắn (%) - càng cao càng chắc chắn
- Kích thước bong bóng (Lift): Mức độ liên quan - bong bóng to = liên quan mạnh

Vùng góc phải-trên là "lý tưởng" (Support cao, Confidence cao, Lift cao).

**Ứng dụng:** Ưu tiên bundle những luật ở khu vực này → tăng conversion cao nhất.
```

### 7c. Hình 3 - Network Graph

```
### Hình 3: Product Network (Top 30 Rules)

[CHỤP ẢNH: Từ notebook output của cell "BIỂU ĐỒ 3: Network Graph"]
📍 VỊ TRÍ CHỤP: Chạy cell "### BIỂU ĐỒ 3: Network Graph" → xuất hiện đồ thị

**Caption mô tả:**
Biểu đồ mạng lưới hiển thị mối quan hệ giữa các sản phẩm:
- Các tròn (nodes) = sản phẩm, kích thước càng to = có vai trò càng quan trọng (hub)
- Các mũi tên (edges) = "A thường mua cùng B", độ dày = mức độ mạnh (Lift)
- Các cluster (cụm) = nhóm sản phẩm mua cùng nhau

Ví dụ: Nếu thấy sản phẩm X có nhiều mũi tên đi vào/ra → X là "sản phẩm hub"
       → Nên đặt ở vị trí chiến lược (entrance, high visibility)

**Ứng dụng:** Thiết kế cấu trúc kệ hàng, tạo product clusters.
```

---

## **8. Insight từ Kết Quả**

### ✅ BẠN ĐÃ CÓ 5 INSIGHT - CHỈ CẦN COPY & CHỈNH SỬA:

```
## 6. Insight từ Kết Quả

**Insight #1: Sản phẩm Hub**
[COPY TỬ NOTEBOOK - Cell "INSIGHT 1"]
→ Top 3 sản phẩm xuất hiện nhiều nhất trong các luật
→ Đề xuất: Bố trí ở entrance, tạo bundle promotional
→ Kỳ vọng KPI: Tăng ATV 15-25%

**Insight #2: Confidence cao vs Thấp**
[COPY TỬ NOTEBOOK - Cell "INSIGHT 2"]
→ Rules có confidence >= 70% = "mua chắc chắn"
→ Đề xuất: Tạo "MUST-SELL" strategy, automatic upsell
→ Kỳ vọng KPI: Conversion rate +25-35%

**Insight #3: Lift cao = Mối quan hệ THỰC**
[COPY TỬ NOTEBOOK - Cell "INSIGHT 3"]
→ Rules có lift >= 5 = liên quan rất mạnh (không phải巧合)
→ Đề xuất: Prioritize high-lift rules, đảm bảo stock
→ Kỳ vọng KPI: Paired product sales +30-50%

**Insight #4: Support cao = Sản phẩm bán chạy**
[COPY TỬ NOTEBOOK - Cell "INSIGHT 4"]
→ Rules có support >= 5% = phổ biến, stable revenue
→ Đề xuất: Tăng stock, permanent bundling, scale ra cửa hàng khác
→ Kỳ vọng KPI: Revenue +10-20%

**Insight #5: Antecedent vs Consequent**
[COPY TỬ NOTEBOOK - Cell "INSIGHT 5"]
→ Hook & Sell: Antecedents = entry products, Consequents = upsell
→ Đề xuất: Bố trí cách nhau 2-5m để dễ khách thấy khi mua A
→ Kỳ vọng KPI: Conversion +15-25%, Avg Ticket Size +20-30%
```

---

## **9. Kết Luận & Đề Xuất Kinh Doanh**

```
## 7. Kết Luận & Đề Xuất Kinh Doanh

**Gợi ý Cross-sell & Bundle:**
[COPY TỬ NOTEBOOK - Phần "TỔNG KẾT"]
Ưu tiên top 10 rules (High Lift + High Confidence):
- Tạo bundle promo: "Mua A + B = tiết kiệm 15-20%"
- Email marketing: Gợi ý B cho khách đã mua A
- Digital ads retargeting: Người view A → quảng cáo B

**Gợi ý Sắp xếp Hàng trên Kệ:**
[COPY TỬ NOTEBOOK - INSIGHT 5]
ZONE A: ENTRANCE → Đặt sản phẩm "ANTECEDENT" (entry products)
ZONE B: MID-SHELF → Đặt sản phẩm "CONSEQUENT" gần ZONE A (2-5m)
ZONE C: CHECKOUT → Bundle promotional materials
ZONE D: HIGH-VISIBILITY → Sản phẩm HUB (bán chạy nhất)

**Gợi ý Khuyến Mãi Theo Mùa:**
[ĐIỀN VĂN BẢN TỤ]
Q1 (Tháng 1-3): Bundle "Tăng năng lượng" - sản phẩm health-related
Q2 (Tháng 4-6): Bundle "Hè sắp đến" - outdoor products
Q3 (Tháng 7-9): Bundle "Back to school" - stationery + gifts
Q4 (Tháng 10-12): Bundle "Lễ hội" - gift packages + decorations
```

---

## **10. Link Code & Notebook**

```
## 8. Link Code & Notebook

**Notebook:**
- 📓 [apriori_pipeline_analysis.ipynb](./notebooks/apriori_pipeline_analysis.ipynb)

**Library Source Code:**
- 📂 [apriori_library.py](./src/apriori_library.py)

**Repo:**
- 📦 [GitHub - shopping_cart_analysis](https://github.com/[YOUR_USERNAME]/shopping_cart_analysis)
```

---

## **11. Slide Trình Bày**

```
## 9. Slide Trình Bày

**Link Slide:**
- 🎨 [Google Slides - Apriori Case Study](https://docs.google.com/presentation/d/[YOUR_SLIDE_ID]/edit?usp=sharing)

**Nội dung Slide (gợi ý cấu trúc):**
1. Slide 1: Tiêu đề + Thành viên nhóm
2. Slide 2: Mục tiêu + Ý tưởng (Feynman style)
3. Slide 3: Quy trình (6 bước)
4. Slide 4: Tiền xử lý (thống kê)
5. Slide 5: Tham số Apriori
6. Slide 6: Hình 1 (Bar Chart) + Diễn giải
7. Slide 7: Hình 2 (Scatter Plot) + Diễn giải
8. Slide 8: Hình 3 (Network) + Diễn giải
9. Slide 9-13: Các Insight (1 slide per insight)
10. Slide 14: KPI Summary (bảng)
11. Slide 15: Roadmap 15+ hành động
12. Slide 16: Kết luận & Q&A
```

---

# 📸 HƯỚNG DẪN CHỤP SCREENSHOT

| Phần | Từ Đâu | Cách Làm |
|------|--------|---------|
| **Thống kê dữ liệu** | Notebook → Cell "Làm sạch dữ liệu" | Chạy cell → Chụp output (con số) |
| **Tham số Apriori** | Notebook → Cell "Chạy Apriori với tham số mặc định" | Chạy cell → Chụp phần "min_support, min_confidence, min_lift" |
| **Kết quả Apriori** | Notebook → Cell "Chạy Apriori với tham số mặc định" | Chạy cell → Chụp output cuối cùng (số itemsets & rules) |
| **Biểu đồ 1 (Bar)** | Notebook → Cell "BIỂU ĐỒ 1: Bar Chart" | Chạy cell → Chụp hình biểu đồ |
| **Biểu đồ 2 (Scatter)** | Notebook → Cell "BIỂU ĐỒ 2: Scatter Plot" | Chạy cell → Chụp hình biểu đồ |
| **Biểu đồ 3 (Network)** | Notebook → Cell "BIỂU ĐỒ 3: Network Graph" | Chạy cell → Chụp hình biểu đồ |
| **Insight 1-5** | Notebook → Cells "INSIGHT 1-5" | Chạy từng cell → Chụp phần phát hiện chính |
| **Tổng kết** | Notebook → Cell "TỔNG KẾT: 5 INSIGHT" | Chạy cell → Chụp bảng summary |

---

# ✅ CHECKLIST HOÀN THÀNH

```
□ Điền thông tin nhóm (tên, thành viên)
□ Viết mục tiêu (1-3 dòng)
□ Viết Feynman style (3 câu, dễ hiểu)
□ Confirm 6 quy trình
□ Điền số liệu tiền xử lý (từ notebook)
□ Copy tham số Apriori
□ Copy kết quả (itemsets, rules, avg lift)
□ Chụp 3 biểu đồ
□ Copy 5 insights từ notebook
□ Viết gợi ý kinh doanh
□ Thêm link slide
□ Review lại toàn bộ
□ Submit!
```

---

**Nếu có câu hỏi, hãy inbox nhé! 🎯**
