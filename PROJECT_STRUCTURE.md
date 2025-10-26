# 📁 CẤU TRÚC DỰ ÁN

## 🗂️ Tổ chức thư mục

```
durian-pest-detection/
│
├── 📁 backend/                 # FastAPI Backend
│   ├── main.py                # API entry point
│   ├── config.py              # Configuration
│   ├── database.py            # Database connection
│   ├── models.py              # SQLAlchemy models
│   ├── schemas.py             # Pydantic schemas
│   ├── auth.py                # JWT authentication
│   ├── crud.py                # CRUD operations
│   ├── ml_model.py            # ML model service
│   ├── init_db.py             # Database initialization
│   ├── requirements.txt       # Backend dependencies
│   └── README.md              # Backend docs
│
├── 📁 mobile/                  # Flutter Mobile App
│   ├── lib/
│   │   ├── main.dart         # App entry point
│   │   ├── core/             # Core utilities
│   │   │   ├── constants/
│   │   │   ├── router/
│   │   │   └── theme/
│   │   ├── data/             # Data layer
│   │   │   ├── models/
│   │   │   ├── services/
│   │   │   └── providers/
│   │   └── features/         # Feature modules
│   │       ├── auth/
│   │       ├── home/
│   │       ├── detection/
│   │       ├── history/
│   │       ├── farm/
│   │       └── profile/
│   ├── pubspec.yaml          # Flutter dependencies
│   └── README.md             # Mobile docs
│
├── 📁 mo_hinh/                 # Trained ML Models
│   ├── best_model_mobilenetv2.h5
│   ├── best_model_resnet50.h5
│   └── best_model_efficientnetb0.h5
│
├── 📁 du_lieu/                 # Training Data
│   ├── huan_luyen/           # Training images
│   │   ├── sau_duc_trai/
│   │   ├── sau_don_la/
│   │   ├── trich_cay/
│   │   ├── bo_xanh/
│   │   ├── sau_cuon_la/
│   │   └── khoe_manh/
│   └── kiem_tra/             # Test images
│       └── (same structure)
│
├── 📁 ket_qua/                 # Training Results
│   ├── plots/                # Charts & graphs
│   └── reports/              # Evaluation reports
│
├── 🐍 ML & Training Scripts    # Python scripts gốc
│   ├── cau_hinh.py           # ML configuration
│   ├── mo_hinh_cnn.py        # CNN model definitions
│   ├── xu_ly_du_lieu.py      # Data processing
│   ├── huan_luyen.py         # Training script
│   ├── danh_gia.py           # Evaluation script
│   ├── du_doan.py            # Prediction script
│   ├── app.py                # Streamlit web app
│   └── khoi_dong_nhanh.py    # Quick start menu
│
├── 📄 Documentation
│   ├── README.md             # Main readme
│   ├── TIM_HIEU_CNN.md      # CNN explanation
│   ├── HUONG_DAN_SU_DUNG.md # User guide
│   ├── QUICK_START_GUIDE.md # Quick start
│   ├── PROJECT_SUMMARY.md    # Project summary
│   ├── PROJECT_STRUCTURE.md  # This file
│   └── DEPLOYMENT.md         # Deployment guide
│
├── 📦 Dependencies
│   └── requirements.txt      # ML dependencies
│
└── 📜 LICENSE

```

---

## 🎯 Mục đích từng thành phần

### 📱 **Backend (`backend/`)**
**Mục đích**: RESTful API cho mobile app

**Chức năng**:
- Authentication (JWT)
- File upload & ML prediction
- Database CRUD operations
- Statistics & Analytics
- Pest information API

**Dependencies**: FastAPI, PostgreSQL, SQLAlchemy, TensorFlow

**Chạy**: 
```bash
cd backend
python main.py
```

---

### 📱 **Mobile (`mobile/`)**
**Mục đích**: Cross-platform mobile app (Android/iOS)

**Chức năng**:
- Camera & Image upload
- Real-time detection
- History management
- Farm management
- Statistics & Charts

**Dependencies**: Flutter, Riverpod, Dio, Camera

**Chạy**: 
```bash
cd mobile
flutter run
```

---

### 🤖 **ML Scripts (Root directory)**
**Mục đích**: Training & development ML models

**Scripts chính**:

#### 1. `cau_hinh.py`
- Configuration cho ML
- Định nghĩa 6 loại sâu hại
- Thông tin chi tiết (tên khoa học, mô tả, thuốc)
- Tham số training

#### 2. `mo_hinh_cnn.py`
- Định nghĩa 3 CNN models:
  - MobileNetV2 (nhẹ, nhanh)
  - ResNet50 (cân bằng)
  - EfficientNetB0 (tốt nhất)
- Transfer Learning
- Custom layers

#### 3. `xu_ly_du_lieu.py`
- Load & preprocess images
- Data augmentation
- Train/test split
- Tạo ImageDataGenerator

#### 4. `huan_luyen.py` 🎓
- Training pipeline
- Early stopping
- Learning rate scheduling
- Model checkpointing
- Save best model

**Chạy**: `python huan_luyen.py`

#### 5. `danh_gia.py` 📊
- Evaluate model performance
- Confusion matrix
- Classification report
- ROC curves
- Generate reports

**Chạy**: `python danh_gia.py`

#### 6. `du_doan.py` 🔮
- Predict single image
- CLI interface
- Show probabilities

**Chạy**: `python du_doan.py path/to/image.jpg`

#### 7. `app.py` 🌐
- Streamlit web app
- Interactive demo
- Upload & predict
- Show pest info

**Chạy**: `streamlit run app.py`

#### 8. `khoi_dong_nhanh.py` ⚡
- Quick start menu
- All-in-one interface
- Choose what to run

**Chạy**: `python khoi_dong_nhanh.py`

---

### 📁 **Data Directories**

#### `mo_hinh/`
- Trained models (.h5 files)
- Best models from training
- Used by backend API

#### `du_lieu/`
- Training images
- Test images
- Organized by pest type

#### `ket_qua/`
- Training plots
- Evaluation reports
- Confusion matrices

---

## 🔄 Workflow

### 🎓 **Training Workflow**:
```
1. Chuẩn bị dữ liệu: xu_ly_du_lieu.py
2. Huấn luyện model: huan_luyen.py
3. Đánh giá: danh_gia.py
4. Test: du_doan.py hoặc app.py
```

### 🚀 **Production Workflow**:
```
1. Backend API: backend/main.py
2. Mobile App: mobile/
3. Model file: mo_hinh/*.h5
```

### 🧪 **Development Workflow**:
```
1. Quick start: khoi_dong_nhanh.py
2. Web demo: app.py
3. CLI prediction: du_doan.py
```

---

## 📊 Dependencies

### 🐍 **Python ML** (`requirements.txt` root)
```
tensorflow
keras
numpy
pandas
opencv-python
pillow
scikit-learn
matplotlib
seaborn
streamlit
```

### 🌐 **Backend** (`backend/requirements.txt`)
```
fastapi
uvicorn
sqlalchemy
psycopg2-binary
python-jose[cryptography]
passlib[bcrypt]
python-multipart
tensorflow
pillow
```

### 📱 **Mobile** (`mobile/pubspec.yaml`)
```yaml
flutter_riverpod
go_router
dio
retrofit
camera
image_picker
fl_chart
```

---

## 🎯 Khi nào dùng gì?

### **Muốn train model mới?**
→ `python huan_luyen.py`

### **Muốn test model nhanh?**
→ `streamlit run app.py`

### **Muốn deploy production?**
→ `backend/` + `mobile/`

### **Muốn đánh giá model?**
→ `python danh_gia.py`

### **Muốn predict 1 ảnh?**
→ `python du_doan.py image.jpg`

### **Không biết bắt đầu từ đâu?**
→ `python khoi_dong_nhanh.py`

---

## 🔧 File nào không động vào?

### ✅ **Backend có sẵn đầy đủ**
Tất cả file backend đã ở đúng chỗ trong `backend/`

### ✅ **Mobile có sẵn đầy đủ**
Tất cả file mobile đã ở đúng chỗ trong `mobile/`

### ✅ **ML scripts ở root**
Các file Python ML ở root để dễ chạy training

---

## 📧 Cần sửa gì?

### Thay đổi API URL (Mobile):
```dart
// mobile/lib/core/constants/api_constants.dart
static const String baseUrl = 'http://YOUR_IP:8000';
```

### Thay đổi Database (Backend):
```python
# backend/.env
DATABASE_URL=postgresql://user:pass@localhost:5432/dbname
```

### Thay đổi số classes (ML):
```python
# cau_hinh.py
LOAI_SAU_HAI = [...] # Thêm/bớt loại sâu hại
```

---

**Cấu trúc đã tối ưu và rõ ràng!** 🎉

