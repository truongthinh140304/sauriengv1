# 📱 Flutter Mobile App - Phát hiện Sâu hại Sầu riêng

## 🎯 Tổng quan

Ứng dụng di động được xây dựng bằng Flutter để phát hiện sâu hại trên cây sầu riêng sử dụng AI.

## ✨ Tính năng

### 🔐 Authentication
- Đăng ký tài khoản
- Đăng nhập
- Quản lý profile
- JWT token authentication

### 📸 Phát hiện sâu hại
- Chụp ảnh trực tiếp từ camera
- Upload ảnh từ thư viện
- Phân tích AI real-time
- Hiển thị kết quả chi tiết với độ tin cậy
- Thông tin về loại sâu hại
- Đề xuất thuốc trừ sâu

### 🌾 Quản lý nông trại
- Tạo và quản lý nhiều nông trại
- Thông tin: tên, vị trí, diện tích, số cây
- Gắn phát hiện với nông trại cụ thể

### 📊 Lịch sử & Thống kê
- Lưu trữ tất cả lịch sử phát hiện
- Xem lại ảnh và kết quả
- Đánh dấu đã xử lý
- Thêm ghi chú xử lý
- Thống kê theo ngày, tuần, tháng
- Biểu đồ phân bố sâu hại

### 📚 Thông tin sâu hại
- Thông tin chi tiết 6 loại sâu hại
- Dấu hiệu nhận biết
- Mức độ nguy hiểm
- Biện pháp phòng trừ

## 🚀 Cài đặt

### Yêu cầu

- Flutter SDK 3.0+
- Dart SDK 3.0+
- Android Studio / Xcode
- Android Device/Emulator hoặc iOS Device/Simulator

### Các bước

1. **Clone repository**

```bash
cd mobile
```

2. **Cài đặt dependencies**

```bash
flutter pub get
```

3. **Generate code**

```bash
flutter pub run build_runner build --delete-conflicting-outputs
```

4. **Cấu hình API**

Chỉnh sửa `lib/core/constants/api_constants.dart`:

```dart
static const String baseUrl = 'http://10.0.2.2:8000'; // Android Emulator
// static const String baseUrl = 'http://localhost:8000'; // iOS Simulator
// static const String baseUrl = 'http://YOUR_IP:8000'; // Physical Device
// static const String baseUrl = 'https://your-api.com'; // Production
```

5. **Chạy app**

```bash
# Android
flutter run

# iOS
flutter run -d ios

# Chọn device cụ thể
flutter devices
flutter run -d <device-id>
```

## 📱 Cấu hình Platform

### Android

**Permissions trong `android/app/src/main/AndroidManifest.xml`:**

```xml
<uses-permission android:name="android.permission.INTERNET" />
<uses-permission android:name="android.permission.CAMERA" />
<uses-permission android:name="android.permission.READ_EXTERNAL_STORAGE" />
<uses-permission android:name="android.permission.WRITE_EXTERNAL_STORAGE" />
```

**Minimum SDK trong `android/app/build.gradle`:**

```gradle
android {
    defaultConfig {
        minSdkVersion 21
        targetSdkVersion 33
    }
}
```

### iOS

**Permissions trong `ios/Runner/Info.plist`:**

```xml
<key>NSCameraUsageDescription</key>
<string>Cần quyền truy cập camera để chụp ảnh lá sầu riêng</string>
<key>NSPhotoLibraryUsageDescription</key>
<string>Cần quyền truy cập thư viện ảnh để chọn ảnh</string>
```

**Minimum iOS version trong `ios/Podfile`:**

```ruby
platform :ios, '12.0'
```

## 🏗️ Cấu trúc dự án

```
lib/
├── core/
│   ├── constants/          # API constants, app constants
│   ├── router/             # GoRouter configuration
│   ├── theme/              # App theme
│   └── utils/              # Utilities
│
├── data/
│   ├── models/             # Data models
│   │   ├── user_model.dart
│   │   ├── farm_model.dart
│   │   ├── detection_model.dart
│   │   ├── statistics_model.dart
│   │   └── pest_info_model.dart
│   │
│   ├── services/           # API services
│   │   └── api_service.dart
│   │
│   └── providers/          # Riverpod providers
│       ├── auth_provider.dart
│       ├── farm_provider.dart
│       ├── detection_provider.dart
│       └── statistics_provider.dart
│
├── features/               # Features modules
│   ├── auth/
│   │   └── screens/
│   │       ├── login_screen.dart
│   │       └── register_screen.dart
│   │
│   ├── home/
│   │   └── screens/
│   │       └── home_screen.dart
│   │
│   ├── detection/
│   │   └── screens/
│   │       ├── camera_screen.dart
│   │       └── result_screen.dart
│   │
│   ├── history/
│   │   └── screens/
│   │       └── history_screen.dart
│   │
│   ├── farm/
│   │   └── screens/
│   │       ├── farm_list_screen.dart
│   │       └── farm_form_screen.dart
│   │
│   ├── statistics/
│   │   └── screens/
│   │       └── statistics_screen.dart
│   │
│   ├── profile/
│   │   └── screens/
│   │       └── profile_screen.dart
│   │
│   └── splash/
│       └── screens/
│           └── splash_screen.dart
│
└── main.dart               # Entry point
```

## 🎨 Design Pattern

- **Architecture**: Feature-first + Clean Architecture
- **State Management**: Riverpod
- **Navigation**: GoRouter
- **Networking**: Dio + Retrofit
- **Local Storage**: SharedPreferences + FlutterSecureStorage

## 📦 Dependencies chính

```yaml
# State Management
flutter_riverpod: ^2.4.9

# Navigation
go_router: ^12.1.1

# Network
dio: ^5.4.0
retrofit: ^4.0.3

# Storage
shared_preferences: ^2.2.2
flutter_secure_storage: ^9.0.0

# Image
image_picker: ^1.0.5
camera: ^0.10.5+7

# UI
google_fonts: ^6.1.0
fl_chart: ^0.65.0
cached_network_image: ^3.3.0
```

## 🧪 Testing

```bash
# Unit tests
flutter test

# Integration tests
flutter test integration_test/

# Code coverage
flutter test --coverage
genhtml coverage/lcov.info -o coverage/html
open coverage/html/index.html
```

## 📦 Build

### Android APK

```bash
flutter build apk --release
# Output: build/app/outputs/flutter-apk/app-release.apk
```

### Android App Bundle (cho Google Play)

```bash
flutter build appbundle --release
# Output: build/app/outputs/bundle/release/app-release.aab
```

### iOS

```bash
flutter build ios --release
# Sau đó mở Xcode và archive
```

## 🔧 Troubleshooting

### Lỗi kết nối API

```dart
// Đối với Android Emulator
static const String baseUrl = 'http://10.0.2.2:8000';

// Đối với iOS Simulator
static const String baseUrl = 'http://localhost:8000';

// Đối với Physical Device
static const String baseUrl = 'http://YOUR_COMPUTER_IP:8000';
```

### Lỗi Camera

```bash
# Kiểm tra permissions
# Android: Kiểm tra AndroidManifest.xml
# iOS: Kiểm tra Info.plist
```

### Clear cache và rebuild

```bash
flutter clean
flutter pub get
flutter pub run build_runner build --delete-conflicting-outputs
flutter run
```

## 📝 Environment Variables

Tạo file `.env` (nếu cần):

```
API_BASE_URL=http://10.0.2.2:8000
```

## 🚀 Performance Tips

1. **Optimize images**: Compress ảnh trước khi upload
2. **Pagination**: Load dữ liệu theo trang
3. **Caching**: Sử dụng cached_network_image
4. **Lazy loading**: Load dữ liệu khi cần

## 📧 Liên hệ

- Email: support@example.com
- GitHub: https://github.com/yourname/durian-pest-detection

## 📄 License

MIT License

