# 📱 HƯỚNG DẪN CHẠY APP TRÊN ĐIỆN THOẠI

## 🎯 Mục tiêu
Chạy app phát hiện sâu hại sầu riêng trên điện thoại Android/iPhone của bạn!

---

## 📋 Chuẩn bị

### ✅ Yêu cầu:
- [ ] Flutter SDK đã cài đặt
- [ ] Backend đang chạy (hoặc deploy lên server)
- [ ] Điện thoại Android hoặc iPhone
- [ ] Cáp USB
- [ ] Máy tính và điện thoại cùng WiFi (nếu test local)

---

## 🚀 PHẦN 1: SETUP BACKEND

### Option A: Chạy Backend trên máy tính (Test local)

```bash
# 1. Mở Terminal/CMD
cd backend

# 2. Tạo và kích hoạt virtual environment
# Windows:
python -m venv venv
venv\Scripts\activate

# Mac/Linux:
python3 -m venv venv
source venv/bin/activate

# 3. Cài đặt dependencies
pip install -r requirements.txt

# 4. Setup database
python init_db.py

# 5. Chạy server
python main.py
```

**Lưu ý**: Khi thấy `(venv)` ở đầu dòng lệnh → Virtual environment đã active! ✅

**Lấy IP máy tính của bạn**:

**Windows**:
```bash
ipconfig
```
→ Tìm `IPv4 Address` (VD: `192.168.1.100`)

**Mac/Linux**:
```bash
ifconfig
# hoặc
ip addr show
```
→ Tìm IP dạng `192.168.x.x`

**Lưu lại IP này, bạn sẽ cần dùng!** ✍️

---

### Option B: Deploy Backend lên Server (Production)

Nếu bạn đã deploy backend lên Heroku/AWS/DigitalOcean, lấy URL:
- VD: `https://your-api.herokuapp.com`
- VD: `http://your-server-ip:8000`

---

## 📱 PHẦN 2: SETUP APP

### Bước 1: Cấu hình API URL

**Mở file**: `mobile/lib/core/constants/api_constants.dart`

```dart
class ApiConstants {
  // ========================================
  // THAY ĐỔI URL Ở ĐÂY! 👇
  // ========================================
  
  // Option 1: Backend trên máy tính (cùng WiFi)
  static const String baseUrl = 'http://192.168.1.100:8000'; // THAY IP CỦA BẠN
  
  // Option 2: Backend đã deploy
  // static const String baseUrl = 'https://your-api.herokuapp.com';
  
  // Option 3: Android Emulator (nếu test emulator)
  // static const String baseUrl = 'http://10.0.2.2:8000';
  
  // ========================================
  
  static const String apiVersion = '/api';
  static const String authEndpoint = '$apiVersion/auth';
  static const String detectEndpoint = '$apiVersion/detect';
  static const String farmsEndpoint = '$apiVersion/farms';
  static const String detectionsEndpoint = '$apiVersion/detections';
  static const String statsEndpoint = '$apiVersion/stats';
  static const String pestsEndpoint = '$apiVersion/pests';
}
```

**⚠️ QUAN TRỌNG**: Thay `192.168.1.100` bằng IP máy tính của bạn!

### Bước 2: Cài đặt dependencies

```bash
cd mobile
flutter pub get
flutter pub run build_runner build --delete-conflicting-outputs
```

---

## 📱 PHẦN 3: CHẠY TRÊN ANDROID

### Bước 1: Bật USB Debugging

1. Vào **Settings** (Cài đặt)
2. Về **About Phone** (Giới thiệu điện thoại)
3. Nhấn 7 lần vào **Build Number** → Bật Developer Mode
4. Quay lại Settings → **Developer Options** (Tùy chọn nhà phát triển)
5. Bật **USB Debugging**

### Bước 2: Kết nối điện thoại

1. Cắm cáp USB vào điện thoại và máy tính
2. Trên điện thoại, chọn **Allow USB Debugging** (Cho phép)
3. Chọn **File Transfer** (Truyền file) mode

### Bước 3: Kiểm tra kết nối

```bash
flutter devices
```

Bạn sẽ thấy:
```
Found 2 connected devices:
  SM G960F (mobile) • 988b1234567 • android-arm64 • Android 10 (API 29)
  Chrome (web)      • chrome      • web-javascript • Google Chrome 120.0
```

### Bước 4: Chạy app

```bash
flutter run
```

Hoặc chọn device cụ thể:
```bash
flutter run -d <device-id>
# VD: flutter run -d 988b1234567
```

### Bước 5: Đợi build (5-10 phút lần đầu)

Flutter sẽ:
- Build app
- Install lên điện thoại
- Launch app

**Xong!** App sẽ tự động mở trên điện thoại! 🎉

---

## 🍎 PHẦN 4: CHẠY TRÊN iPHONE

### Bước 1: Yêu cầu bổ sung

- macOS (bắt buộc)
- Xcode installed
- Apple Developer Account (free cũng được)

### Bước 2: Mở Xcode

```bash
cd mobile
flutter build ios --no-codesign
open ios/Runner.xcworkspace
```

### Bước 3: Setup signing trong Xcode

1. Chọn **Runner** trong project navigator
2. Chọn **Signing & Capabilities**
3. Chọn team của bạn (hoặc tạo Personal Team)
4. Xcode sẽ tự động tạo provisioning profile

### Bước 4: Kết nối iPhone

1. Cắm iPhone vào Mac
2. Trust máy tính trên iPhone
3. Chọn iPhone làm target trong Xcode

### Bước 5: Build & Run

Trong Xcode:
- Nhấn **Play** button (▶️)
- Hoặc `Cmd + R`

Hoặc dùng Flutter:
```bash
flutter run -d <iphone-device-id>
```

**Lần đầu**: Vào Settings → General → Device Management → Trust developer app

---

## 🐛 TROUBLESHOOTING

### ❌ Lỗi: "Unable to connect to backend"

**Kiểm tra**:

1. **Backend có đang chạy không?**
```bash
# Mở browser, truy cập:
http://YOUR_IP:8000/api/health

# Nếu thấy {"status":"ok"} → Backend OK
```

2. **Firewall có chặn port 8000 không?**

**Windows**: Cho phép Python qua Firewall
```bash
# Chạy CMD as Administrator
netsh advfirewall firewall add rule name="FastAPI" dir=in action=allow protocol=TCP localport=8000
```

**Mac**:
```bash
# System Preferences → Security & Privacy → Firewall → Firewall Options
# Cho phép Python
```

3. **Điện thoại và máy tính cùng WiFi chứ?**
- Kiểm tra cả 2 đang kết nối cùng mạng WiFi
- KHÔNG dùng VPN

4. **API URL đúng chưa?**
```dart
// Phải là IP máy tính, KHÔNG phải localhost
static const String baseUrl = 'http://192.168.1.100:8000'; ✅
static const String baseUrl = 'http://localhost:8000'; ❌ SAI!
```

### ❌ Lỗi: "Gradle build failed"

```bash
cd mobile/android
./gradlew clean

cd ..
flutter clean
flutter pub get
flutter run
```

### ❌ Lỗi: "Device not found"

**Android**:
```bash
# Kiểm tra ADB
adb devices

# Nếu "unauthorized" → Chọn "Allow" trên điện thoại
# Nếu không thấy → Thử cáp khác, port USB khác
```

### ❌ Lỗi: "Camera permission denied"

Trên điện thoại:
- Settings → Apps → Your App → Permissions
- Bật Camera, Storage

### ❌ App chậm hoặc lag

**Debug mode** mặc định chậm. Build release:
```bash
flutter run --release
```

---

## 📦 BUILD FILE APK (Android)

Nếu muốn build file APK để cài trên nhiều máy:

### APK thường (debug):
```bash
flutter build apk
```
→ File: `build/app/outputs/flutter-apk/app-release.apk`

### APK tối ưu (release):
```bash
flutter build apk --release
```

### App Bundle (để upload lên Play Store):
```bash
flutter build appbundle --release
```

**Gửi APK cho người khác**:
1. Copy file APK vào điện thoại
2. Mở file, chọn Install
3. Cho phép "Install from Unknown Sources"

---

## 🍎 BUILD FILE IPA (iOS)

```bash
flutter build ios --release

# Sau đó dùng Xcode để archive và export
```

---

## 🎯 CHECKLIST CUỐI CÙNG

Trước khi chạy, đảm bảo:

- [x] Backend đang chạy (xem logs: `python main.py`)
- [x] Đã lấy IP máy tính (`ipconfig` hoặc `ifconfig`)
- [x] Đã sửa `api_constants.dart` với IP đúng
- [x] Điện thoại và máy tính cùng WiFi
- [x] USB Debugging đã bật (Android)
- [x] Đã chạy `flutter pub get`
- [x] Đã chạy `build_runner`
- [x] Điện thoại đã kết nối (`flutter devices`)

---

## 🎬 DEMO FLOW

### 1. Start Backend
```bash
cd backend

# Kích hoạt venv
venv\Scripts\activate      # Windows
# source venv/bin/activate # Mac/Linux

# Chạy server
python main.py
```
→ Thấy: `Uvicorn running on http://0.0.0.0:8000`

### 2. Check IP
```bash
ipconfig  # Windows
ifconfig  # Mac/Linux
```
→ VD: `192.168.1.100`

### 3. Update API URL
```dart
// mobile/lib/core/constants/api_constants.dart
static const String baseUrl = 'http://192.168.1.100:8000';
```

### 4. Run App
```bash
cd mobile
flutter run
```
→ Chọn device

### 5. Test trên điện thoại
- Mở app
- Login: `admin` / `admin123`
- Chụp ảnh hoặc upload
- Xem kết quả! 🎉

---

## 💡 TIPS

### 🔥 Hot Reload
Khi app đang chạy, bấm `r` trong terminal để reload nhanh!

### 🎨 Thay đổi UI
1. Sửa file .dart
2. Bấm `r` (hot reload) hoặc `R` (hot restart)
3. Xem thay đổi ngay lập tức!

### 🐛 Debug
Xem logs real-time:
```bash
flutter logs
```

### 📊 Performance
Kiểm tra performance:
```bash
flutter run --profile
```

### 🚀 Release Build
Build nhanh hơn:
```bash
flutter run --release
```

---

## 🆘 VẪN GẶP VẤN ĐỀ?

### Test Backend riêng:
```bash
curl http://YOUR_IP:8000/api/health
```

### Test từ điện thoại:
Mở browser trên điện thoại, vào:
```
http://YOUR_IP:8000/api/docs
```

Nếu thấy Swagger docs → Backend OK!

### Debug network:
```dart
// Thêm vào api_service.dart
print('API URL: ${ApiConstants.baseUrl}');
print('Request: $endpoint');
print('Response: $response');
```

---

## 📹 VIDEO HƯỚNG DẪN

Các bước chính:

1. **0:00** - Chuẩn bị
2. **1:00** - Start backend
3. **2:00** - Lấy IP
4. **3:00** - Sửa api_constants.dart
5. **4:00** - Kết nối điện thoại
6. **5:00** - Flutter run
7. **10:00** - Test app!

---

## ✅ HOÀN TẤT!

Bây giờ bạn đã có app chạy trên điện thoại thật! 🎊

**Features hoạt động**:
- ✅ Login/Register
- ✅ Chụp ảnh camera
- ✅ Upload từ gallery
- ✅ AI phát hiện sâu hại
- ✅ Xem lịch sử
- ✅ Quản lý nông trại
- ✅ Thống kê

**Tiếp theo**:
- 📸 Thử chụp ảnh lá sầu riêng thật
- 🌾 Tạo nông trại
- 📊 Xem thống kê
- 🚀 Deploy backend lên server thật

---

**Chúc bạn thành công!** 📱🎉

Có vấn đề gì cứ hỏi nhé! 😊

