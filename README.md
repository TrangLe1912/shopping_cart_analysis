# BÁO CÁO LAB 4: DỰ BÁO CHẤT LƯỢNG KHÔNG KHÍ (TIME SERIES FORECASTING)

**Môn học:** Khai phá dữ liệu (Data Mining)  
**Nhóm thực hiện:** Nhóm 2  
**Dataset:** Beijing Multi-Site Air-Quality Data (PRSA2017)  
**Mục tiêu:** Dự báo nồng độ bụi mịn PM2.5 tại trạm Aotizhongxin dựa trên dữ liệu lịch sử.

---

## PHẦN 1: TIỀN XỬ LÝ DỮ LIỆU & EDA (QUESTION 1)

### 1.1. Tải và Làm sạch dữ liệu
* **Dữ liệu thô:** Dataset bao gồm dữ liệu chất lượng không khí từ năm 2013 đến 2017.
* **Kích thước dữ liệu thô:** `(420768, 18)` dòng/cột.
* **Xử lý:**
    * Xử lý giá trị thiếu (Missing values).
    * Chuyển đổi cột thời gian (`datetime`).
    * Tạo các đặc trưng thời gian (Time features): Giờ, ngày, tháng, năm.
    * Tạo các đặc trưng độ trễ (**Lag features**): `lag_1` (1h trước), `lag_3`, `lag_24` (1 ngày trước).
    * Tạo nhãn phân lớp `aqi_class` dựa trên chỉ số PM2.5 trung bình 24h.

**Kết quả sau xử lý:**
* Kích thước dữ liệu sạch: `(420768, 55)` (Đã thêm nhiều đặc trưng mới).

### 1.2. Phân tích khám phá (EDA)
* **Phân bố nhãn lớp (AQI Class):** Dữ liệu cho thấy sự mất cân bằng nhẹ, với các lớp "Unhealthy" (Không tốt cho sức khỏe) chiếm tỷ trọng lớn, phản ánh tình trạng ô nhiễm tại Bắc Kinh.
* **Tỷ lệ thiếu dữ liệu:** Các cột Lag (đặc biệt là `CO_lag24`) có tỷ lệ thiếu cao nhất do việc dịch chuyển thời gian tạo ra các giá trị NaN ở đầu chuỗi.

*(Chèn hình ảnh biểu đồ phân bố nhãn lớp - Bar chart từ Q1 vào đây)*

---

## PHẦN 2: MÔ HÌNH HỒI QUY CƠ SỞ (QUESTION 2 - REGRESSION BASELINE)

### 2.1. Phương pháp
* Sử dụng mô hình Hồi quy (Linear Regression) để dự báo giá trị `PM2.5` tại thời điểm `t+1`.
* **Đặc trưng đầu vào:** Sử dụng các biến trễ (Lag features) đã tạo ở Q1 làm đầu vào chính.
* **Chia tập dữ liệu:**
    * Train set: 2013 - 2016.
    * Test set: Từ 01/01/2017 trở đi.

### 2.2. Kết quả mô hình
Mô hình Hồi quy cho kết quả rất khả quan, bám sát xu hướng thực tế của dữ liệu.

**Bảng chỉ số đánh giá (Metrics):**

| Chỉ số | Giá trị | Ý nghĩa |
| :--- | :--- | :--- |
| **RMSE** | **25.32** | Sai số trung bình khoảng 25 đơn vị PM2.5. |
| **MAE** | **12.32** | Sai số tuyệt đối trung bình rất thấp. |
| **R² Score** | **0.949** | Mô hình giải thích được ~95% biến thiên của dữ liệu. |

### 2.3. Trực quan hóa dự báo
Đường dự báo (màu cam) bám rất sát đường thực tế (màu xanh), bắt được cả các đỉnh nhọn (khi ô nhiễm tăng cao đột biến) và các đoạn giảm sâu.

*(Chèn hình ảnh biểu đồ Regression: Actual vs Predicted từ Q2 vào đây)*

---

## PHẦN 3: DỰ BÁO CHUỖI THỜI GIAN VỚI ARIMA (QUESTION 3)

### 3.1. Kiểm tra tính dừng (Stationarity) & Tham số
* **Tính dừng:** Kiểm tra bằng Rolling Statistics và ADF Test. Chuỗi dữ liệu gốc có tính mùa vụ (Seasonality) rõ rệt theo giờ trong ngày (cao vào ban đêm, thấp vào ban ngày).
* **Chọn tham số (p, d, q):**
    * Dựa vào biểu đồ tự tương quan (ACF) và tự tương quan riêng phần (PACF).
    * Sử dụng Grid Search để tìm bộ tham số tối ưu dựa trên tiêu chuẩn AIC thấp nhất.

*(Chèn hình ảnh biểu đồ ACF/PACF từ Q3 vào đây)*

### 3.2. Kết quả mô hình ARIMA
* **Cấu hình tốt nhất:** `ARIMA(1, 0, 3)`.
* **Kết quả dự báo:**
    * Mô hình ARIMA có xu hướng dự báo "trung bình hóa", đường dự báo mượt hơn và ít biến động hơn so với thực tế.
    * Nó không bắt được các đỉnh ô nhiễm đột biến tốt như mô hình Hồi quy có sử dụng Lag features.

**Bảng chỉ số đánh giá (Metrics):**

| Chỉ số | Giá trị |
| :--- | :--- |
| **RMSE** | **104.10** |
| **MAE** | **77.69** |

*(Chèn hình ảnh biểu đồ ARIMA Forecast vs Actual từ Q3 vào đây)*

---

## PHẦN 4: KẾT LUẬN & SO SÁNH

### 4.1. So sánh hiệu quả
So sánh trên tập kiểm tra (Test set) năm 2017:

| Mô hình | RMSE (Càng nhỏ càng tốt) | Đánh giá |
| :--- | :--- | :--- |
| **Regression (Baseline)** | **25.32** | **Tốt nhất.** Dự báo rất chính xác nhờ tận dụng trực tiếp các giá trị quá khứ gần nhất (Lag features). |
| **ARIMA** | 104.10 | Kém hơn. Gặp khó khăn với dữ liệu biến động mạnh và nhiễu cao của bụi mịn. |

### 4.2. Kết luận
* Đối với bài toán dự báo chất lượng không khí ngắn hạn (1 giờ tới), phương pháp **Hồi quy dựa trên đặc trưng trễ (Lag-based Regression)** tỏ ra vượt trội hoàn toàn so với mô hình chuỗi thời gian cổ điển ARIMA.
* Lý do là nồng độ bụi PM2.5 phụ thuộc rất mạnh vào nồng độ của giờ trước đó (tự tương quan cực mạnh ở lag 1), điều mà mô hình hồi quy khai thác trực tiếp rất hiệu quả.
* **Hướng phát triển:** Có thể thử nghiệm thêm các mô hình phi tuyến tính như Random Forest, XGBoost hoặc LSTM (Deep Learning) để cải thiện thêm độ chính xác.

---
*Hết báo cáo.*