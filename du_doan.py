"""
Module dự đoán đơn lẻ cho ảnh sâu hại
"""

import os
import sys
import numpy as np
from PIL import Image
import tensorflow as tf
from tensorflow import keras

import cau_hinh as ch


class BoDuDoan:
    """Lớp dự đoán loại sâu hại từ ảnh"""
    
    def __init__(self, duong_dan_mo_hinh=None):
        """
        Khởi tạo
        
        Args:
            duong_dan_mo_hinh: Đường dẫn đến mô hình. Nếu None, tự động tìm mô hình mới nhất
        """
        self.duong_dan_mo_hinh = duong_dan_mo_hinh
        self.mo_hinh = None
        
        if duong_dan_mo_hinh is None:
            self.duong_dan_mo_hinh = self.tim_mo_hinh_moi_nhat()
    
    def tim_mo_hinh_moi_nhat(self):
        """Tìm mô hình mới nhất trong thư mục"""
        if not os.path.exists(ch.DUONG_DAN_MO_HINH):
            raise FileNotFoundError(f"Thư mục mô hình không tồn tại: {ch.DUONG_DAN_MO_HINH}")
        
        danh_sach_mo_hinh = [f for f in os.listdir(ch.DUONG_DAN_MO_HINH) if f.endswith('.h5')]
        
        if not danh_sach_mo_hinh:
            raise FileNotFoundError("Không tìm thấy mô hình nào. Hãy huấn luyện mô hình trước.")
        
        # Lấy mô hình mới nhất (sắp xếp theo tên)
        mo_hinh_moi_nhat = sorted(danh_sach_mo_hinh)[-1]
        duong_dan = os.path.join(ch.DUONG_DAN_MO_HINH, mo_hinh_moi_nhat)
        
        print(f"Đã tìm thấy mô hình: {mo_hinh_moi_nhat}")
        return duong_dan
    
    def tai_mo_hinh(self):
        """Tải mô hình"""
        print(f"\nĐang tải mô hình từ: {self.duong_dan_mo_hinh}")
        
        self.mo_hinh = keras.models.load_model(self.duong_dan_mo_hinh)
        
        print("✓ Đã tải mô hình thành công")
        return self.mo_hinh
    
    def tien_xu_ly_anh(self, duong_dan_anh):
        """
        Tiền xử lý ảnh
        
        Args:
            duong_dan_anh: Đường dẫn đến ảnh
        
        Returns:
            Mảng numpy đã được xử lý
        """
        # Đọc ảnh
        anh = Image.open(duong_dan_anh)
        
        # Resize
        anh = anh.resize(ch.KICH_THUOC_ANH)
        
        # Chuyển sang RGB nếu cần
        if anh.mode != 'RGB':
            anh = anh.convert('RGB')
        
        # Chuyển sang array và chuẩn hóa
        anh_array = np.array(anh) / 255.0
        
        # Thêm batch dimension
        anh_array = np.expand_dims(anh_array, axis=0)
        
        return anh_array
    
    def du_doan(self, duong_dan_anh):
        """
        Dự đoán loại sâu hại
        
        Args:
            duong_dan_anh: Đường dẫn đến ảnh
        
        Returns:
            Dictionary chứa kết quả dự đoán
        """
        # Tải mô hình nếu chưa tải
        if self.mo_hinh is None:
            self.tai_mo_hinh()
        
        # Tiền xử lý ảnh
        anh_xu_ly = self.tien_xu_ly_anh(duong_dan_anh)
        
        # Dự đoán
        du_doan = self.mo_hinh.predict(anh_xu_ly, verbose=0)
        
        # Lấy kết quả
        chi_so_lop = np.argmax(du_doan[0])
        do_tin_cay = du_doan[0][chi_so_lop] * 100
        loai_sau = ch.LOAI_SAU_HAI[chi_so_lop]
        
        # Tạo dictionary xác suất cho tất cả các lớp
        xac_suat_tat_ca = {
            ch.LOAI_SAU_HAI[i]: float(du_doan[0][i] * 100)
            for i in range(len(ch.LOAI_SAU_HAI))
        }
        
        ket_qua = {
            'loai_sau_hai': loai_sau,
            'do_tin_cay': float(do_tin_cay),
            'xac_suat_tat_ca': xac_suat_tat_ca,
            'thong_tin_chi_tiet': ch.MO_TA_SAU_HAI.get(loai_sau, {}),
            'thuoc_tru_sau': ch.THUOC_TRU_SAU.get(loai_sau, []),
            'bien_phap_phong_tru': ch.BIEN_PHAP_PHONG_TRU.get(loai_sau, [])
        }
        
        return ket_qua
    
    def hien_thi_ket_qua(self, ket_qua):
        """
        Hiển thị kết quả dự đoán đẹp mắt
        
        Args:
            ket_qua: Dictionary kết quả từ hàm du_doan()
        """
        print("\n" + "=" * 80)
        print("KẾT QUẢ DỰ ĐOÁN")
        print("=" * 80)
        
        print(f"\n📊 Loại sâu hại: {ket_qua['loai_sau_hai'].upper().replace('_', ' ')}")
        print(f"📈 Độ tin cậy: {ket_qua['do_tin_cay']:.2f}%")
        
        # Thông tin chi tiết
        thong_tin = ket_qua['thong_tin_chi_tiet']
        if thong_tin:
            print(f"\n📝 Thông tin chi tiết:")
            print(f"   - Tên khoa học: {thong_tin.get('ten_khoa_hoc', 'N/A')}")
            print(f"   - Mô tả: {thong_tin.get('mo_ta', 'N/A')}")
            print(f"   - Dấu hiệu: {thong_tin.get('dau_hieu', 'N/A')}")
            print(f"   - Mức độ nguy hiểm: {thong_tin.get('muc_do_nguy_hiem', 'N/A')}")
        
        # Xác suất tất cả các lớp
        print(f"\n📊 Phân bố xác suất:")
        xac_suat_sap_xep = sorted(
            ket_qua['xac_suat_tat_ca'].items(), 
            key=lambda x: x[1], 
            reverse=True
        )
        for loai, xac_suat in xac_suat_sap_xep:
            bar_length = int(xac_suat / 2)
            bar = '█' * bar_length
            print(f"   {loai:20s} | {bar:50s} {xac_suat:6.2f}%")
        
        # Thuốc trừ sâu
        if ket_qua['loai_sau_hai'] != 'khoe_manh':
            print(f"\n💊 Thuốc trừ sâu khuyến nghị:")
            thuoc_list = ket_qua['thuoc_tru_sau']
            if thuoc_list:
                for i, thuoc in enumerate(thuoc_list, 1):
                    print(f"\n   {i}. {thuoc['ten_thuoc']}")
                    print(f"      - Liều lượng: {thuoc['lieu_luong']}")
                    print(f"      - Cách dùng: {thuoc['cach_dung']}")
                    print(f"      - Lưu ý: {thuoc['luu_y']}")
            
            # Biện pháp phòng trừ
            print(f"\n🛡️ Biện pháp phòng trừ:")
            bien_phap_chung = ch.BIEN_PHAP_PHONG_TRU.get('chung', [])
            if bien_phap_chung:
                print(f"\n   Biện pháp chung:")
                for i, bp in enumerate(bien_phap_chung[:3], 1):  # Chỉ hiển thị 3 biện pháp đầu
                    print(f"   {i}. {bp}")
            
            bien_phap_rieng = ket_qua['bien_phap_phong_tru']
            if bien_phap_rieng:
                print(f"\n   Biện pháp đặc hiệu:")
                for i, bp in enumerate(bien_phap_rieng, 1):
                    print(f"   {i}. {bp}")
        else:
            print(f"\n✅ Lá sầu riêng khỏe mạnh!")
            print(f"   Tiếp tục chăm sóc và theo dõi thường xuyên.")
        
        print("\n" + "=" * 80)


def main():
    """Hàm chính"""
    print("=" * 80)
    print("HỆ THỐNG DỰ ĐOÁN SÂU HẠI SẦU RIÊNG")
    print("=" * 80)
    
    # Kiểm tra tham số dòng lệnh
    if len(sys.argv) < 2:
        print("\nCách sử dụng:")
        print(f"  python {sys.argv[0]} <duong_dan_anh>")
        print(f"\nVí dụ:")
        print(f"  python {sys.argv[0]} anh_la_sau_rieng.jpg")
        sys.exit(1)
    
    duong_dan_anh = sys.argv[1]
    
    # Kiểm tra file tồn tại
    if not os.path.exists(duong_dan_anh):
        print(f"\n❌ Lỗi: Không tìm thấy file ảnh: {duong_dan_anh}")
        sys.exit(1)
    
    print(f"\nĐang phân tích ảnh: {duong_dan_anh}")
    
    try:
        # Tạo bộ dự đoán
        bo_du_doan = BoDuDoan()
        
        # Dự đoán
        ket_qua = bo_du_doan.du_doan(duong_dan_anh)
        
        # Hiển thị kết quả
        bo_du_doan.hien_thi_ket_qua(ket_qua)
        
    except Exception as e:
        print(f"\n❌ Lỗi: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()

