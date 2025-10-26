"""
Main FastAPI Application
"""

import os
import shutil
from datetime import datetime
from typing import List
from fastapi import FastAPI, File, UploadFile, Depends, HTTPException, status, Form
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
import json

from config import settings
from database import engine, get_db, Base
from models import User, Farm, Detection, PestInfo, Pesticide
from schemas import (
    UserCreate, UserLogin, UserResponse, Token, MessageResponse,
    FarmCreate, FarmResponse, FarmUpdate,
    DetectionCreate, DetectionResponse, DetectionWithFarm, DetectionUpdate,
    PestInfoCreate, PestInfoResponse,
    PesticideCreate, PesticideResponse,
    PredictionResult, UserStats, DashboardStats
)
from auth import (
    authenticate_user, create_access_token, get_current_user,
    get_password_hash, get_current_superuser
)
from ml_model import ml_service
import crud

# Tạo các bảng trong database
Base.metadata.create_all(bind=engine)

# Tạo thư mục uploads nếu chưa có
os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
os.makedirs(os.path.join(settings.UPLOAD_DIR, "images"), exist_ok=True)

# Khởi tạo FastAPI app
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="API phát hiện sâu hại trên cây sầu riêng sử dụng AI",
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Trong production, thay bằng domain cụ thể
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files
app.mount("/uploads", StaticFiles(directory=settings.UPLOAD_DIR), name="uploads")


# ==================== Health Check ====================

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "app": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "status": "running",
        "docs": "/api/docs"
    }


@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat()
    }


# ==================== Authentication ====================

@app.post("/api/auth/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(user: UserCreate, db: Session = Depends(get_db)):
    """Đăng ký tài khoản mới"""
    # Kiểm tra username đã tồn tại
    db_user = db.query(User).filter(User.username == user.username).first()
    if db_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username đã tồn tại"
        )
    
    # Kiểm tra email đã tồn tại
    db_user = db.query(User).filter(User.email == user.email).first()
    if db_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email đã tồn tại"
        )
    
    # Tạo user mới
    hashed_password = get_password_hash(user.password)
    db_user = User(
        username=user.username,
        email=user.email,
        full_name=user.full_name,
        phone=user.phone,
        hashed_password=hashed_password
    )
    
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    return db_user


@app.post("/api/auth/login", response_model=Token)
async def login(user_data: UserLogin, db: Session = Depends(get_db)):
    """Đăng nhập"""
    user = authenticate_user(db, user_data.username, user_data.password)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Tên đăng nhập hoặc mật khẩu không đúng"
        )
    
    # Tạo access token
    access_token = create_access_token(data={"sub": user.id})
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": user
    }


@app.get("/api/auth/me", response_model=UserResponse)
async def get_me(current_user: User = Depends(get_current_user)):
    """Lấy thông tin user hiện tại"""
    return current_user


# ==================== Users ====================

@app.get("/api/users", response_model=List[UserResponse])
async def get_users(
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(get_current_superuser),
    db: Session = Depends(get_db)
):
    """Lấy danh sách users (chỉ admin)"""
    users = db.query(User).offset(skip).limit(limit).all()
    return users


# ==================== Farms ====================

@app.post("/api/farms", response_model=FarmResponse, status_code=status.HTTP_201_CREATED)
async def create_farm(
    farm: FarmCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Tạo nông trại mới"""
    db_farm = Farm(**farm.dict(), user_id=current_user.id)
    db.add(db_farm)
    db.commit()
    db.refresh(db_farm)
    return db_farm


@app.get("/api/farms", response_model=List[FarmResponse])
async def get_farms(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Lấy danh sách nông trại của user"""
    farms = db.query(Farm).filter(Farm.user_id == current_user.id).all()
    return farms


@app.get("/api/farms/{farm_id}", response_model=FarmResponse)
async def get_farm(
    farm_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Lấy thông tin một nông trại"""
    farm = db.query(Farm).filter(
        Farm.id == farm_id,
        Farm.user_id == current_user.id
    ).first()
    
    if not farm:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy nông trại"
        )
    
    return farm


@app.put("/api/farms/{farm_id}", response_model=FarmResponse)
async def update_farm(
    farm_id: int,
    farm_update: FarmUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Cập nhật thông tin nông trại"""
    farm = db.query(Farm).filter(
        Farm.id == farm_id,
        Farm.user_id == current_user.id
    ).first()
    
    if not farm:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy nông trại"
        )
    
    # Cập nhật các trường
    for key, value in farm_update.dict(exclude_unset=True).items():
        setattr(farm, key, value)
    
    db.commit()
    db.refresh(farm)
    return farm


@app.delete("/api/farms/{farm_id}", response_model=MessageResponse)
async def delete_farm(
    farm_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Xóa nông trại"""
    farm = db.query(Farm).filter(
        Farm.id == farm_id,
        Farm.user_id == current_user.id
    ).first()
    
    if not farm:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy nông trại"
        )
    
    db.delete(farm)
    db.commit()
    
    return {"message": "Đã xóa nông trại thành công"}


# ==================== Detection/Prediction ====================

@app.post("/api/detect", response_model=DetectionResponse)
async def detect_pest(
    file: UploadFile = File(...),
    farm_id: int = Form(None),
    location: str = Form(None),
    notes: str = Form(None),
    weather: str = Form(None),
    temperature: float = Form(None),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Phát hiện sâu hại từ ảnh
    """
    # Kiểm tra file
    if not file.content_type.startswith("image/"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="File phải là ảnh"
        )
    
    # Lưu file
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{timestamp}_{file.filename}"
    file_path = os.path.join(settings.UPLOAD_DIR, "images", filename)
    
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    # Dự đoán
    try:
        result = ml_service.predict(file_path)
    except Exception as e:
        # Xóa file nếu dự đoán thất bại
        if os.path.exists(file_path):
            os.remove(file_path)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Lỗi khi dự đoán: {str(e)}"
        )
    
    # Lưu vào database
    detection = Detection(
        user_id=current_user.id,
        farm_id=farm_id,
        image_path=file_path,
        image_url=f"/uploads/images/{filename}",
        pest_type=result['pest_type'],
        confidence=result['confidence'],
        all_probabilities=json.dumps(result['all_probabilities']),
        location=location,
        notes=notes,
        weather=weather,
        temperature=temperature
    )
    
    db.add(detection)
    db.commit()
    db.refresh(detection)
    
    return detection


@app.get("/api/detections", response_model=List[DetectionWithFarm])
async def get_detections(
    skip: int = 0,
    limit: int = 100,
    farm_id: int = None,
    pest_type: str = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Lấy lịch sử phát hiện"""
    query = db.query(Detection).filter(Detection.user_id == current_user.id)
    
    if farm_id:
        query = query.filter(Detection.farm_id == farm_id)
    
    if pest_type:
        query = query.filter(Detection.pest_type == pest_type)
    
    detections = query.order_by(Detection.created_at.desc()).offset(skip).limit(limit).all()
    return detections


@app.get("/api/detections/{detection_id}", response_model=DetectionWithFarm)
async def get_detection(
    detection_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Lấy thông tin một phát hiện"""
    detection = db.query(Detection).filter(
        Detection.id == detection_id,
        Detection.user_id == current_user.id
    ).first()
    
    if not detection:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy"
        )
    
    return detection


@app.put("/api/detections/{detection_id}", response_model=DetectionResponse)
async def update_detection(
    detection_id: int,
    detection_update: DetectionUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Cập nhật thông tin phát hiện (đánh dấu đã xử lý, ghi chú)"""
    detection = db.query(Detection).filter(
        Detection.id == detection_id,
        Detection.user_id == current_user.id
    ).first()
    
    if not detection:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy"
        )
    
    # Cập nhật
    for key, value in detection_update.dict(exclude_unset=True).items():
        setattr(detection, key, value)
    
    if detection_update.is_treated and not detection.treatment_date:
        detection.treatment_date = datetime.utcnow()
    
    db.commit()
    db.refresh(detection)
    return detection


@app.delete("/api/detections/{detection_id}", response_model=MessageResponse)
async def delete_detection(
    detection_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Xóa phát hiện"""
    detection = db.query(Detection).filter(
        Detection.id == detection_id,
        Detection.user_id == current_user.id
    ).first()
    
    if not detection:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy"
        )
    
    # Xóa file ảnh
    if os.path.exists(detection.image_path):
        os.remove(detection.image_path)
    
    db.delete(detection)
    db.commit()
    
    return {"message": "Đã xóa thành công"}


# ==================== Statistics ====================

@app.get("/api/stats/user", response_model=UserStats)
async def get_user_stats(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Thống kê của user"""
    return crud.get_user_statistics(db, current_user.id)


@app.get("/api/stats/dashboard", response_model=DashboardStats)
async def get_dashboard_stats(
    current_user: User = Depends(get_current_superuser),
    db: Session = Depends(get_db)
):
    """Thống kê tổng quan (admin)"""
    return crud.get_dashboard_statistics(db)


# ==================== Pest Info ====================

@app.get("/api/pests", response_model=List[PestInfoResponse])
async def get_all_pests(db: Session = Depends(get_db)):
    """Lấy thông tin tất cả các loại sâu hại"""
    pests = db.query(PestInfo).all()
    return pests


@app.get("/api/pests/{pest_type}", response_model=PestInfoResponse)
async def get_pest_info(pest_type: str, db: Session = Depends(get_db)):
    """Lấy thông tin một loại sâu hại"""
    pest = db.query(PestInfo).filter(PestInfo.pest_type == pest_type).first()
    
    if not pest:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy thông tin sâu hại"
        )
    
    return pest


# ==================== Pesticides ====================

@app.get("/api/pesticides", response_model=List[PesticideResponse])
async def get_pesticides(
    pest_type: str = None,
    db: Session = Depends(get_db)
):
    """Lấy danh sách thuốc trừ sâu"""
    query = db.query(Pesticide)
    
    if pest_type:
        query = query.filter(Pesticide.pest_type == pest_type)
    
    pesticides = query.all()
    return pesticides


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG
    )

