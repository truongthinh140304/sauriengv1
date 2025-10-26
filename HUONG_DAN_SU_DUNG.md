# 📖 HƯỚNG DẪN SỬ DỤNG CHI TIẾT

## 🎯 Mục lục

1. [Cài đặt ban đầu](#1-cài-đặt-ban-đầu)
2. [Chuẩn bị dữ liệu](#2-chuẩn-bị-dữ-liệu)
3. [Huấn luyện mô hình](#3-huấn-luyện-mô-hình)
4. [Đánh giá mô hình](#4-đánh-giá-mô-hình)
5. [Sử dụng ứng dụng web](#5-sử-dụng-ứng-dụng-web)
6. [Dự đoán từ dòng lệnh](#6-dự-đoán-từ-dòng-lệnh)
7. [Xử lý sự cố](#7-xử-lý-sự-cố)

---

## 1. Cài đặt ban đầu

### Bước 1: Kiểm tra Python

Mở Command Prompt (Windows) hoặc Terminal (Linux/Mac) và kiểm tra:

```bash
python --version
```

Yêu cầu: Python 3.8 trở lên. Nếu chưa có, tải tại [python.org](https://www.python.org/)

### Bước 2: Tạo môi trường ảo (khuyến nghị)

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python -m venv venv
source venv/bin/activate
```

Khi thành công, bạn sẽ thấy `(venv)` xuất hiện ở đầu dòng lệnh.

### Bước 3: Cài đặt thư viện

```bash
pip install -r requirements.txt
```

Quá trình này có thể mất 5-10 phút. Hãy kiên nhẫn chờ đợi.

### Bước 4: Kiểm tra cài đặt

```bash
python -c "import tensorflow; print(tensorflow.__version__)"
python -c "import streamlit; print(streamlit.__version__)"
```

Nếu không có lỗi, bạn đã cài đặt thành công!

---

## 2. Chuẩn bị dữ liệu

### Bước 1: Tạo cấu trúc thư mục

Chạy lệnh sau để tự động tạo cấu trúc:

```bash
python xu_ly_du_lieu.py
```

Script này sẽ tạo:
- Thư mục `du_lieu/` với các thư mục con
- Ảnh mẫu để demo (cần thay thế bằng ảnh thật)
- Báo cáo thống kê dữ liệu

### Bước 2: Thu thập ảnh thật

**Yêu cầu ảnh:**
- Định dạng: JPG, JPEG, PNG
- Kích thước: Bất kỳ (sẽ tự động resize về 224x224)
- Chất lượng: Rõ nét, đủ ánh sáng
- Số lượng: Tối thiểu 50-100 ảnh mỗi loại

**Cách chụp ảnh tốt:**
- ✅ Chụp cận cảnh lá
- ✅ Đủ ánh sáng tự nhiên
- ✅ Lá chiếm phần lớn trong khung hình
- ✅ Chụp nhiều góc độ khác nhau
- ❌ Tránh chụp mờ
- ❌ Tránh quá tối hoặc quá sáng
- ❌ Tránh có quá nhiều nền xung quanh

### Bước 3: Sắp xếp ảnh vào thư mục

Sao chép ảnh vào các thư mục tương ứng:

```
du_lieu/
├── huan_luyen/
│   ├── sau_duc_trai/      ← Cho ảnh sâu đục trái (70-80% tổng số)
│   ├── sau_don_la/         ← Cho ảnh sâu đốn lá
│   ├── trich_cay/          ← Cho ảnh trĩch cây
│   ├── bo_xanh/            ← Cho ảnh bọ xanh
│   ├── sau_cuon_la/        ← Cho ảnh sâu cuốn lá
│   └── khoe_manh/          ← Cho ảnh lá khỏe mạnh
└── kiem_tra/
    ├── sau_duc_trai/       ← Cho ảnh sâu đục trái (20-30% tổng số)
    ├── sau_don_la/
    ├── trich_cay/
    ├── bo_xanh/
    ├── sau_cuon_la/
    └── khoe_manh/
```

**Tỷ lệ phân chia:**
- Huấn luyện: 70-80%
- Kiểm tra: 20-30%

### Bước 4: Kiểm tra dữ liệu

```bash
python xu_ly_du_lieu.py
```

Xem báo cáo thống kê để đảm bảo:
- Mỗi loại có đủ ảnh
- Tỷ lệ cân đối giữa các loại
- Tổng số ảnh đủ lớn (>300 ảnh)

---

## 3. Huấn luyện mô hình

### Bước 1: Chạy script huấn luyện

```bash
python huan_luyen.py
```

### Bước 2: Chọn loại mô hình

Hệ thống sẽ hỏi:
```
Chọn loại mô hình:
1. Mô hình CNN cơ bản
2. Transfer Learning với MobileNetV2 (Khuyến nghị)
3. Transfer Learning với ResNet50
4. Transfer Learning với EfficientNetB0

Nhập lựa chọn (1-4) [mặc định: 2]:
```

**Khuyến nghị:**
- Nếu có ít dữ liệu (<500 ảnh): Chọn **2** (MobileNetV2)
- Nếu có nhiều dữ liệu (>1000 ảnh): Chọn **3** (ResNet50) hoặc **4** (EfficientNetB0)
- Nếu muốn thử nghiệm: Chọn **1** (CNN cơ bản)

### Bước 3: Theo dõi quá trình huấn luyện

```
Epoch 1/50
32/32 [==============================] - 45s 1s/step - loss: 1.7918 - accuracy: 0.3125 - val_loss: 1.5236 - val_accuracy: 0.4500
Epoch 2/50
32/32 [==============================] - 42s 1s/step - loss: 1.4521 - accuracy: 0.4688 - val_loss: 1.2347 - val_accuracy: 0.5833
...
```

**Chú ý:**
- `loss` và `val_loss` giảm dần ✅
- `accuracy` và `val_accuracy` tăng dần ✅
- Nếu `val_loss` tăng trong khi `loss` giảm → overfitting ⚠️

### Bước 4: Chờ hoàn thành

Thời gian:
- CNN cơ bản: 1-2 giờ
- Transfer Learning: 30-60 phút
- Phụ thuộc vào số lượng ảnh và cấu hình máy

Khi hoàn thành:
```
✓ HOÀN THÀNH HUẤN LUYỆN
Mô hình đã được lưu: mo_hinh/mo_hinh_transfer_learning_20241025_143052.h5
```

### Bước 5: Xem biểu đồ

Sau khi huấn luyện, biểu đồ sẽ tự động hiển thị và được lưu trong `ket_qua/`

---

## 4. Đánh giá mô hình

### Bước 1: Chạy script đánh giá

```bash
python danh_gia.py
```

### Bước 2: Chọn mô hình

```
Các mô hình có sẵn:
1. mo_hinh_transfer_learning_20241025_143052.h5
2. mo_hinh_co_ban_20241025_120030.h5

Chọn mô hình (1-2): 1
```

### Bước 3: Xem kết quả

Hệ thống sẽ hiển thị:

**1. Các chỉ số tổng thể:**
```
Độ chính xác (Accuracy): 0.9250 (92.50%)
Precision (trung bình): 0.9180 (91.80%)
Recall (trung bình): 0.9100 (91.00%)
F1-Score (trung bình): 0.9140 (91.40%)
```

**2. Báo cáo chi tiết theo từng lớp:**
```
                precision    recall  f1-score   support

   sau_duc_trai     0.9500    0.9500    0.9500        20
    sau_don_la      0.8750    0.8750    0.8750        16
     trich_cay      0.9000    0.9000    0.9000        18
      bo_xanh      0.8500    0.8947    0.8718        19
   sau_cuon_la      0.9500    0.9500    0.9500        20
    khoe_manh      0.9500    0.9048    0.9268        21

      accuracy                         0.9167       114
```

**3. Ma trận nhầm lẫn:**
- Hiển thị biểu đồ màu
- Số lượng và phần trăm dự đoán đúng/sai

**4. Biểu đồ chỉ số:**
- Precision, Recall, F1-Score cho từng lớp

### Bước 4: Phân tích kết quả

**Kết quả tốt:**
- Accuracy > 85% ✅
- Precision, Recall cân bằng ✅
- Ma trận nhầm lẫn có đường chéo chính rõ nét ✅

**Cần cải thiện:**
- Accuracy < 80% ⚠️
- Chênh lệch lớn giữa Precision và Recall ⚠️
- Nhiều nhầm lẫn giữa các lớp ⚠️

**Cách cải thiện:**
- Thu thập thêm dữ liệu
- Tăng số epoch
- Thử mô hình khác
- Data augmentation mạnh hơn

---

## 5. Sử dụng ứng dụng web

### Bước 1: Khởi động ứng dụng

```bash
streamlit run app.py
```

Nếu thành công, bạn sẽ thấy:
```
You can now view your Streamlit app in your browser.

Local URL: http://localhost:8501
Network URL: http://192.168.1.100:8501
```

### Bước 2: Mở trình duyệt

Tự động mở hoặc truy cập: `http://localhost:8501`

### Bước 3: Sử dụng giao diện

**Trang chủ (🏠):**

1. **Tải ảnh lên:**
   - Click "Browse files"
   - Chọn ảnh lá sầu riêng
   - Định dạng: JPG, JPEG, PNG

2. **Xem ảnh đã tải:**
   - Ảnh sẽ hiển thị ngay sau khi chọn

3. **Phân tích:**
   - Click nút "🔍 Phân tích ảnh"
   - Đợi 1-2 giây

4. **Xem kết quả:**
   - **Kết quả:** Loại sâu hại được phát hiện
   - **Độ tin cậy:** % chắc chắn của dự đoán
   - **Phân bố xác suất:** Biểu đồ cho tất cả các loại
   - **Thông tin chi tiết:** Mô tả, dấu hiệu, mức độ nguy hiểm

5. **Xem hướng dẫn xử lý:**
   - Tab **💊 Thuốc trừ sâu**: Danh sách thuốc, liều lượng, cách dùng
   - Tab **🛡️ Biện pháp phòng trừ**: Các biện pháp chung và đặc hiệu

**Thông tin sâu hại (📚):**
- Xem thông tin chi tiết về tất cả 6 loại sâu hại
- Mô tả, dấu hiệu, mức độ nguy hiểm

**Hướng dẫn (📖):**
- Cách sử dụng ứng dụng
- Công nghệ được sử dụng
- Lưu ý quan trọng

### Bước 4: Dừng ứng dụng

Trong terminal, nhấn `Ctrl + C`

---

## 6. Dự đoán từ dòng lệnh

Nếu không muốn dùng web, có thể dự đoán trực tiếp từ terminal:

```bash
python du_doan.py duong/dan/toi/anh.jpg
```

Ví dụ:
```bash
python du_doan.py du_lieu/kiem_tra/sau_duc_trai/anh001.jpg
```

Kết quả sẽ hiển thị trực tiếp trên terminal với:
- Loại sâu hại
- Độ tin cậy
- Phân bố xác suất (dạng bar chart ASCII)
- Thông tin chi tiết
- Thuốc trừ sâu
- Biện pháp phòng trừ

---

## 7. Xử lý sự cố

### Lỗi: "ModuleNotFoundError: No module named 'tensorflow'"

**Nguyên nhân:** Chưa cài đặt thư viện

**Giải pháp:**
```bash
pip install tensorflow
```

### Lỗi: "ResourceExhaustedError: OOM when allocating tensor"

**Nguyên nhân:** Hết bộ nhớ RAM/VRAM

**Giải pháp:**
1. Giảm batch size trong `cau_hinh.py`:
```python
SO_BATCH = 16  # Thay vì 32
```

2. Dùng mô hình nhẹ hơn (MobileNetV2)

### Lỗi: "Không tìm thấy mô hình"

**Nguyên nhân:** Chưa huấn luyện mô hình

**Giải pháp:**
```bash
python huan_luyen.py
```

### Lỗi: "Không có dữ liệu để huấn luyện"

**Nguyên nhân:** Thư mục `du_lieu/` trống

**Giải pháp:**
1. Chạy `python xu_ly_du_lieu.py` để tạo cấu trúc
2. Thêm ảnh thật vào các thư mục

### Ứng dụng web không mở

**Giải pháp:**
1. Kiểm tra xem Streamlit đã cài đặt:
```bash
pip install streamlit
```

2. Thử port khác:
```bash
streamlit run app.py --server.port 8502
```

3. Kiểm tra firewall

### Độ chính xác quá thấp (<60%)

**Nguyên nhân:**
- Dữ liệu quá ít
- Dữ liệu chất lượng kém
- Số epoch quá ít

**Giải pháp:**
1. Thu thập thêm ảnh (>500 ảnh)
2. Kiểm tra chất lượng ảnh
3. Tăng số epoch lên 100
4. Dùng Transfer Learning
5. Kiểm tra data augmentation

### Overfitting (val_loss tăng, loss giảm)

**Giải pháp:**
1. Tăng Dropout:
```python
TY_LE_DROPOUT = 0.6  # Trong cau_hinh.py
```

2. Thêm dữ liệu

3. Tăng cường Data Augmentation

4. Dừng sớm (Early Stopping) đã được bật mặc định

---

## 📞 Hỗ trợ

Nếu gặp vấn đề không giải quyết được:

1. **Đọc lại hướng dẫn** kỹ càng
2. **Kiểm tra lỗi** trong terminal
3. **Tìm kiếm** lỗi trên Google
4. **Liên hệ hỗ trợ:**
   - Email: support@example.com
   - Hotline: 0123-456-789

---

## ✅ Checklist hoàn thành

- [ ] Đã cài đặt Python 3.8+
- [ ] Đã cài đặt tất cả thư viện
- [ ] Đã tạo cấu trúc thư mục
- [ ] Đã thu thập và sắp xếp ảnh
- [ ] Đã huấn luyện mô hình
- [ ] Đã đánh giá mô hình (Accuracy > 85%)
- [ ] Đã test ứng dụng web
- [ ] Đã test dự đoán từ dòng lệnh

Nếu tất cả đã xong ✅, bạn đã hoàn thành dự án! 🎉

---

**Chúc bạn thành công!** 🌿

