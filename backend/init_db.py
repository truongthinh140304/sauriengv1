"""
Script khởi tạo database
"""

from sqlalchemy.orm import Session
from database import engine, SessionLocal, Base
from models import User
from auth import get_password_hash
import crud

def init_database():
    """Khởi tạo database"""
    print("Đang khởi tạo database...")
    
    # Tạo tất cả các bảng
    Base.metadata.create_all(bind=engine)
    print("✓ Đã tạo các bảng")
    
    # Tạo session
    db = SessionLocal()
    
    try:
        # Tạo admin user mặc định
        admin = db.query(User).filter(User.username == "admin").first()
        if not admin:
            admin = User(
                username="admin",
                email="admin@example.com",
                full_name="Administrator",
                hashed_password=get_password_hash("admin123"),
                is_superuser=True
            )
            db.add(admin)
            db.commit()
            print("✓ Đã tạo admin user (username: admin, password: admin123)")
        
        # Khởi tạo dữ liệu sâu hại
        crud.init_pest_data(db)
        
        print("\n✅ Khởi tạo database thành công!")
        print("\n📝 Thông tin đăng nhập admin:")
        print("   Username: admin")
        print("   Password: admin123")
        print("\n⚠️  Hãy đổi mật khẩu admin sau khi đăng nhập lần đầu!")
        
    except Exception as e:
        print(f"\n❌ Lỗi: {str(e)}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    init_database()

