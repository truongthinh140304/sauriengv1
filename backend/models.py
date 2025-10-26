"""
Database Models
"""

from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base


class User(Base):
    """Model người dùng"""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    full_name = Column(String(100))
    hashed_password = Column(String(255), nullable=False)
    phone = Column(String(20))
    is_active = Column(Boolean, default=True)
    is_superuser = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    detections = relationship("Detection", back_populates="user", cascade="all, delete-orphan")
    farms = relationship("Farm", back_populates="user", cascade="all, delete-orphan")


class Farm(Base):
    """Model nông trại/vườn sầu riêng"""
    __tablename__ = "farms"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    name = Column(String(100), nullable=False)
    location = Column(String(200))
    area = Column(Float)  # Diện tích (ha)
    total_trees = Column(Integer)  # Số cây
    description = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    user = relationship("User", back_populates="farms")
    detections = relationship("Detection", back_populates="farm", cascade="all, delete-orphan")


class Detection(Base):
    """Model lịch sử phát hiện sâu hại"""
    __tablename__ = "detections"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    farm_id = Column(Integer, ForeignKey("farms.id"), nullable=True)
    
    # Thông tin ảnh
    image_path = Column(String(500), nullable=False)
    image_url = Column(String(500))
    
    # Kết quả dự đoán
    pest_type = Column(String(50), nullable=False)  # loại sâu hại
    confidence = Column(Float, nullable=False)  # độ tin cậy
    
    # Xác suất cho tất cả các lớp (JSON string)
    all_probabilities = Column(Text)
    
    # Thông tin bổ sung
    location = Column(String(200))  # Vị trí chụp
    notes = Column(Text)  # Ghi chú
    weather = Column(String(50))  # Thời tiết
    temperature = Column(Float)  # Nhiệt độ
    
    # Trạng thái xử lý
    is_treated = Column(Boolean, default=False)  # Đã xử lý chưa
    treatment_date = Column(DateTime(timezone=True))
    treatment_notes = Column(Text)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    user = relationship("User", back_populates="detections")
    farm = relationship("Farm", back_populates="detections")


class PestInfo(Base):
    """Model thông tin về sâu hại"""
    __tablename__ = "pest_info"
    
    id = Column(Integer, primary_key=True, index=True)
    pest_type = Column(String(50), unique=True, nullable=False)
    scientific_name = Column(String(100))
    description = Column(Text)
    symptoms = Column(Text)
    danger_level = Column(String(20))
    treatment_info = Column(Text)
    prevention_info = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())


class Pesticide(Base):
    """Model thuốc trừ sâu"""
    __tablename__ = "pesticides"
    
    id = Column(Integer, primary_key=True, index=True)
    pest_type = Column(String(50), nullable=False)
    name = Column(String(200), nullable=False)
    dosage = Column(String(200))
    usage = Column(Text)
    notes = Column(Text)
    price = Column(Float)  # Giá tiền
    effectiveness = Column(Integer)  # Hiệu quả (1-10)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())


class Statistic(Base):
    """Model thống kê hàng ngày"""
    __tablename__ = "statistics"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    date = Column(DateTime(timezone=True), nullable=False)
    total_detections = Column(Integer, default=0)
    pest_counts = Column(Text)  # JSON string: {"sau_duc_trai": 5, ...}
    created_at = Column(DateTime(timezone=True), server_default=func.now())

