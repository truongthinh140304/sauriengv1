"""
Script khởi động nhanh - Thiết lập dự án và demo
"""

import os
import sys


def in_tieu_de(tieu_de):
    """In tiêu đề đẹp"""
    print("\n" + "=" * 80)
    print(tieu_de.center(80))
    print("=" * 80)


def menu_chinh():
    """Hiển thị menu chính"""
    in_tieu_de("HỆ THỐNG PHÂN LOẠI SÂU HẠI SẦU RIÊNG")
    
    print("\n📋 MENU CHÍNH:")
    print("=" * 80)
    print("1. 📁 Chuẩn bị dữ liệu (Tạo thư mục và ảnh mẫu)")
    print("2. 🔍 Kiểm tra dữ liệu")
    print("3. 🧠 Huấn luyện mô hình")
    print("4. 📊 Đánh giá mô hình")
    print("5. 🌐 Chạy ứng dụng web")
    print("6. 🖼️  Dự đoán một ảnh")
    print("7. 📚 Xem thông tin về CNN")
    print("8. 📖 Xem hướng dẫn sử dụng")
    print("0. ❌ Thoát")
    print("=" * 80)


def chuan_bi_du_lieu():
    """Chuẩn bị dữ liệu"""
    in_tieu_de("CHUẨN BỊ DỮ LIỆU")
    print("\n🔄 Đang tạo cấu trúc thư mục và ảnh mẫu...")
    os.system("python backend/xu_ly_du_lieu.py")
    print("\n✅ Hoàn thành!")
    print("\n⚠️  LƯU Ý: Ảnh mẫu chỉ để demo. Hãy thay thế bằng ảnh thật của bạn.")
    input("\nNhấn Enter để tiếp tục...")


def kiem_tra_du_lieu():
    """Kiểm tra dữ liệu"""
    in_tieu_de("KIỂM TRA DỮ LIỆU")
    print("\n🔄 Đang kiểm tra dữ liệu...")
    
    sys.path.insert(0, 'backend')
    import xu_ly_du_lieu
    qld = xu_ly_du_lieu.QuanLyDuLieu()
    df = qld.kiem_tra_du_lieu()
    
    tong_anh = df['Tổng'].sum()
    
    print("\n📊 Đánh giá:")
    if tong_anh == 0:
        print("❌ Chưa có dữ liệu. Hãy chọn tùy chọn 1 để chuẩn bị dữ liệu.")
    elif tong_anh < 100:
        print("⚠️  Dữ liệu quá ít (< 100 ảnh). Khuyến nghị có ít nhất 300 ảnh.")
    elif tong_anh < 300:
        print("⚠️  Dữ liệu ít. Khuyến nghị có ít nhất 300 ảnh.")
    else:
        print("✅ Dữ liệu đủ để bắt đầu huấn luyện!")
    
    input("\nNhấn Enter để tiếp tục...")


def huan_luyen_mo_hinh():
    """Huấn luyện mô hình"""
    in_tieu_de("HUẤN LUYỆN MÔ HÌNH")
    print("\n🚀 Bắt đầu huấn luyện mô hình...")
    print("\n⚠️  Quá trình này có thể mất 30-120 phút tùy vào cấu hình máy.")
    print("⚠️  Đảm bảo có đủ dữ liệu trước khi huấn luyện.")
    
    xac_nhan = input("\nBạn có muốn tiếp tục? (y/n): ").strip().lower()
    if xac_nhan != 'y':
        print("❌ Đã hủy.")
        input("\nNhấn Enter để tiếp tục...")
        return
    
    os.system("python backend/huan_luyen.py")
    input("\nNhấn Enter để tiếp tục...")


def danh_gia_mo_hinh():
    """Đánh giá mô hình"""
    in_tieu_de("ĐÁNH GIÁ MÔ HÌNH")
    print("\n📊 Bắt đầu đánh giá mô hình...")
    os.system("python backend/danh_gia.py")
    input("\nNhấn Enter để tiếp tục...")


def chay_ung_dung_web():
    """Chạy ứng dụng web"""
    in_tieu_de("CHẠY ỨNG DỤNG WEB")
    print("\n🌐 Đang khởi động ứng dụng web...")
    print("\n📱 Ứng dụng sẽ mở tại: http://localhost:8501")
    print("\n⚠️  Nhấn Ctrl+C để dừng ứng dụng")
    input("\nNhấn Enter để bắt đầu...")
    os.system("streamlit run backend/app.py")


def du_doan_mot_anh():
    """Dự đoán một ảnh"""
    in_tieu_de("DỰ ĐOÁN MỘT ẢNH")
    print("\n🖼️  Nhập đường dẫn đến ảnh cần dự đoán:")
    duong_dan = input("Đường dẫn: ").strip().strip('"')
    
    if not os.path.exists(duong_dan):
        print(f"\n❌ Không tìm thấy file: {duong_dan}")
        input("\nNhấn Enter để tiếp tục...")
        return
    
    print(f"\n🔄 Đang dự đoán ảnh: {duong_dan}")
    os.system(f'python backend/du_doan.py "{duong_dan}"')
    input("\nNhấn Enter để tiếp tục...")


def xem_thong_tin_cnn():
    """Xem thông tin về CNN"""
    in_tieu_de("THÔNG TIN VỀ CNN")
    print("\n📚 Đang mở tài liệu về CNN...")
    
    if os.path.exists("TIM_HIEU_CNN.md"):
        # Đọc và hiển thị phần đầu của tài liệu
        with open("TIM_HIEU_CNN.md", "r", encoding="utf-8") as f:
            noi_dung = f.read()
            # Hiển thị 50 dòng đầu
            dong = noi_dung.split("\n")[:50]
            print("\n" + "\n".join(dong))
            print("\n...")
            print(f"\n📄 Xem toàn bộ tại: TIM_HIEU_CNN.md")
    else:
        print("❌ Không tìm thấy file TIM_HIEU_CNN.md")
    
    input("\nNhấn Enter để tiếp tục...")


def xem_huong_dan():
    """Xem hướng dẫn sử dụng"""
    in_tieu_de("HƯỚNG DẪN SỬ DỤNG")
    print("\n📖 Đang mở hướng dẫn...")
    
    if os.path.exists("HUONG_DAN_SU_DUNG.md"):
        with open("HUONG_DAN_SU_DUNG.md", "r", encoding="utf-8") as f:
            noi_dung = f.read()
            dong = noi_dung.split("\n")[:50]
            print("\n" + "\n".join(dong))
            print("\n...")
            print(f"\n📄 Xem toàn bộ tại: HUONG_DAN_SU_DUNG.md")
    else:
        print("❌ Không tìm thấy file HUONG_DAN_SU_DUNG.md")
    
    print("\n📋 Hướng dẫn nhanh:")
    print("1. Chuẩn bị dữ liệu (Tùy chọn 1)")
    print("2. Thay ảnh mẫu bằng ảnh thật")
    print("3. Huấn luyện mô hình (Tùy chọn 3)")
    print("4. Chạy ứng dụng web (Tùy chọn 5)")
    
    input("\nNhấn Enter để tiếp tục...")


def main():
    """Hàm chính"""
    while True:
        try:
            # Xóa màn hình (Windows và Unix)
            os.system('cls' if os.name == 'nt' else 'clear')
            
            menu_chinh()
            
            lua_chon = input("\n👉 Nhập lựa chọn của bạn: ").strip()
            
            if lua_chon == "1":
                chuan_bi_du_lieu()
            elif lua_chon == "2":
                kiem_tra_du_lieu()
            elif lua_chon == "3":
                huan_luyen_mo_hinh()
            elif lua_chon == "4":
                danh_gia_mo_hinh()
            elif lua_chon == "5":
                chay_ung_dung_web()
            elif lua_chon == "6":
                du_doan_mot_anh()
            elif lua_chon == "7":
                xem_thong_tin_cnn()
            elif lua_chon == "8":
                xem_huong_dan()
            elif lua_chon == "0":
                in_tieu_de("CẢM ƠN BẠN ĐÃ SỬ DỤNG!")
                print("\n👋 Hẹn gặp lại!\n")
                sys.exit(0)
            else:
                print("\n❌ Lựa chọn không hợp lệ. Vui lòng chọn từ 0-8.")
                input("\nNhấn Enter để tiếp tục...")
        
        except KeyboardInterrupt:
            print("\n\n👋 Đã thoát chương trình.")
            sys.exit(0)
        except Exception as e:
            print(f"\n❌ Lỗi: {str(e)}")
            input("\nNhấn Enter để tiếp tục...")


if __name__ == "__main__":
    main()

