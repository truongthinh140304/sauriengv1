# 🚀 HƯỚNG DẪN DEPLOYMENT

## 📋 Mục lục

1. [Backend Deployment](#backend-deployment)
2. [Mobile App Deployment](#mobile-app-deployment)
3. [Database Setup](#database-setup)
4. [CI/CD](#cicd)

---

## 1. Backend Deployment

### 🐳 Deployment với Docker

#### a. Tạo Dockerfile

File `backend/Dockerfile`:

```dockerfile
FROM python:3.9-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    libpq-dev \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Expose port
EXPOSE 8000

# Run application
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

#### b. Docker Compose

File `docker-compose.yml`:

```yaml
version: '3.8'

services:
  postgres:
    image: postgres:14
    container_name: durian_db
    environment:
      POSTGRES_DB: durian_pest_db
      POSTGRES_USER: durian_user
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"
    restart: unless-stopped

  backend:
    build: ./backend
    container_name: durian_api
    environment:
      DATABASE_URL: postgresql://durian_user:${DB_PASSWORD}@postgres:5432/durian_pest_db
      SECRET_KEY: ${SECRET_KEY}
      DEBUG: "False"
    volumes:
      - ./backend/uploads:/app/uploads
      - ./mo_hinh:/app/mo_hinh
    ports:
      - "8000:8000"
    depends_on:
      - postgres
    restart: unless-stopped

  nginx:
    image: nginx:alpine
    container_name: durian_nginx
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
      - ./backend/uploads:/usr/share/nginx/html/uploads
    ports:
      - "80:80"
      - "443:443"
    depends_on:
      - backend
    restart: unless-stopped

volumes:
  postgres_data:
```

#### c. Chạy với Docker

```bash
# Build và start
docker-compose up -d

# View logs
docker-compose logs -f

# Stop
docker-compose down

# Rebuild
docker-compose up -d --build
```

### ☁️ Deployment lên Cloud

#### AWS EC2

1. **Launch EC2 instance**
   - Ubuntu 22.04 LTS
   - t2.medium (hoặc lớn hơn)
   - Security Group: Mở port 80, 443, 22

2. **Connect và setup**

```bash
# SSH vào server
ssh -i your-key.pem ubuntu@your-ec2-ip

# Update system
sudo apt update && sudo apt upgrade -y

# Install Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
sudo usermod -aG docker $USER

# Install Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose

# Clone repository
git clone https://github.com/yourname/durian-pest-detection.git
cd durian-pest-detection

# Create .env file
nano .env

# Deploy
docker-compose up -d
```

3. **Cấu hình Nginx với SSL**

```bash
# Install Certbot
sudo apt install certbot python3-certbot-nginx

# Obtain SSL certificate
sudo certbot --nginx -d your-domain.com
```

#### Google Cloud Platform (Cloud Run)

```bash
# Build và push image
gcloud builds submit --tag gcr.io/PROJECT_ID/durian-api

# Deploy
gcloud run deploy durian-api \
  --image gcr.io/PROJECT_ID/durian-api \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --set-env-vars DATABASE_URL=$DATABASE_URL,SECRET_KEY=$SECRET_KEY
```

#### Heroku

```bash
# Login
heroku login

# Create app
heroku create durian-pest-api

# Add PostgreSQL
heroku addons:create heroku-postgresql:hobby-dev

# Deploy
git push heroku main

# Run migrations
heroku run python init_db.py
```

---

## 2. Mobile App Deployment

### 📱 Android

#### a. Build APK/AAB

```bash
# APK (cho testing)
flutter build apk --release

# App Bundle (cho Google Play)
flutter build appbundle --release
```

#### b. Signing

Tạo `android/key.properties`:

```properties
storePassword=YOUR_STORE_PASSWORD
keyPassword=YOUR_KEY_PASSWORD
keyAlias=YOUR_KEY_ALIAS
storeFile=../upload-keystore.jks
```

Generate keystore:

```bash
keytool -genkey -v -keystore upload-keystore.jks \
  -keyalg RSA -keysize 2048 -validity 10000 \
  -alias upload
```

Cập nhật `android/app/build.gradle`:

```gradle
def keystoreProperties = new Properties()
def keystorePropertiesFile = rootProject.file('key.properties')
if (keystorePropertiesFile.exists()) {
    keystoreProperties.load(new FileInputStream(keystorePropertiesFile))
}

android {
    signingConfigs {
        release {
            keyAlias keystoreProperties['keyAlias']
            keyPassword keystoreProperties['keyPassword']
            storeFile keystoreProperties['storeFile'] ? file(keystoreProperties['storeFile']) : null
            storePassword keystoreProperties['storePassword']
        }
    }
    buildTypes {
        release {
            signingConfig signingConfigs.release
        }
    }
}
```

#### c. Google Play Console

1. Tạo app mới tại [Google Play Console](https://play.google.com/console)
2. Upload AAB file
3. Hoàn thiện store listing
4. Submit for review

### 🍎 iOS

#### a. Build

```bash
flutter build ios --release
```

#### b. Archive và Upload

1. Mở `ios/Runner.xcworkspace` trong Xcode
2. Select "Any iOS Device"
3. Product → Archive
4. Upload to App Store Connect

#### c. App Store Connect

1. Tạo app mới tại [App Store Connect](https://appstoreconnect.apple.com)
2. Upload build
3. Hoàn thiện app information
4. Submit for review

---

## 3. Database Setup

### 🐘 PostgreSQL Production

#### a. AWS RDS

1. **Create RDS instance**
   - Engine: PostgreSQL 14
   - Instance class: db.t3.micro (hoặc lớn hơn)
   - Storage: 20GB

2. **Security Group**
   - Inbound: Port 5432 từ backend

3. **Connection string**

```
postgresql://username:password@instance-endpoint:5432/dbname
```

#### b. Backup

```bash
# Manual backup
pg_dump -h localhost -U user -d durian_pest_db > backup.sql

# Restore
psql -h localhost -U user -d durian_pest_db < backup.sql

# Automated backup (cron)
0 2 * * * pg_dump -h localhost -U user -d durian_pest_db > /backups/backup_$(date +\%Y\%m\%d).sql
```

---

## 4. CI/CD

### GitHub Actions

File `.github/workflows/deploy.yml`:

```yaml
name: Deploy

on:
  push:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.9'
      
      - name: Install dependencies
        run: |
          cd backend
          pip install -r requirements.txt
      
      - name: Run tests
        run: |
          cd backend
          pytest

  deploy-backend:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Deploy to server
        uses: appleboy/ssh-action@master
        with:
          host: ${{ secrets.SERVER_HOST }}
          username: ${{ secrets.SERVER_USER }}
          key: ${{ secrets.SSH_PRIVATE_KEY }}
          script: |
            cd /var/www/durian-pest-detection
            git pull
            docker-compose down
            docker-compose up -d --build

  build-mobile:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Set up Flutter
        uses: subosito/flutter-action@v2
        with:
          flutter-version: '3.16.0'
      
      - name: Install dependencies
        run: |
          cd mobile
          flutter pub get
      
      - name: Build APK
        run: |
          cd mobile
          flutter build apk --release
      
      - name: Upload APK
        uses: actions/upload-artifact@v3
        with:
          name: app-release
          path: mobile/build/app/outputs/flutter-apk/app-release.apk
```

---

## 📊 Monitoring

### Backend Monitoring

```python
# Add to main.py
from prometheus_client import Counter, Histogram, generate_latest

REQUEST_COUNT = Counter('app_request_count', 'Total requests')
REQUEST_LATENCY = Histogram('app_request_latency_seconds', 'Request latency')

@app.middleware("http")
async def metrics_middleware(request: Request, call_next):
    REQUEST_COUNT.inc()
    with REQUEST_LATENCY.time():
        response = await call_next(request)
    return response

@app.get("/metrics")
async def metrics():
    return Response(generate_latest(), media_type="text/plain")
```

### Logs

```bash
# Docker logs
docker-compose logs -f backend

# Application logs
tail -f /var/log/durian-api.log
```

---

## 🔒 Security Checklist

- [ ] Đổi SECRET_KEY trong production
- [ ] Sử dụng HTTPS
- [ ] Cấu hình CORS đúng
- [ ] Rate limiting
- [ ] Input validation
- [ ] SQL injection protection (SQLAlchemy)
- [ ] XSS protection
- [ ] CSRF protection
- [ ] Secure headers
- [ ] Regular security updates
- [ ] Backup database
- [ ] Monitor logs

---

## 📧 Support

Email: support@example.com

