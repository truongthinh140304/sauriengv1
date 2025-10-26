# 🌿 ỨNG DỤNG PHÂN LOẠI SÂU HẠI TRÊN CÂY SẦU RIÊNG

## 📋 Mục lục
1. [Giới thiệu](#giới-thiệu)
2. [Các loại sâu hại](#các-loại-sâu-hại)
3. [Công nghệ CNN](#công-nghệ-cnn)
4. [Cài đặt](#cài-đặt)
5. [Cấu trúc dự án](#cấu-trúc-dự-án)
6. [Hướng dẫn sử dụng](#hướng-dẫn-sử-dụng)
7. [Kết quả](#kết-quả)
8. [Đóng góp](#đóng-góp)

---

## 🎯 Giới thiệu

Ứng dụng **Phân loại sâu hại trên cây sầu riêng** là một hệ thống trí tuệ nhân tạo (AI) sử dụng công nghệ học sâu (Deep Learning) với mô hình Convolutional Neural Network (CNN) để tự động nhận diện và phân loại các loại sâu hại trên cây sầu riêng.

### ✨ Tính năng chính

- ✅ **Phân loại tự động**: Nhận diện 6 loại sâu hại/tình trạng khác nhau
- ✅ **Độ chính xác cao**: Sử dụng mô hình CNN hiện đại với Transfer Learning
- ✅ **Giao diện thân thiện**: Giao diện web đơn giản, dễ sử dụng
- ✅ **Tư vấn thuốc trừ sâu**: Đề xuất thuốc và biện pháp phòng trừ phù hợp
- ✅ **Phân tích chi tiết**: Hiển thị xác suất và thông tin chi tiết về sâu hại
- ✅ **Báo cáo đánh giá**: Tạo báo cáo chi tiết về hiệu suất mô hình

---

## 🐛 Các loại sâu hại

Hệ thống có thể nhận diện 6 loại sâu hại/tình trạng:

### 1. Sâu đục trái
- **Tên khoa học**: *Phytophthora palmivora*
- **Mô tả**: Gây hại nghiêm trọng làm trái bị thối và rụng non
- **Dấu hiệu**: Trái có lỗ đen nhỏ, mủ chảy ra, thịt trái bị nâu đen
- **Mức độ**: Cao ⚠️

### 2. Sâu đốn lá
- **Tên khoa học**: *Helopeltis spp.*
- **Mô tả**: Bọ đốt cành và trái, gây hại lá, cành non và trái non
- **Dấu hiệu**: Lá có đốm nâu, cháy rìa, lá bị khô và rụng
- **Mức độ**: Trung bình ⚠️

### 3. Trĩch cây (Nhện đỏ)
- **Tên khoa học**: *Tetranychus spp.*
- **Mô tả**: Nhện đỏ hút nhựa lá, gây ra đốm vàng và khô lá
- **Dấu hiệu**: Lá có đốm vàng nhỏ, lá bị khô, có mạng nhện mỏng
- **Mức độ**: Trung bình ⚠️

### 4. Bọ xanh
- **Tên khoa học**: *Rhynchocoris spp.*
- **Mô tả**: Bọ xít hút nhựa cây, gây héo lá và chậm phát triển
- **Dấu hiệu**: Lá bị biến dạng, vàng úa, cây sinh trưởng kém
- **Mức độ**: Trung bình ⚠️

### 5. Sâu cuốn lá
- **Tên khoa học**: *Orthaga exvinacea*
- **Mô tả**: Sâu cuốn lá sầu riêng, ăn lá non và làm lá cuốn lại
- **Dấu hiệu**: Lá bị cuộn lại, bên trong có sâu, lá bị thủng
- **Mức độ**: Cao ⚠️

### 6. Khỏe mạnh
- **Mô tả**: Lá sầu riêng khỏe mạnh, không bị sâu bệnh
- **Dấu hiệu**: Lá xanh tươi, không có vết bệnh
- **Mức độ**: Không ✅

---

## 🧠 Công nghệ CNN (Convolutional Neural Network)

### CNN là gì?

**Convolutional Neural Network (CNN)** hay Mạng nơ-ron tích chập là một loại mạng nơ-ron nhân tạo đặc biệt hiệu quả trong việc xử lý dữ liệu hình ảnh.

### Kiến trúc CNN

CNN bao gồm các thành phần chính:

1. **Convolutional Layer (Lớp tích chập)**
   - Trích xuất đặc trưng từ ảnh
   - Sử dụng các bộ lọc (filters) để phát hiện cạnh, hoa văn, kết cấu

2. **Pooling Layer (Lớp gộp)**
   - Giảm kích thước dữ liệu
   - Giữ lại thông tin quan trọng nhất
   - Phổ biến: MaxPooling

3. **Fully Connected Layer (Lớp kết nối đầy đủ)**
   - Kết nối tất cả các nơ-ron
   - Thực hiện phân loại cuối cùng

4. **Activation Function (Hàm kích hoạt)**
   - ReLU: Tạo tính phi tuyến
   - Softmax: Chuyển đổi thành xác suất

### Transfer Learning

Dự án sử dụng **Transfer Learning** với các mô hình pre-trained:

- **MobileNetV2**: Nhẹ, nhanh, phù hợp cho ứng dụng mobile
- **ResNet50**: Mạnh mẽ với skip connections
- **EfficientNetB0**: Cân bằng giữa độ chính xác và tốc độ

### Quy trình huấn luyện

```
Ảnh đầu vào → Preprocessing → Data Augmentation → CNN Model → Dự đoán
     ↓              ↓                ↓                ↓            ↓
  224x224       Chuẩn hóa       Tăng cường         Feature      Softmax
                  [0,1]          dữ liệu         Extraction   (6 classes)
```

---

## 💻 Cài đặt

### Yêu cầu hệ thống

- Python 3.8 trở lên
- RAM: Tối thiểu 8GB (khuyến nghị 16GB)
- GPU: Không bắt buộc nhưng khuyến nghị để huấn luyện nhanh hơn

### Các bước cài đặt

1. **Clone repository**
```bash
git clone https://github.com/yourusername/durian-pest-classification.git
cd durian-pest-classification
```

2. **Tạo môi trường ảo (khuyến nghị)**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

3. **Cài đặt thư viện**
```bash
pip install -r requirements.txt
```

4. **Chuẩn bị dữ liệu**

Tạo cấu trúc thư mục:
```
du_lieu/
├── huan_luyen/
│   ├── sau_duc_trai/
│   ├── sau_don_la/
│   ├── trich_cay/
│   ├── bo_xanh/
│   ├── sau_cuon_la/
│   └── khoe_manh/
└── kiem_tra/
    ├── sau_duc_trai/
    ├── sau_don_la/
    ├── trich_cay/
    ├── bo_xanh/
    ├── sau_cuon_la/
    └── khoe_manh/
```

Chạy script tạo cấu trúc tự động:
```bash
python xu_ly_du_lieu.py
```

---

## 📁 Cấu trúc dự án

```
durian-pest-classification/
├── cau_hinh.py              # File cấu hình tổng thể
├── mo_hinh_cnn.py           # Định nghĩa mô hình CNN
├── xu_ly_du_lieu.py         # Xử lý và quản lý dữ liệu
├── huan_luyen.py            # Script huấn luyện mô hình
├── danh_gia.py              # Đánh giá mô hình
├── app.py                   # Ứng dụng web Streamlit
├── requirements.txt         # Danh sách thư viện
├── README.md                # Tài liệu hướng dẫn
│
├── du_lieu/                 # Thư mục dữ liệu
│   ├── huan_luyen/          # Dữ liệu huấn luyện
│   └── kiem_tra/            # Dữ liệu kiểm tra
│
├── mo_hinh/                 # Thư mục lưu mô hình
│   └── mo_hinh_*.h5         # File mô hình đã huấn luyện
│
└── ket_qua/                 # Thư mục kết quả
    ├── bieu_do_*.png        # Biểu đồ phân tích
    └── bao_cao_*.txt        # Báo cáo đánh giá
```

---

## 📖 Hướng dẫn sử dụng

### 1. Chuẩn bị dữ liệu

```bash
# Tạo cấu trúc thư mục và ảnh mẫu
python xu_ly_du_lieu.py
```

**Lưu ý**: Thay thế ảnh mẫu bằng ảnh thật của bạn trong các thư mục tương ứng.

### 2. Huấn luyện mô hình

```bash
python huan_luyen.py
```

Chọn loại mô hình khi được hỏi:
- 1: Mô hình CNN cơ bản
- 2: Transfer Learning với MobileNetV2 (Khuyến nghị)
- 3: Transfer Learning với ResNet50
- 4: Transfer Learning với EfficientNetB0

Mô hình sẽ được lưu trong thư mục `mo_hinh/`

### 3. Đánh giá mô hình

```bash
python danh_gia.py
```

Kết quả đánh giá:
- Ma trận nhầm lẫn (Confusion Matrix)
- Các chỉ số: Accuracy, Precision, Recall, F1-Score
- Biểu đồ phân tích chi tiết

### 4. Chạy ứng dụng web

```bash
streamlit run app.py
```

Ứng dụng sẽ mở tại: `http://localhost:8501`

### 5. Sử dụng ứng dụng

1. Truy cập ứng dụng web
2. Chọn ảnh lá sầu riêng từ máy tính
3. Nhấn nút "Phân tích ảnh"
4. Xem kết quả và hướng dẫn xử lý

---

## 📊 Kết quả

### Hiệu suất mô hình (Dự kiến)

| Chỉ số | Giá trị |
|--------|---------|
| Accuracy | 90-95% |
| Precision | 88-93% |
| Recall | 87-92% |
| F1-Score | 88-93% |

### Ví dụ kết quả dự đoán

```
Input: anh_la_sau_rieng.jpg
Output:
  - Loại sâu hại: Sâu đục trái
  - Độ tin cậy: 94.5%
  - Thuốc khuyến nghị: Imidacloprid 25% WP
```

### Biểu đồ

- Quá trình huấn luyện (Loss, Accuracy)
- Ma trận nhầm lẫn
- Phân bố dữ liệu
- Các chỉ số đánh giá theo từng lớp

---

## 🛠️ Cấu hình nâng cao

### Thay đổi tham số huấn luyện

Chỉnh sửa file `cau_hinh.py`:

```python
# Kích thước ảnh
KICH_THUOC_ANH = (224, 224)

# Tham số huấn luyện
SO_BATCH = 32
SO_EPOCH = 50
TY_LE_HOC = 0.001
TY_LE_DROPOUT = 0.5
```

### Thêm loại sâu hại mới

1. Thêm tên vào `LOAI_SAU_HAI` trong `cau_hinh.py`
2. Thêm mô tả vào `MO_TA_SAU_HAI`
3. Thêm thuốc trừ sâu vào `THUOC_TRU_SAU`
4. Tạo thư mục tương ứng trong `du_lieu/`
5. Thêm ảnh và huấn luyện lại mô hình

---

## 🤝 Đóng góp

Chúng tôi hoan nghênh mọi đóng góp! 

### Cách đóng góp

1. Fork repository
2. Tạo branch mới (`git checkout -b feature/TinhNangMoi`)
3. Commit thay đổi (`git commit -m 'Thêm tính năng mới'`)
4. Push lên branch (`git push origin feature/TinhNangMoi`)
5. Tạo Pull Request

### Báo lỗi

Nếu phát hiện lỗi, vui lòng tạo [Issue](https://github.com/yourusername/durian-pest-classification/issues) mới.

---

## 📝 Giấy phép

Dự án này được phát hành dưới giấy phép MIT. Xem file [LICENSE](LICENSE) để biết thêm chi tiết.

---

## 📧 Liên hệ

- Email: support@example.com
- Website: https://example.com
- Hotline: 0123-456-789

---

## 🙏 Cảm ơn

- TensorFlow team
- Streamlit team
- Cộng đồng Deep Learning Việt Nam

---

## 📚 Tài liệu tham khảo

1. [TensorFlow Documentation](https://www.tensorflow.org/)
2. [Keras Documentation](https://keras.io/)
3. [Streamlit Documentation](https://docs.streamlit.io/)
4. [CNN for Image Classification](https://cs231n.github.io/)

---

**Phát triển với ❤️ bằng AI & Deep Learning**

