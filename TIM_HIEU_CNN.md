# 🧠 TÌM HIỂU VỀ CONVOLUTIONAL NEURAL NETWORK (CNN)

## 📋 Mục lục

1. [Giới thiệu](#1-giới-thiệu)
2. [Lịch sử phát triển](#2-lịch-sử-phát-triển)
3. [Kiến trúc CNN](#3-kiến-trúc-cnn)
4. [Các thành phần chính](#4-các-thành-phần-chính)
5. [Quy trình hoạt động](#5-quy-trình-hoạt-động)
6. [Transfer Learning](#6-transfer-learning)
7. [Ứng dụng trong nông nghiệp](#7-ứng-dụng-trong-nông-nghiệp)
8. [Ví dụ thực tế](#8-ví-dụ-thực-tế)

---

## 1. Giới thiệu

### CNN là gì?

**Convolutional Neural Network (CNN)** hay **Mạng nơ-ron tích chập** là một loại kiến trúc mạng nơ-ron nhân tạo được thiết kế đặc biệt để xử lý dữ liệu có cấu trúc dạng lưới như hình ảnh.

### Tại sao sử dụng CNN?

✅ **Hiệu quả với ảnh**: Tự động học các đặc trưng từ ảnh mà không cần trích xuất thủ công

✅ **Giảm tham số**: Sử dụng trọng số chia sẻ (shared weights) giúp giảm số lượng tham số

✅ **Bất biến tịnh tiến**: Có khả năng nhận diện đối tượng bất kể vị trí trong ảnh

✅ **Phân cấp đặc trưng**: Học từ đặc trưng đơn giản đến phức tạp

### So sánh với Neural Network thông thường

| Đặc điểm | Neural Network | CNN |
|----------|---------------|-----|
| **Input** | Vector 1D | Ma trận 2D/3D (ảnh) |
| **Kết nối** | Fully connected | Locally connected |
| **Tham số** | Rất nhiều | Ít hơn (shared weights) |
| **Xử lý ảnh** | Kém | Xuất sắc |
| **Vị trí đặc trưng** | Phụ thuộc | Bất biến |

---

## 2. Lịch sử phát triển

### Timeline

| Năm | Sự kiện |
|-----|---------|
| **1980** | Fukushima giới thiệu Neocognitron - tiền thân của CNN |
| **1989** | Yann LeCun phát triển LeNet cho nhận dạng chữ viết tay |
| **1998** | LeNet-5 được ứng dụng thực tế cho nhận dạng séc ngân hàng |
| **2012** | AlexNet thắng ImageNet - bước ngoặt của Deep Learning |
| **2014** | VGGNet và GoogleNet ra đời |
| **2015** | ResNet với skip connections |
| **2017** | MobileNet - CNN nhẹ cho mobile |
| **2019** | EfficientNet - tối ưu hiệu suất |

### ImageNet Moment (2012)

AlexNet của Alex Krizhevsky giảm error rate từ 26% xuống 15% - một bước nhảy vọt khiến CNN trở nên phổ biến.

---

## 3. Kiến trúc CNN

### Cấu trúc tổng quan

```
INPUT → [CONV → RELU → POOL] × N → FC → OUTPUT
```

Ví dụ cụ thể:

```
224×224×3 → [CONV 32] → [POOL] → [CONV 64] → [POOL] → 
[CONV 128] → [POOL] → [FC 512] → [FC 256] → [OUTPUT 6]
```

### Minh họa trực quan

```
Ảnh gốc (224×224×3)
        ↓
   Convolution (32 filters 3×3)
        ↓
   Activation (ReLU)
        ↓
   Pooling (MaxPool 2×2)
        ↓
   Convolution (64 filters 3×3)
        ↓
   Activation (ReLU)
        ↓
   Pooling (MaxPool 2×2)
        ↓
     Flatten
        ↓
  Fully Connected (512)
        ↓
     Dropout
        ↓
  Fully Connected (6)
        ↓
     Softmax
        ↓
  Dự đoán (6 lớp)
```

---

## 4. Các thành phần chính

### 4.1. Convolutional Layer (Lớp tích chập)

**Chức năng**: Trích xuất đặc trưng từ ảnh

**Cách hoạt động**:
- Sử dụng các **filter** (kernel) trượt trên ảnh
- Mỗi filter học một đặc trưng cụ thể (cạnh, góc, texture...)
- Tạo ra **feature map**

**Ví dụ**:
```
Filter 3×3:          Ảnh input:
[1  0 -1]           [10 20 30]
[1  0 -1]     *     [15 25 35]    =  Feature Map
[1  0 -1]           [20 30 40]
```

**Tham số quan trọng**:
- **Filter size**: Kích thước filter (thường 3×3, 5×5)
- **Stride**: Bước nhảy (thường là 1)
- **Padding**: Thêm viền (SAME hoặc VALID)
- **Number of filters**: Số lượng filter (32, 64, 128...)

### 4.2. Activation Function (Hàm kích hoạt)

**ReLU (Rectified Linear Unit)**
```
f(x) = max(0, x)
```

**Ưu điểm**:
- Đơn giản, tính toán nhanh
- Giải quyết vanishing gradient
- Tạo tính phi tuyến

**Các hàm khác**:
- **Sigmoid**: f(x) = 1/(1+e^(-x))
- **Tanh**: f(x) = tanh(x)
- **Leaky ReLU**: f(x) = max(0.01x, x)

### 4.3. Pooling Layer (Lớp gộp)

**Chức năng**: Giảm kích thước dữ liệu, giữ thông tin quan trọng

**Max Pooling** (phổ biến nhất):
```
Input 4×4:           Output 2×2:
[1  3  2  4]         
[5  6  7  8]    →    [6  8]
[3  2  1  2]         [7  4]
[5  7  4  3]         
```

**Average Pooling**:
- Lấy giá trị trung bình thay vì max
- Ít được sử dụng hơn

**Tham số**:
- **Pool size**: Thường 2×2
- **Stride**: Thường bằng pool size

### 4.4. Fully Connected Layer (Lớp kết nối đầy đủ)

**Chức năng**: Kết hợp các đặc trưng để phân loại

- Mỗi neuron kết nối với tất cả neuron ở lớp trước
- Thường có 1-3 lớp FC ở cuối mạng
- Lớp cuối cùng có số neuron = số lớp phân loại

### 4.5. Dropout

**Chức năng**: Ngăn chặn overfitting

- Ngẫu nhiên "tắt" một số neuron trong quá trình huấn luyện
- Tỷ lệ dropout thường: 0.3 - 0.5
- Chỉ áp dụng khi training, không khi test

### 4.6. Batch Normalization

**Chức năng**: Chuẩn hóa dữ liệu giữa các lớp

**Ưu điểm**:
- Tăng tốc độ học
- Giảm phụ thuộc vào khởi tạo
- Có tác dụng regularization nhẹ

---

## 5. Quy trình hoạt động

### 5.1. Forward Propagation

**Bước 1: Input**
```python
Ảnh input: 224×224×3 (RGB)
```

**Bước 2: Convolution + Activation**
```python
Conv2D(32 filters, 3×3) + ReLU
→ Output: 222×222×32
```

**Bước 3: Pooling**
```python
MaxPooling2D(2×2)
→ Output: 111×111×32
```

**Bước 4: Lặp lại**
```python
Conv2D(64, 3×3) + ReLU + MaxPooling
→ 54×54×64
```

**Bước 5: Flatten**
```python
Chuyển từ 3D → 1D vector
```

**Bước 6: Fully Connected**
```python
Dense(512) + ReLU + Dropout
Dense(6) + Softmax
```

**Bước 7: Output**
```python
6 giá trị xác suất (tổng = 1)
```

### 5.2. Backward Propagation

**Loss Function**:
```
Categorical Cross-Entropy:
L = -Σ(y_true × log(y_pred))
```

**Optimizer**:
- **Adam**: Adaptive Moment Estimation (phổ biến nhất)
- **SGD**: Stochastic Gradient Descent
- **RMSprop**: Root Mean Square Propagation

**Learning Rate**:
- Thường: 0.001 - 0.0001
- Giảm dần theo thời gian (learning rate decay)

---

## 6. Transfer Learning

### 6.1. Khái niệm

**Transfer Learning** là kỹ thuật sử dụng mô hình đã được huấn luyện trên dataset lớn (như ImageNet) cho bài toán mới.

### 6.2. Ưu điểm

✅ **Tiết kiệm thời gian**: Không cần huấn luyện từ đầu

✅ **Ít dữ liệu hơn**: Hiệu quả với dataset nhỏ

✅ **Hiệu suất cao**: Tận dụng kiến thức đã học

### 6.3. Các mô hình phổ biến

#### MobileNetV2
- **Đặc điểm**: Nhẹ, nhanh
- **Tham số**: ~3.5M
- **Phù hợp**: Mobile, embedded systems
- **Độ chính xác**: Tốt

#### ResNet50
- **Đặc điểm**: Mạnh mẽ với skip connections
- **Tham số**: ~25M
- **Phù hợp**: Độ chính xác cao
- **Độ chính xác**: Rất tốt

#### EfficientNetB0
- **Đặc điểm**: Cân bằng tốt
- **Tham số**: ~5M
- **Phù hợp**: Đa mục đích
- **Độ chính xác**: Xuất sắc

### 6.4. Cách sử dụng

```python
# 1. Load mô hình pre-trained
base_model = MobileNetV2(
    input_shape=(224, 224, 3),
    include_top=False,
    weights='imagenet'
)

# 2. Đóng băng các lớp
base_model.trainable = False

# 3. Thêm các lớp tùy chỉnh
model = Sequential([
    base_model,
    GlobalAveragePooling2D(),
    Dense(512, activation='relu'),
    Dropout(0.5),
    Dense(6, activation='softmax')
])

# 4. Huấn luyện
model.compile(...)
model.fit(...)
```

---

## 7. Ứng dụng trong nông nghiệp

### 7.1. Phát hiện sâu bệnh

✅ **Nhận dạng bệnh lá**: Phân loại các loại bệnh trên lá cây

✅ **Phát hiện sâu hại**: Nhận diện các loại sâu hại

✅ **Đánh giá mức độ**: Xác định mức độ nghiêm trọng

### 7.2. Đánh giá chất lượng nông sản

✅ **Phân loại trái cây**: Theo kích thước, màu sắc, chất lượng

✅ **Phát hiện khuyết điểm**: Vết thương, hư hỏng

### 7.3. Giám sát cây trồng

✅ **Theo dõi sinh trưởng**: Phân tích sức khỏe cây

✅ **Dự đoán năng suất**: Ước tính sản lượng

### 7.4. Ứng dụng với sầu riêng

**Dự án hiện tại** sử dụng CNN để:

1. **Phân loại 6 loại sâu hại**: 
   - Sâu đục trái, sâu đốn lá, trĩch cây
   - Bọ xanh, sâu cuốn lá, lá khỏe mạnh

2. **Đưa ra khuyến nghị**:
   - Thuốc trừ sâu phù hợp
   - Liều lượng và cách sử dụng
   - Biện pháp phòng trừ

3. **Hỗ trợ nông dân**:
   - Giao diện đơn giản, dễ dùng
   - Kết quả nhanh chóng
   - Thông tin chi tiết

---

## 8. Ví dụ thực tế

### 8.1. Quy trình phân loại sâu hại sầu riêng

```
Bước 1: Chụp ảnh lá sầu riêng
         ↓
Bước 2: Resize về 224×224
         ↓
Bước 3: Chuẩn hóa [0, 1]
         ↓
Bước 4: Đưa qua CNN
         ├─ Conv2D(32) + ReLU + MaxPool
         ├─ Conv2D(64) + ReLU + MaxPool
         ├─ Conv2D(128) + ReLU + MaxPool
         ├─ Flatten
         ├─ Dense(512) + Dropout
         └─ Dense(6) + Softmax
         ↓
Bước 5: Dự đoán
         [sau_duc_trai: 94.5%]
         [sau_don_la: 3.2%]
         [trich_cay: 1.1%]
         [...]
         ↓
Bước 6: Hiển thị kết quả
         - Loại sâu hại: Sâu đục trái
         - Độ tin cậy: 94.5%
         - Thuốc: Imidacloprid 25% WP
```

### 8.2. Data Augmentation (Tăng cường dữ liệu)

Để tăng số lượng và đa dạng dữ liệu:

```python
ImageDataGenerator(
    rotation_range=30,      # Xoay ±30°
    width_shift_range=0.2,  # Dịch ngang 20%
    height_shift_range=0.2, # Dịch dọc 20%
    shear_range=0.2,        # Biến dạng 20%
    zoom_range=0.2,         # Zoom 20%
    horizontal_flip=True,   # Lật ngang
    vertical_flip=True,     # Lật dọc
    brightness_range=[0.8, 1.2]  # Độ sáng
)
```

### 8.3. Callbacks trong huấn luyện

```python
# 1. Lưu mô hình tốt nhất
ModelCheckpoint(
    'model_best.h5',
    monitor='val_accuracy',
    save_best_only=True
)

# 2. Dừng sớm nếu không cải thiện
EarlyStopping(
    monitor='val_loss',
    patience=10,
    restore_best_weights=True
)

# 3. Giảm learning rate
ReduceLROnPlateau(
    monitor='val_loss',
    factor=0.5,
    patience=5
)
```

---

## 📊 Các chỉ số đánh giá

### Accuracy (Độ chính xác)
```
Accuracy = (TP + TN) / (TP + TN + FP + FN)
```

### Precision (Độ chính xác dương)
```
Precision = TP / (TP + FP)
```

### Recall (Độ nhạy)
```
Recall = TP / (TP + FN)
```

### F1-Score
```
F1 = 2 × (Precision × Recall) / (Precision + Recall)
```

**Trong đó**:
- TP (True Positive): Dự đoán đúng dương
- TN (True Negative): Dự đoán đúng âm
- FP (False Positive): Dự đoán sai dương
- FN (False Negative): Dự đoán sai âm

---

## 🎓 Kết luận

### Ưu điểm của CNN

✅ Tự động học đặc trưng từ dữ liệu

✅ Hiệu quả với ảnh và dữ liệu không gian

✅ Bất biến với tịnh tiến, xoay (một phần)

✅ Giảm số lượng tham số so với NN thông thường

### Hạn chế

❌ Cần nhiều dữ liệu để huấn luyện

❌ Tính toán phức tạp (cần GPU)

❌ Khó giải thích (black box)

❌ Nhạy cảm với adversarial attacks

### Transfer Learning giải quyết

✅ Giảm nhu cầu dữ liệu

✅ Tăng tốc độ huấn luyện

✅ Cải thiện hiệu suất với dataset nhỏ

---

## 📚 Tài liệu tham khảo

1. **CS231n - Convolutional Neural Networks for Visual Recognition** (Stanford)
   - https://cs231n.github.io/

2. **Deep Learning Book** - Ian Goodfellow
   - https://www.deeplearningbook.org/

3. **TensorFlow Documentation**
   - https://www.tensorflow.org/tutorials/images/cnn

4. **Keras Documentation**
   - https://keras.io/guides/

5. **Papers**:
   - AlexNet (2012): ImageNet Classification with Deep CNNs
   - VGGNet (2014): Very Deep Convolutional Networks
   - ResNet (2015): Deep Residual Learning
   - MobileNet (2017): Efficient Convolutional Neural Networks

---

**Tài liệu này được tạo để hỗ trợ dự án Phân loại sâu hại sầu riêng** 🌿

