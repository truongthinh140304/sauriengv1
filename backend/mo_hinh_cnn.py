"""
Mô hình CNN để phân loại sâu hại trên cây sầu riêng
"""

import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers, models
from tensorflow.keras.applications import MobileNetV2, ResNet50, EfficientNetB0
from tensorflow.keras.callbacks import ModelCheckpoint, EarlyStopping, ReduceLROnPlateau
import cau_hinh as ch


class MoHinhPhanLoaiSauHai:
    """Lớp xây dựng mô hình CNN để phân loại sâu hại"""
    
    def __init__(self, so_lop=6, kich_thuoc_anh=(224, 224, 3)):
        """
        Khởi tạo mô hình
        
        Args:
            so_lop: Số lớp phân loại (số loại sâu hại)
            kich_thuoc_anh: Kích thước ảnh đầu vào (height, width, channels)
        """
        self.so_lop = so_lop
        self.kich_thuoc_anh = kich_thuoc_anh
        self.mo_hinh = None
    
    def xay_dung_mo_hinh_co_ban(self):
        """Xây dựng mô hình CNN cơ bản"""
        mo_hinh = models.Sequential([
            # Block 1
            layers.Conv2D(32, (3, 3), activation='relu', input_shape=self.kich_thuoc_anh),
            layers.BatchNormalization(),
            layers.MaxPooling2D((2, 2)),
            layers.Dropout(0.25),
            
            # Block 2
            layers.Conv2D(64, (3, 3), activation='relu'),
            layers.BatchNormalization(),
            layers.MaxPooling2D((2, 2)),
            layers.Dropout(0.25),
            
            # Block 3
            layers.Conv2D(128, (3, 3), activation='relu'),
            layers.BatchNormalization(),
            layers.MaxPooling2D((2, 2)),
            layers.Dropout(0.25),
            
            # Block 4
            layers.Conv2D(256, (3, 3), activation='relu'),
            layers.BatchNormalization(),
            layers.MaxPooling2D((2, 2)),
            layers.Dropout(0.25),
            
            # Fully Connected Layers
            layers.Flatten(),
            layers.Dense(512, activation='relu'),
            layers.BatchNormalization(),
            layers.Dropout(0.5),
            
            layers.Dense(256, activation='relu'),
            layers.BatchNormalization(),
            layers.Dropout(0.5),
            
            # Output Layer
            layers.Dense(self.so_lop, activation='softmax')
        ])
        
        self.mo_hinh = mo_hinh
        return mo_hinh
    
    def xay_dung_mo_hinh_transfer_learning(self, mo_hinh_goc='MobileNetV2'):
        """
        Xây dựng mô hình sử dụng Transfer Learning
        
        Args:
            mo_hinh_goc: Tên mô hình gốc ('MobileNetV2', 'ResNet50', 'EfficientNetB0')
        """
        # Chọn mô hình gốc
        if mo_hinh_goc == 'MobileNetV2':
            mo_hinh_co_so = MobileNetV2(
                input_shape=self.kich_thuoc_anh,
                include_top=False,
                weights='imagenet'
            )
        elif mo_hinh_goc == 'ResNet50':
            mo_hinh_co_so = ResNet50(
                input_shape=self.kich_thuoc_anh,
                include_top=False,
                weights='imagenet'
            )
        elif mo_hinh_goc == 'EfficientNetB0':
            mo_hinh_co_so = EfficientNetB0(
                input_shape=self.kich_thuoc_anh,
                include_top=False,
                weights='imagenet'
            )
        else:
            raise ValueError(f"Mô hình '{mo_hinh_goc}' không được hỗ trợ")
        
        # Đóng băng các lớp của mô hình gốc
        mo_hinh_co_so.trainable = False
        
        # Xây dựng mô hình hoàn chỉnh
        mo_hinh = models.Sequential([
            mo_hinh_co_so,
            layers.GlobalAveragePooling2D(),
            layers.BatchNormalization(),
            
            layers.Dense(512, activation='relu'),
            layers.BatchNormalization(),
            layers.Dropout(0.5),
            
            layers.Dense(256, activation='relu'),
            layers.BatchNormalization(),
            layers.Dropout(0.5),
            
            layers.Dense(self.so_lop, activation='softmax')
        ])
        
        self.mo_hinh = mo_hinh
        return mo_hinh
    
    def bien_dich_mo_hinh(self, ty_le_hoc=0.001):
        """
        Biên dịch mô hình
        
        Args:
            ty_le_hoc: Tỷ lệ học (learning rate)
        """
        if self.mo_hinh is None:
            raise ValueError("Chưa xây dựng mô hình. Hãy gọi xay_dung_mo_hinh_co_ban() hoặc xay_dung_mo_hinh_transfer_learning()")
        
        self.mo_hinh.compile(
            optimizer=keras.optimizers.Adam(learning_rate=ty_le_hoc),
            loss='categorical_crossentropy',
            metrics=['accuracy', 
                    keras.metrics.Precision(name='precision'),
                    keras.metrics.Recall(name='recall')]
        )
        
        return self.mo_hinh
    
    def lay_callbacks(self, duong_dan_luu='mo_hinh/mo_hinh_tot_nhat.h5'):
        """
        Lấy các callbacks cho quá trình huấn luyện
        
        Args:
            duong_dan_luu: Đường dẫn lưu mô hình tốt nhất
        
        Returns:
            List các callbacks
        """
        callbacks = [
            # Lưu mô hình tốt nhất
            ModelCheckpoint(
                duong_dan_luu,
                monitor='val_accuracy',
                save_best_only=True,
                mode='max',
                verbose=1
            ),
            
            # Dừng sớm nếu không cải thiện
            EarlyStopping(
                monitor='val_loss',
                patience=10,
                restore_best_weights=True,
                verbose=1
            ),
            
            # Giảm learning rate khi không cải thiện
            ReduceLROnPlateau(
                monitor='val_loss',
                factor=0.5,
                patience=5,
                min_lr=1e-7,
                verbose=1
            )
        ]
        
        return callbacks
    
    def hien_thi_thong_tin(self):
        """Hiển thị thông tin chi tiết của mô hình"""
        if self.mo_hinh is None:
            print("Chưa xây dựng mô hình")
            return
        
        print("=" * 80)
        print("THÔNG TIN MÔ HÌNH CNN PHÂN LOẠI SÂU HẠI SẦU RIÊNG")
        print("=" * 80)
        self.mo_hinh.summary()
        print("\n" + "=" * 80)
        print(f"Tổng số tham số: {self.mo_hinh.count_params():,}")
        print(f"Số lớp phân loại: {self.so_lop}")
        print(f"Kích thước ảnh đầu vào: {self.kich_thuoc_anh}")
        print("=" * 80)


def tao_tang_cuong_du_lieu():
    """
    Tạo các phép biến đổi để tăng cường dữ liệu
    
    Returns:
        ImageDataGenerator cho tăng cường dữ liệu
    """
    from tensorflow.keras.preprocessing.image import ImageDataGenerator
    
    tang_cuong = ImageDataGenerator(
        rotation_range=30,           # Xoay ảnh
        width_shift_range=0.2,       # Dịch chuyển ngang
        height_shift_range=0.2,      # Dịch chuyển dọc
        shear_range=0.2,             # Biến dạng
        zoom_range=0.2,              # Phóng to/thu nhỏ
        horizontal_flip=True,        # Lật ngang
        vertical_flip=True,          # Lật dọc
        brightness_range=[0.8, 1.2], # Thay đổi độ sáng
        fill_mode='nearest',         # Điền pixel
        rescale=1./255               # Chuẩn hóa về [0, 1]
    )
    
    return tang_cuong


def tao_bo_du_lieu_kiem_tra():
    """
    Tạo generator cho dữ liệu kiểm tra (không tăng cường)
    
    Returns:
        ImageDataGenerator cho dữ liệu kiểm tra
    """
    from tensorflow.keras.preprocessing.image import ImageDataGenerator
    
    kiem_tra = ImageDataGenerator(rescale=1./255)
    
    return kiem_tra


if __name__ == "__main__":
    # Test mô hình
    print("KIỂM TRA MÔ HÌNH CNN")
    print("=" * 80)
    
    # Tạo mô hình cơ bản
    print("\n1. Mô hình CNN Cơ bản:")
    mo_hinh_cb = MoHinhPhanLoaiSauHai(so_lop=len(ch.LOAI_SAU_HAI))
    mo_hinh_cb.xay_dung_mo_hinh_co_ban()
    mo_hinh_cb.bien_dich_mo_hinh()
    mo_hinh_cb.hien_thi_thong_tin()
    
    # Tạo mô hình Transfer Learning
    print("\n\n2. Mô hình Transfer Learning (MobileNetV2):")
    mo_hinh_tl = MoHinhPhanLoaiSauHai(so_lop=len(ch.LOAI_SAU_HAI))
    mo_hinh_tl.xay_dung_mo_hinh_transfer_learning('MobileNetV2')
    mo_hinh_tl.bien_dich_mo_hinh()
    mo_hinh_tl.hien_thi_thong_tin()

