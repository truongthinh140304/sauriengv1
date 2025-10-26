"""
Module xử lý và quản lý dữ liệu cho ứng dụng phân loại sâu hại
"""

import os
import numpy as np
import pandas as pd
from PIL import Image
import cv2
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from tensorflow.keras.preprocessing.image import ImageDataGenerator, load_img, img_to_array
import cau_hinh as ch


class QuanLyDuLieu:
    """Lớp quản lý và xử lý dữ liệu"""
    
    def __init__(self, duong_dan_du_lieu=ch.DUONG_DAN_DU_LIEU):
        """
        Khởi tạo
        
        Args:
            duong_dan_du_lieu: Đường dẫn thư mục chứa dữ liệu
        """
        self.duong_dan_du_lieu = duong_dan_du_lieu
        self.duong_dan_huan_luyen = os.path.join(duong_dan_du_lieu, 'huan_luyen')
        self.duong_dan_kiem_tra = os.path.join(duong_dan_du_lieu, 'kiem_tra')
    
    def tao_cau_truc_thu_muc(self):
        """Tạo cấu trúc thư mục cho dữ liệu"""
        thu_muc_can_tao = [
            self.duong_dan_du_lieu,
            self.duong_dan_huan_luyen,
            self.duong_dan_kiem_tra,
            ch.DUONG_DAN_MO_HINH,
            ch.DUONG_DAN_KET_QUA
        ]
        
        # Tạo thư mục con cho từng loại sâu hại
        for loai in ch.LOAI_SAU_HAI:
            thu_muc_can_tao.append(os.path.join(self.duong_dan_huan_luyen, loai))
            thu_muc_can_tao.append(os.path.join(self.duong_dan_kiem_tra, loai))
        
        for thu_muc in thu_muc_can_tao:
            os.makedirs(thu_muc, exist_ok=True)
            print(f"✓ Đã tạo thư mục: {thu_muc}")
    
    def kiem_tra_du_lieu(self):
        """Kiểm tra và thống kê dữ liệu"""
        print("\n" + "=" * 80)
        print("THỐNG KÊ DỮ LIỆU")
        print("=" * 80)
        
        thong_ke = {
            'Loại sâu hại': [],
            'Số ảnh huấn luyện': [],
            'Số ảnh kiểm tra': [],
            'Tổng': []
        }
        
        for loai in ch.LOAI_SAU_HAI:
            duong_dan_huan_luyen = os.path.join(self.duong_dan_huan_luyen, loai)
            duong_dan_kiem_tra = os.path.join(self.duong_dan_kiem_tra, loai)
            
            so_anh_hl = 0
            so_anh_kt = 0
            
            if os.path.exists(duong_dan_huan_luyen):
                so_anh_hl = len([f for f in os.listdir(duong_dan_huan_luyen) 
                                if f.lower().endswith(('.png', '.jpg', '.jpeg'))])
            
            if os.path.exists(duong_dan_kiem_tra):
                so_anh_kt = len([f for f in os.listdir(duong_dan_kiem_tra) 
                                if f.lower().endswith(('.png', '.jpg', '.jpeg'))])
            
            thong_ke['Loại sâu hại'].append(loai)
            thong_ke['Số ảnh huấn luyện'].append(so_anh_hl)
            thong_ke['Số ảnh kiểm tra'].append(so_anh_kt)
            thong_ke['Tổng'].append(so_anh_hl + so_anh_kt)
        
        df = pd.DataFrame(thong_ke)
        print("\n", df.to_string(index=False))
        print("\n" + "=" * 80)
        print(f"TỔNG CỘNG:")
        print(f"  - Ảnh huấn luyện: {df['Số ảnh huấn luyện'].sum()}")
        print(f"  - Ảnh kiểm tra: {df['Số ảnh kiểm tra'].sum()}")
        print(f"  - Tổng tất cả: {df['Tổng'].sum()}")
        print("=" * 80)
        
        return df
    
    def tao_anh_mau(self):
        """Tạo ảnh mẫu cho các loại sâu hại (để demo)"""
        print("\nĐang tạo ảnh mẫu cho demo...")
        
        for loai in ch.LOAI_SAU_HAI:
            # Tạo ảnh cho tập huấn luyện
            for i in range(5):
                anh = np.random.randint(0, 255, (*ch.KICH_THUOC_ANH, 3), dtype=np.uint8)
                duong_dan = os.path.join(self.duong_dan_huan_luyen, loai, f'anh_mau_{i}.jpg')
                Image.fromarray(anh).save(duong_dan)
            
            # Tạo ảnh cho tập kiểm tra
            for i in range(2):
                anh = np.random.randint(0, 255, (*ch.KICH_THUOC_ANH, 3), dtype=np.uint8)
                duong_dan = os.path.join(self.duong_dan_kiem_tra, loai, f'anh_mau_{i}.jpg')
                Image.fromarray(anh).save(duong_dan)
        
        print("✓ Đã tạo ảnh mẫu thành công")
    
    def hien_thi_anh_mau(self, so_anh=10, luu_anh=True):
        """
        Hiển thị ảnh mẫu từ dữ liệu
        
        Args:
            so_anh: Số ảnh cần hiển thị
            luu_anh: Lưu ảnh vào file hay không
        """
        fig, axes = plt.subplots(2, 5, figsize=(20, 8))
        fig.suptitle('MẪU ẢNH SÂU HẠI TRÊN CÂY SẦU RIÊNG', fontsize=16, fontweight='bold')
        
        axes = axes.flatten()
        
        anh_da_hien_thi = 0
        for loai in ch.LOAI_SAU_HAI:
            if anh_da_hien_thi >= so_anh:
                break
            
            duong_dan_loai = os.path.join(self.duong_dan_huan_luyen, loai)
            if not os.path.exists(duong_dan_loai):
                continue
            
            danh_sach_anh = [f for f in os.listdir(duong_dan_loai) 
                            if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
            
            if danh_sach_anh:
                duong_dan_anh = os.path.join(duong_dan_loai, danh_sach_anh[0])
                anh = load_img(duong_dan_anh, target_size=ch.KICH_THUOC_ANH)
                
                axes[anh_da_hien_thi].imshow(anh)
                axes[anh_da_hien_thi].set_title(f'{loai}', fontsize=12, fontweight='bold')
                axes[anh_da_hien_thi].axis('off')
                anh_da_hien_thi += 1
        
        # Ẩn các subplot không sử dụng
        for i in range(anh_da_hien_thi, so_anh):
            axes[i].axis('off')
        
        plt.tight_layout()
        
        if luu_anh:
            duong_dan_luu = os.path.join(ch.DUONG_DAN_KET_QUA, 'anh_mau.png')
            plt.savefig(duong_dan_luu, dpi=300, bbox_inches='tight')
            print(f"✓ Đã lưu ảnh mẫu vào: {duong_dan_luu}")
        
        plt.show()
    
    def tien_xu_ly_anh(self, duong_dan_anh, kich_thuoc=ch.KICH_THUOC_ANH):
        """
        Tiền xử lý ảnh
        
        Args:
            duong_dan_anh: Đường dẫn đến ảnh
            kich_thuoc: Kích thước ảnh đầu ra
        
        Returns:
            Mảng numpy của ảnh đã xử lý
        """
        # Đọc ảnh
        anh = load_img(duong_dan_anh, target_size=kich_thuoc)
        
        # Chuyển sang mảng numpy
        anh_array = img_to_array(anh)
        
        # Chuẩn hóa về [0, 1]
        anh_array = anh_array / 255.0
        
        return anh_array
    
    def tao_data_generator(self, kich_thuoc_batch=ch.SO_BATCH):
        """
        Tạo data generator cho huấn luyện và kiểm tra
        
        Args:
            kich_thuoc_batch: Kích thước batch
        
        Returns:
            Tuple (train_generator, test_generator)
        """
        # Tăng cường dữ liệu cho tập huấn luyện
        train_datagen = ImageDataGenerator(
            rescale=1./255,
            rotation_range=30,
            width_shift_range=0.2,
            height_shift_range=0.2,
            shear_range=0.2,
            zoom_range=0.2,
            horizontal_flip=True,
            vertical_flip=True,
            brightness_range=[0.8, 1.2],
            fill_mode='nearest'
        )
        
        # Chỉ chuẩn hóa cho tập kiểm tra
        test_datagen = ImageDataGenerator(rescale=1./255)
        
        # Tạo generator
        train_generator = train_datagen.flow_from_directory(
            self.duong_dan_huan_luyen,
            target_size=ch.KICH_THUOC_ANH,
            batch_size=kich_thuoc_batch,
            class_mode='categorical',
            shuffle=True
        )
        
        test_generator = test_datagen.flow_from_directory(
            self.duong_dan_kiem_tra,
            target_size=ch.KICH_THUOC_ANH,
            batch_size=kich_thuoc_batch,
            class_mode='categorical',
            shuffle=False
        )
        
        return train_generator, test_generator


def tao_bieu_do_phan_bo_du_lieu():
    """Tạo biểu đồ phân bố dữ liệu"""
    qld = QuanLyDuLieu()
    df = qld.kiem_tra_du_lieu()
    
    if df['Tổng'].sum() == 0:
        print("Chưa có dữ liệu để vẽ biểu đồ")
        return
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
    
    # Biểu đồ cột
    x = np.arange(len(ch.LOAI_SAU_HAI))
    width = 0.35
    
    ax1.bar(x - width/2, df['Số ảnh huấn luyện'], width, label='Huấn luyện', color='#3498db')
    ax1.bar(x + width/2, df['Số ảnh kiểm tra'], width, label='Kiểm tra', color='#e74c3c')
    
    ax1.set_xlabel('Loại sâu hại', fontsize=12, fontweight='bold')
    ax1.set_ylabel('Số lượng ảnh', fontsize=12, fontweight='bold')
    ax1.set_title('Phân bố dữ liệu theo loại sâu hại', fontsize=14, fontweight='bold')
    ax1.set_xticks(x)
    ax1.set_xticklabels(df['Loại sâu hại'], rotation=45, ha='right')
    ax1.legend()
    ax1.grid(axis='y', alpha=0.3)
    
    # Biểu đồ tròn
    ax2.pie(df['Tổng'], labels=df['Loại sâu hại'], autopct='%1.1f%%', startangle=90)
    ax2.set_title('Tỷ lệ phân bố tổng thể', fontsize=14, fontweight='bold')
    
    plt.tight_layout()
    
    duong_dan_luu = os.path.join(ch.DUONG_DAN_KET_QUA, 'phan_bo_du_lieu.png')
    plt.savefig(duong_dan_luu, dpi=300, bbox_inches='tight')
    print(f"✓ Đã lưu biểu đồ vào: {duong_dan_luu}")
    
    plt.show()


if __name__ == "__main__":
    print("QUẢN LÝ DỮ LIỆU SÂU HẠI SẦU RIÊNG")
    print("=" * 80)
    
    # Tạo cấu trúc thư mục
    qld = QuanLyDuLieu()
    qld.tao_cau_truc_thu_muc()
    
    # Tạo ảnh mẫu (cho demo)
    qld.tao_anh_mau()
    
    # Kiểm tra dữ liệu
    qld.kiem_tra_du_lieu()
    
    # Tạo biểu đồ
    tao_bieu_do_phan_bo_du_lieu()

