# 🔧 Backend API - Phát hiện Sâu hại Sầu riêng

## 📋 Tổng quan

Backend API sử dụng:
- **Framework**: FastAPI
- **Database**: PostgreSQL
- **ORM**: SQLAlchemy
- **Authentication**: JWT
- **AI/ML**: TensorFlow

## 🚀 Cài đặt

### 1. Yêu cầu

- Python 3.8+
- PostgreSQL 12+

### 2. Cài đặt dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 3. Cấu hình Database

Tạo database PostgreSQL:

```bash
# Đăng nhập PostgreSQL
psql -U postgres

# Tạo database
CREATE DATABASE durian_pest_db;

# Tạo user (tùy chọn)
CREATE USER durian_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE durian_pest_db TO durian_user;
```

### 4. Cấu hình Environment

Tạo file `.env` từ `.env.example`:

```bash
cp .env.example .env
```

Chỉnh sửa file `.env`:

```env
DATABASE_URL=postgresql://user:password@localhost:5432/durian_pest_db
SECRET_KEY=your-secret-key-here
```

### 5. Khởi tạo Database

```bash
python init_db.py
```

### 6. Chạy Server

```bash
# Development
python main.py

# Hoặc với uvicorn
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Server sẽ chạy tại: `http://localhost:8000`

## 📚 API Documentation

API docs tự động: `http://localhost:8000/api/docs`

## 🔑 Endpoints

### Authentication

- `POST /api/auth/register` - Đăng ký
- `POST /api/auth/login` - Đăng nhập
- `GET /api/auth/me` - Thông tin user hiện tại

### Farms (Nông trại)

- `POST /api/farms` - Tạo nông trại
- `GET /api/farms` - Danh sách nông trại
- `GET /api/farms/{id}` - Chi tiết nông trại
- `PUT /api/farms/{id}` - Cập nhật nông trại
- `DELETE /api/farms/{id}` - Xóa nông trại

### Detection (Phát hiện sâu hại)

- `POST /api/detect` - Upload ảnh và phát hiện sâu hại
- `GET /api/detections` - Lịch sử phát hiện
- `GET /api/detections/{id}` - Chi tiết một phát hiện
- `PUT /api/detections/{id}` - Cập nhật (đánh dấu đã xử lý)
- `DELETE /api/detections/{id}` - Xóa

### Statistics (Thống kê)

- `GET /api/stats/user` - Thống kê của user
- `GET /api/stats/dashboard` - Thống kê tổng quan (admin)

### Pest Info (Thông tin sâu hại)

- `GET /api/pests` - Danh sách tất cả sâu hại
- `GET /api/pests/{type}` - Thông tin một loại sâu

### Pesticides (Thuốc trừ sâu)

- `GET /api/pesticides` - Danh sách thuốc
- `GET /api/pesticides?pest_type={type}` - Thuốc cho loại sâu cụ thể

## 🔒 Authentication

API sử dụng JWT Bearer Token:

```bash
# 1. Đăng nhập
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "admin123"}'

# Response:
{
  "access_token": "eyJhbGc...",
  "token_type": "bearer"
}

# 2. Sử dụng token
curl -X GET http://localhost:8000/api/auth/me \
  -H "Authorization: Bearer eyJhbGc..."
```

## 📊 Database Schema

### Users
- id, username, email, full_name, phone
- hashed_password, is_active, is_superuser
- created_at, updated_at

### Farms
- id, user_id, name, location
- area, total_trees, description
- created_at, updated_at

### Detections
- id, user_id, farm_id
- image_path, image_url
- pest_type, confidence, all_probabilities
- location, notes, weather, temperature
- is_treated, treatment_date, treatment_notes
- created_at

### PestInfo
- id, pest_type, scientific_name
- description, symptoms, danger_level
- treatment_info, prevention_info

### Pesticides
- id, pest_type, name
- dosage, usage, notes
- price, effectiveness

## 🧪 Testing

```bash
# Test health check
curl http://localhost:8000/api/health

# Test register
curl -X POST http://localhost:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "email": "test@example.com",
    "password": "password123"
  }'

# Test detect
curl -X POST http://localhost:8000/api/detect \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -F "file=@/path/to/image.jpg"
```

## 🔧 Development

### Tạo migration (Alembic)

```bash
# Khởi tạo alembic
alembic init alembic

# Tạo migration
alembic revision --autogenerate -m "Initial migration"

# Chạy migration
alembic upgrade head
```

### Debug

```python
# Trong main.py, bật debug mode:
app = FastAPI(debug=True)
```

## 🐳 Docker

```dockerfile
# Dockerfile
FROM python:3.9

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

```yaml
# docker-compose.yml
version: '3.8'

services:
  db:
    image: postgres:14
    environment:
      POSTGRES_DB: durian_pest_db
      POSTGRES_USER: user
      POSTGRES_PASSWORD: password
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"

  api:
    build: .
    ports:
      - "8000:8000"
    environment:
      DATABASE_URL: postgresql://user:password@db:5432/durian_pest_db
    depends_on:
      - db
    volumes:
      - ./uploads:/app/uploads

volumes:
  postgres_data:
```

Chạy:
```bash
docker-compose up
```

## 📝 Lưu ý

- Thay đổi `SECRET_KEY` trong production
- Sử dụng HTTPS trong production
- Backup database thường xuyên
- Giới hạn kích thước file upload
- Rate limiting cho API

## 🆘 Troubleshooting

### Lỗi kết nối Database

```bash
# Kiểm tra PostgreSQL đang chạy
sudo systemctl status postgresql

# Khởi động PostgreSQL
sudo systemctl start postgresql
```

### Lỗi import module

```bash
# Cài đặt lại dependencies
pip install -r requirements.txt --force-reinstall
```

### Lỗi model không tìm thấy

- Đảm bảo đã huấn luyện mô hình
- Kiểm tra đường dẫn MODEL_PATH trong config.py
- Copy file .h5 vào thư mục đúng

## 📧 Liên hệ

- Email: support@example.com
- GitHub: https://github.com/yourname/durian-pest-detection

