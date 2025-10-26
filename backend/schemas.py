"""
Pydantic Schemas cho Request/Response
"""

from pydantic import BaseModel, EmailStr, Field, validator
from typing import Optional, Dict, List
from datetime import datetime


# ==================== User Schemas ====================

class UserBase(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr
    full_name: Optional[str] = None
    phone: Optional[str] = None


class UserCreate(UserBase):
    password: str = Field(..., min_length=6)


class UserLogin(BaseModel):
    username: str
    password: str


class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    full_name: Optional[str] = None
    phone: Optional[str] = None
    password: Optional[str] = None


class UserResponse(UserBase):
    id: int
    is_active: bool
    is_superuser: bool
    created_at: datetime
    
    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str
    user: UserResponse


# ==================== Farm Schemas ====================

class FarmBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    location: Optional[str] = None
    area: Optional[float] = Field(None, gt=0)
    total_trees: Optional[int] = Field(None, gt=0)
    description: Optional[str] = None


class FarmCreate(FarmBase):
    pass


class FarmUpdate(BaseModel):
    name: Optional[str] = None
    location: Optional[str] = None
    area: Optional[float] = None
    total_trees: Optional[int] = None
    description: Optional[str] = None


class FarmResponse(FarmBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: Optional[datetime]
    
    class Config:
        from_attributes = True


# ==================== Detection Schemas ====================

class DetectionBase(BaseModel):
    farm_id: Optional[int] = None
    location: Optional[str] = None
    notes: Optional[str] = None
    weather: Optional[str] = None
    temperature: Optional[float] = None


class DetectionCreate(DetectionBase):
    pass


class DetectionUpdate(BaseModel):
    is_treated: Optional[bool] = None
    treatment_notes: Optional[str] = None
    notes: Optional[str] = None


class DetectionResponse(DetectionBase):
    id: int
    user_id: int
    image_path: str
    image_url: Optional[str]
    pest_type: str
    confidence: float
    all_probabilities: Optional[str]
    is_treated: bool
    treatment_date: Optional[datetime]
    treatment_notes: Optional[str]
    created_at: datetime
    
    class Config:
        from_attributes = True


class DetectionWithFarm(DetectionResponse):
    farm: Optional[FarmResponse] = None


# ==================== Pest Info Schemas ====================

class PestInfoBase(BaseModel):
    pest_type: str
    scientific_name: Optional[str] = None
    description: Optional[str] = None
    symptoms: Optional[str] = None
    danger_level: Optional[str] = None
    treatment_info: Optional[str] = None
    prevention_info: Optional[str] = None


class PestInfoCreate(PestInfoBase):
    pass


class PestInfoResponse(PestInfoBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True


# ==================== Pesticide Schemas ====================

class PesticideBase(BaseModel):
    pest_type: str
    name: str
    dosage: Optional[str] = None
    usage: Optional[str] = None
    notes: Optional[str] = None
    price: Optional[float] = None
    effectiveness: Optional[int] = Field(None, ge=1, le=10)


class PesticideCreate(PesticideBase):
    pass


class PesticideResponse(PesticideBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True


# ==================== Prediction Schemas ====================

class PredictionResult(BaseModel):
    pest_type: str
    confidence: float
    all_probabilities: Dict[str, float]
    pest_info: Optional[Dict] = None
    pesticides: Optional[List[Dict]] = None
    recommendations: Optional[List[str]] = None


# ==================== Statistics Schemas ====================

class DailyStats(BaseModel):
    date: str
    total_detections: int
    pest_counts: Dict[str, int]


class UserStats(BaseModel):
    total_detections: int
    total_farms: int
    most_common_pest: Optional[str]
    healthy_percentage: float
    recent_detections: List[DetectionResponse]
    daily_stats: List[DailyStats]


class DashboardStats(BaseModel):
    total_users: int
    total_detections: int
    total_farms: int
    detections_today: int
    detections_this_week: int
    detections_this_month: int
    pest_distribution: Dict[str, int]
    recent_detections: List[DetectionResponse]


# ==================== Response Schemas ====================

class MessageResponse(BaseModel):
    message: str
    detail: Optional[str] = None


class ErrorResponse(BaseModel):
    error: str
    detail: Optional[str] = None

