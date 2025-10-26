# 📦 Thư mục Backend

Tất cả các file Python backend đã được tổ chức vào thư mục này.

## 🗂️ Cấu trúc File

### **Core ML/AI Files** 🤖
- `cau_hinh.py` - Cấu hình chung cho toàn bộ dự án ML
- `mo_hinh_cnn.py` - Định nghĩa kiến trúc CNN model
- `xu_ly_du_lieu.py` - Xử lý và quản lý dataset
- `huan_luyen.py` - Script huấn luyện model
- `danh_gia.py` - Script đánh giá model
- `du_doan.py` - Script dự đoán đơn lẻ
- `ml_model.py` - Service ML cho API

### **Web Application** 🌐
- `app.py` - Streamlit web application
- `main.py` - FastAPI backend server
- `config.py` - Cấu hình backend API

### **Database & Auth** 🗄️
- `database.py` - Kết nối database
- `models.py` - SQLAlchemy models
- `schemas.py` - Pydantic schemas
- `crud.py` - CRUD operations
- `auth.py` - Authentication logic
- `init_db.py` - Khởi tạo database

### **Dependencies** 📋
- `requirements.txt` - Python dependencies
- `README.md` - Hướng dẫn backend API

---

## 🚀 Cách Chạy

### **1. Huấn luyện Model**
```bash
cd backend
python huan_luyen.py
```

### **2. Đánh giá Model**
```bash
cd backend
python danh_gia.py
```

### **3. Dự đoán Một Ảnh**
```bash
cd backend
python du_doan.py "../path/to/image.jpg"
```

### **4. Chạy Web App (Streamlit)**
```bash
streamlit run backend/app.py
```

### **5. Chạy API Server (FastAPI)**
```bash
cd backend
python main.py
```

---

## 📝 Import Trong Backend

Vì tất cả files đã trong cùng thư mục `backend/`, imports đơn giản:

```python
# Trong các file backend/*.py
import cau_hinh as ch
from mo_hinh_cnn import MoHinhPhanLoaiSauHai
from xu_ly_du_lieu import QuanLyDuLieu
```

---

## 🎯 Chạy Từ Root Directory

Nếu chạy từ root project, thêm prefix `backend/`:

```bash
# Từ D:\AInhandangsauhai\
python backend/huan_luyen.py
python backend/danh_gia.py
streamlit run backend/app.py
```

---

## ✅ Đã Cập Nhật

- ✅ Di chuyển tất cả file Python vào `backend/`
- ✅ Cập nhật imports trong các file
- ✅ Cập nhật `khoi_dong_nhanh.py` để chạy đúng paths
- ✅ Kiểm tra syntax - All pass!

---

## 📌 Lưu Ý

- File `khoi_dong_nhanh.py` vẫn ở root để dễ truy cập
- Tất cả scripts giờ run từ `backend/` folder
- Cấu trúc gọn gàng, dễ maintain hơn!

