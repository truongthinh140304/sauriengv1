# ⚡ HƯỚNG DẪN KHỞI ĐỘNG NHANH

## 🎯 Mục tiêu

Chạy được hệ thống hoàn chỉnh trong **30 phút**!

---

## 📋 Checklist chuẩn bị

- [ ] Python 3.8+ đã cài đặt
- [ ] PostgreSQL đã cài đặt
- [ ] Flutter SDK đã cài đặt
- [ ] Git đã cài đặt

---

## 🚀 Bước 1: Clone Repository (2 phút)

```bash
git clone https://github.com/yourname/durian-pest-detection.git
cd durian-pest-detection
```

---

## 🗄️ Bước 2: Setup Database (5 phút)

### Windows

```bash
# Mở psql
psql -U postgres

# Trong psql
CREATE DATABASE durian_pest_db;
CREATE USER durian_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE durian_pest_db TO durian_user;
\q
```

### Linux/Mac

```bash
# Tạo database
sudo -u postgres createdb durian_pest_db

# Tạo user (tùy chọn)
sudo -u postgres createuser -P durian_user
```

---

## 🔧 Bước 3: Setup Backend (10 phút)

```bash
# Di chuyển vào thư mục backend
cd backend

# Tạo virtual environment
python -m venv venv

# Activate venv
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Cài đặt dependencies
pip install -r requirements.txt

# Tạo file .env
# Windows:
copy .env.example .env
# Linux/Mac:
cp .env.example .env

# Chỉnh sửa .env (dùng notepad/nano/vim)
# DATABASE_URL=postgresql://durian_user:your_password@localhost:5432/durian_pest_db
# SECRET_KEY=your-super-secret-key-change-this

# Initialize database
python init_db.py

# Run server
python main.py
```

**Backend đang chạy tại**: `http://localhost:8000`

**Kiểm tra**: Mở `http://localhost:8000/api/docs`

**Login mặc định**:
- Username: `admin`
- Password: `admin123`

---

## 📱 Bước 4: Setup Mobile App (10 phút)

Mở terminal/cmd mới (giữ backend đang chạy):

```bash
# Di chuyển vào thư mục mobile
cd mobile

# Cài đặt dependencies
flutter pub get

# Generate code
flutter pub run build_runner build --delete-conflicting-outputs

# Kiểm tra devices
flutter devices

# Run app
flutter run
```

### Cấu hình API URL

**Trước khi run, chỉnh sửa**: `mobile/lib/core/constants/api_constants.dart`

```dart
// Android Emulator
static const String baseUrl = 'http://10.0.2.2:8000';

// iOS Simulator
static const String baseUrl = 'http://localhost:8000';

// Physical Device (thay YOUR_IP bằng IP máy tính)
static const String baseUrl = 'http://YOUR_IP:8000';
```

**Lấy IP máy tính**:
- Windows: `ipconfig` → tìm IPv4 Address
- Linux/Mac: `ifconfig` hoặc `ip addr`

---

## 🧪 Bước 5: Test hệ thống (3 phút)

### Test Backend

```bash
# Trong terminal khác
curl http://localhost:8000/api/health

# Login
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "admin123"}'
```

### Test Mobile App

1. Mở app
2. Login với `admin` / `admin123`
3. Thử chụp ảnh hoặc upload ảnh
4. Xem kết quả phát hiện

---

## 🎨 Bước 6: Thêm dữ liệu mẫu (tùy chọn)

### Tạo ảnh mẫu cho ML

```bash
# Quay lại thư mục gốc
cd ..

# Tạo cấu trúc dữ liệu
python xu_ly_du_lieu.py

# Huấn luyện mô hình (nếu chưa có)
python huan_luyen.py
# Chọn tùy chọn 2 (MobileNetV2)
```

---

## 🐛 Troubleshooting

### ❌ Backend không chạy

**Lỗi**: `ModuleNotFoundError`
```bash
pip install -r requirements.txt
```

**Lỗi**: Database connection
```bash
# Kiểm tra PostgreSQL đang chạy
# Windows: Services → PostgreSQL
# Linux: sudo systemctl status postgresql
```

### ❌ Mobile app không kết nối được API

**Kiểm tra**:
1. Backend đang chạy (`http://localhost:8000/api/health`)
2. API URL đúng trong `api_constants.dart`
3. Tắt VPN/Proxy
4. Firewall cho phép port 8000

**Android Emulator**:
```dart
static const String baseUrl = 'http://10.0.2.2:8000';
```

**iOS Simulator**:
```dart
static const String baseUrl = 'http://localhost:8000';
```

**Physical Device**:
```dart
static const String baseUrl = 'http://192.168.1.XXX:8000';
```

### ❌ Flutter build errors

```bash
flutter clean
flutter pub get
flutter pub run build_runner build --delete-conflicting-outputs
```

---

## 📱 Test trên Physical Device

### Android

1. Bật USB Debugging
2. Kết nối điện thoại
3. Chạy `flutter devices`
4. Đảm bảo điện thoại và máy tính cùng WiFi
5. Sử dụng IP máy tính trong `api_constants.dart`

### iOS

1. Kết nối iPhone
2. Trust máy tính
3. Chạy `flutter devices`
4. Chạy `flutter run -d <device-id>`

---

## 🎉 Hoàn thành!

Bạn đã có:
- ✅ Backend API chạy tại `http://localhost:8000`
- ✅ Mobile app chạy trên emulator/simulator/device
- ✅ Database PostgreSQL
- ✅ Authentication hoạt động
- ✅ Có thể upload ảnh và detect

---

## 📖 Bước tiếp theo

1. **Đọc documentation**: [README.md](README.md)
2. **Tìm hiểu CNN**: [TIM_HIEU_CNN.md](TIM_HIEU_CNN.md)
3. **Hướng dẫn chi tiết**: [HUONG_DAN_SU_DUNG.md](HUONG_DAN_SU_DUNG.md)
4. **Deploy**: [DEPLOYMENT.md](DEPLOYMENT.md)

---

## 🆘 Cần giúp đỡ?

- 📧 Email: support@example.com
- 🐛 Issues: https://github.com/yourname/durian-pest-detection/issues
- 💬 Discussions: https://github.com/yourname/durian-pest-detection/discussions

---

**Chúc bạn thành công!** 🎊

