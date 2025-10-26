"""
CRUD operations và business logic
"""

from sqlalchemy.orm import Session
from sqlalchemy import func, and_, extract
from datetime import datetime, timedelta
from typing import List, Dict
import json

from models import User, Farm, Detection, PestInfo, Pesticide
from schemas import UserStats, DashboardStats, DailyStats


def get_user_statistics(db: Session, user_id: int) -> UserStats:
    """
    Lấy thống kê của user
    """
    # Tổng số phát hiện
    total_detections = db.query(func.count(Detection.id)).filter(
        Detection.user_id == user_id
    ).scalar()
    
    # Tổng số nông trại
    total_farms = db.query(func.count(Farm.id)).filter(
        Farm.user_id == user_id
    ).scalar()
    
    # Loại sâu phổ biến nhất
    most_common = db.query(
        Detection.pest_type,
        func.count(Detection.id).label('count')
    ).filter(
        Detection.user_id == user_id
    ).group_by(Detection.pest_type).order_by(func.count(Detection.id).desc()).first()
    
    most_common_pest = most_common[0] if most_common else None
    
    # Tỷ lệ lá khỏe mạnh
    healthy_count = db.query(func.count(Detection.id)).filter(
        and_(
            Detection.user_id == user_id,
            Detection.pest_type == 'khoe_manh'
        )
    ).scalar()
    
    healthy_percentage = (healthy_count / total_detections * 100) if total_detections > 0 else 0
    
    # Phát hiện gần đây (10 cái)
    recent_detections = db.query(Detection).filter(
        Detection.user_id == user_id
    ).order_by(Detection.created_at.desc()).limit(10).all()
    
    # Thống kê theo ngày (7 ngày gần nhất)
    daily_stats = []
    for i in range(7):
        date = datetime.utcnow().date() - timedelta(days=i)
        
        detections_on_date = db.query(Detection).filter(
            and_(
                Detection.user_id == user_id,
                func.date(Detection.created_at) == date
            )
        ).all()
        
        pest_counts = {}
        for detection in detections_on_date:
            pest_type = detection.pest_type
            pest_counts[pest_type] = pest_counts.get(pest_type, 0) + 1
        
        daily_stats.append(DailyStats(
            date=date.isoformat(),
            total_detections=len(detections_on_date),
            pest_counts=pest_counts
        ))
    
    return UserStats(
        total_detections=total_detections or 0,
        total_farms=total_farms or 0,
        most_common_pest=most_common_pest,
        healthy_percentage=healthy_percentage,
        recent_detections=recent_detections,
        daily_stats=daily_stats
    )


def get_dashboard_statistics(db: Session) -> DashboardStats:
    """
    Lấy thống kê tổng quan (admin)
    """
    # Tổng số users
    total_users = db.query(func.count(User.id)).scalar()
    
    # Tổng số detections
    total_detections = db.query(func.count(Detection.id)).scalar()
    
    # Tổng số farms
    total_farms = db.query(func.count(Farm.id)).scalar()
    
    # Detections hôm nay
    today = datetime.utcnow().date()
    detections_today = db.query(func.count(Detection.id)).filter(
        func.date(Detection.created_at) == today
    ).scalar()
    
    # Detections tuần này
    week_start = datetime.utcnow().date() - timedelta(days=7)
    detections_this_week = db.query(func.count(Detection.id)).filter(
        Detection.created_at >= week_start
    ).scalar()
    
    # Detections tháng này
    month_start = datetime.utcnow().date() - timedelta(days=30)
    detections_this_month = db.query(func.count(Detection.id)).filter(
        Detection.created_at >= month_start
    ).scalar()
    
    # Phân bố sâu hại
    pest_distribution = {}
    pest_counts = db.query(
        Detection.pest_type,
        func.count(Detection.id).label('count')
    ).group_by(Detection.pest_type).all()
    
    for pest_type, count in pest_counts:
        pest_distribution[pest_type] = count
    
    # Detections gần đây
    recent_detections = db.query(Detection).order_by(
        Detection.created_at.desc()
    ).limit(20).all()
    
    return DashboardStats(
        total_users=total_users or 0,
        total_detections=total_detections or 0,
        total_farms=total_farms or 0,
        detections_today=detections_today or 0,
        detections_this_week=detections_this_week or 0,
        detections_this_month=detections_this_month or 0,
        pest_distribution=pest_distribution,
        recent_detections=recent_detections
    )


def init_pest_data(db: Session):
    """
    Khởi tạo dữ liệu sâu hại từ cau_hinh.py
    """
    import sys
    import os
    sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    import cau_hinh as ch
    
    # Thêm thông tin sâu hại
    for pest_type, info in ch.MO_TA_SAU_HAI.items():
        existing = db.query(PestInfo).filter(PestInfo.pest_type == pest_type).first()
        if not existing:
            pest_info = PestInfo(
                pest_type=pest_type,
                scientific_name=info.get('ten_khoa_hoc'),
                description=info.get('mo_ta'),
                symptoms=info.get('dau_hieu'),
                danger_level=info.get('muc_do_nguy_hiem'),
                treatment_info=json.dumps(ch.BIEN_PHAP_PHONG_TRU.get(pest_type, []), ensure_ascii=False),
                prevention_info=json.dumps(ch.BIEN_PHAP_PHONG_TRU.get('chung', []), ensure_ascii=False)
            )
            db.add(pest_info)
    
    # Thêm thuốc trừ sâu
    for pest_type, pesticides in ch.THUOC_TRU_SAU.items():
        for pesticide_info in pesticides:
            existing = db.query(Pesticide).filter(
                and_(
                    Pesticide.pest_type == pest_type,
                    Pesticide.name == pesticide_info['ten_thuoc']
                )
            ).first()
            
            if not existing:
                pesticide = Pesticide(
                    pest_type=pest_type,
                    name=pesticide_info['ten_thuoc'],
                    dosage=pesticide_info['lieu_luong'],
                    usage=pesticide_info['cach_dung'],
                    notes=pesticide_info['luu_y']
                )
                db.add(pesticide)
    
    db.commit()
    print("✓ Đã khởi tạo dữ liệu sâu hại và thuốc trừ sâu")

