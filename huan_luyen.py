"""
Script huấn luyện mô hình phân loại sâu hại
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import json

import tensorflow as tf
from tensorflow import keras

import cau_hinh as ch
from mo_hinh_cnn import MoHinhPhanLoaiSauHai, tao_tang_cuong_du_lieu, tao_bo_du_lieu_kiem_tra
from xu_ly_du_lieu import QuanLyDuLieu


class HuanLuyenMoHinh:
    """Lớp quản lý quá trình huấn luyện mô hình"""
    
    def __init__(self, loai_mo_hinh='transfer_learning', ten_mo_hinh_goc='MobileNetV2'):
        """
        Khởi tạo
        
        Args:
            loai_mo_hinh: 'co_ban' hoặc 'transfer_learning'
            ten_mo_hinh_goc: Tên mô hình gốc nếu dùng transfer learning
        """
        self.loai_mo_hinh = loai_mo_hinh
        self.ten_mo_hinh_goc = ten_mo_hinh_goc
        self.mo_hinh = None
        self.lich_su = None
        self.train_generator = None
        self.test_generator = None
        
        # Tạo thư mục lưu kết quả
        os.makedirs(ch.DUONG_DAN_MO_HINH, exist_ok=True)
        os.makedirs(ch.DUONG_DAN_KET_QUA, exist_ok=True)
    
    def chuan_bi_du_lieu(self):
        """Chuẩn bị dữ liệu huấn luyện"""
        print("\n" + "=" * 80)
        print("CHUẨN BỊ DỮ LIỆU")
        print("=" * 80)
        
        qld = QuanLyDuLieu()
        self.train_generator, self.test_generator = qld.tao_data_generator(ch.SO_BATCH)
        
        print(f"\n✓ Đã tạo data generator")
        print(f"  - Số batch huấn luyện: {len(self.train_generator)}")
        print(f"  - Số batch kiểm tra: {len(self.test_generator)}")
        print(f"  - Số lớp: {self.train_generator.num_classes}")
        print(f"  - Tên các lớp: {list(self.train_generator.class_indices.keys())}")
    
    def xay_dung_mo_hinh(self):
        """Xây dựng và biên dịch mô hình"""
        print("\n" + "=" * 80)
        print("XÂY DỰNG MÔ HÌNH")
        print("=" * 80)
        
        mo_hinh_obj = MoHinhPhanLoaiSauHai(
            so_lop=len(ch.LOAI_SAU_HAI),
            kich_thuoc_anh=(*ch.KICH_THUOC_ANH, 3)
        )
        
        if self.loai_mo_hinh == 'co_ban':
            print("\nSử dụng mô hình CNN cơ bản")
            mo_hinh_obj.xay_dung_mo_hinh_co_ban()
        else:
            print(f"\nSử dụng Transfer Learning với {self.ten_mo_hinh_goc}")
            mo_hinh_obj.xay_dung_mo_hinh_transfer_learning(self.ten_mo_hinh_goc)
        
        mo_hinh_obj.bien_dich_mo_hinh(ty_le_hoc=ch.TY_LE_HOC)
        self.mo_hinh = mo_hinh_obj.mo_hinh
        
        mo_hinh_obj.hien_thi_thong_tin()
    
    def huan_luyen(self, so_epoch=ch.SO_EPOCH):
        """
        Huấn luyện mô hình
        
        Args:
            so_epoch: Số epoch huấn luyện
        """
        print("\n" + "=" * 80)
        print("BẮT ĐẦU HUẤN LUYỆN")
        print("=" * 80)
        print(f"Số epoch: {so_epoch}")
        print(f"Batch size: {ch.SO_BATCH}")
        print(f"Learning rate: {ch.TY_LE_HOC}")
        print("=" * 80 + "\n")
        
        # Tạo tên file lưu mô hình
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        ten_file_mo_hinh = f"mo_hinh_{self.loai_mo_hinh}_{timestamp}.h5"
        duong_dan_luu = os.path.join(ch.DUONG_DAN_MO_HINH, ten_file_mo_hinh)
        
        # Lấy callbacks
        mo_hinh_obj = MoHinhPhanLoaiSauHai()
        mo_hinh_obj.mo_hinh = self.mo_hinh
        callbacks = mo_hinh_obj.lay_callbacks(duong_dan_luu)
        
        # Huấn luyện
        self.lich_su = self.mo_hinh.fit(
            self.train_generator,
            epochs=so_epoch,
            validation_data=self.test_generator,
            callbacks=callbacks,
            verbose=1
        )
        
        print("\n" + "=" * 80)
        print("✓ HOÀN THÀNH HUẤN LUYỆN")
        print("=" * 80)
        
        # Lưu lịch sử huấn luyện
        self.luu_lich_su_huan_luyen(timestamp)
        
        return self.lich_su
    
    def luu_lich_su_huan_luyen(self, timestamp):
        """Lưu lịch sử huấn luyện"""
        # Lưu thành file JSON
        lich_su_dict = {key: [float(val) for val in values] 
                       for key, values in self.lich_su.history.items()}
        
        ten_file_json = f"lich_su_{self.loai_mo_hinh}_{timestamp}.json"
        duong_dan_json = os.path.join(ch.DUONG_DAN_KET_QUA, ten_file_json)
        
        with open(duong_dan_json, 'w', encoding='utf-8') as f:
            json.dump(lich_su_dict, f, indent=4, ensure_ascii=False)
        
        print(f"✓ Đã lưu lịch sử huấn luyện: {duong_dan_json}")
    
    def ve_bieu_do_huan_luyen(self):
        """Vẽ biểu đồ quá trình huấn luyện"""
        if self.lich_su is None:
            print("Chưa có lịch sử huấn luyện")
            return
        
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        
        # Độ chính xác
        axes[0, 0].plot(self.lich_su.history['accuracy'], label='Huấn luyện', linewidth=2)
        axes[0, 0].plot(self.lich_su.history['val_accuracy'], label='Kiểm tra', linewidth=2)
        axes[0, 0].set_title('Độ chính xác (Accuracy)', fontsize=14, fontweight='bold')
        axes[0, 0].set_xlabel('Epoch')
        axes[0, 0].set_ylabel('Accuracy')
        axes[0, 0].legend()
        axes[0, 0].grid(True, alpha=0.3)
        
        # Loss
        axes[0, 1].plot(self.lich_su.history['loss'], label='Huấn luyện', linewidth=2)
        axes[0, 1].plot(self.lich_su.history['val_loss'], label='Kiểm tra', linewidth=2)
        axes[0, 1].set_title('Hàm mất mát (Loss)', fontsize=14, fontweight='bold')
        axes[0, 1].set_xlabel('Epoch')
        axes[0, 1].set_ylabel('Loss')
        axes[0, 1].legend()
        axes[0, 1].grid(True, alpha=0.3)
        
        # Precision
        if 'precision' in self.lich_su.history:
            axes[1, 0].plot(self.lich_su.history['precision'], label='Huấn luyện', linewidth=2)
            axes[1, 0].plot(self.lich_su.history['val_precision'], label='Kiểm tra', linewidth=2)
            axes[1, 0].set_title('Precision', fontsize=14, fontweight='bold')
            axes[1, 0].set_xlabel('Epoch')
            axes[1, 0].set_ylabel('Precision')
            axes[1, 0].legend()
            axes[1, 0].grid(True, alpha=0.3)
        
        # Recall
        if 'recall' in self.lich_su.history:
            axes[1, 1].plot(self.lich_su.history['recall'], label='Huấn luyện', linewidth=2)
            axes[1, 1].plot(self.lich_su.history['val_recall'], label='Kiểm tra', linewidth=2)
            axes[1, 1].set_title('Recall', fontsize=14, fontweight='bold')
            axes[1, 1].set_xlabel('Epoch')
            axes[1, 1].set_ylabel('Recall')
            axes[1, 1].legend()
            axes[1, 1].grid(True, alpha=0.3)
        
        plt.suptitle('QUÁN TRÌNH HUẤN LUYỆN MÔ HÌNH', fontsize=16, fontweight='bold', y=1.00)
        plt.tight_layout()
        
        # Lưu ảnh
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        duong_dan_luu = os.path.join(ch.DUONG_DAN_KET_QUA, f'bieu_do_huan_luyen_{timestamp}.png')
        plt.savefig(duong_dan_luu, dpi=300, bbox_inches='tight')
        print(f"✓ Đã lưu biểu đồ: {duong_dan_luu}")
        
        plt.show()
    
    def huan_luyen_day_du(self, so_epoch=ch.SO_EPOCH):
        """Thực hiện toàn bộ quy trình huấn luyện"""
        self.chuan_bi_du_lieu()
        self.xay_dung_mo_hinh()
        self.huan_luyen(so_epoch)
        self.ve_bieu_do_huan_luyen()


if __name__ == "__main__":
    print("\n" + "=" * 80)
    print("HỆ THỐNG HUẤN LUYỆN MÔ HÌNH PHÂN LOẠI SÂU HẠI SẦU RIÊNG")
    print("=" * 80)
    
    # Tùy chọn
    print("\nChọn loại mô hình:")
    print("1. Mô hình CNN cơ bản")
    print("2. Transfer Learning với MobileNetV2 (Khuyến nghị)")
    print("3. Transfer Learning với ResNet50")
    print("4. Transfer Learning với EfficientNetB0")
    
    lua_chon = input("\nNhập lựa chọn (1-4) [mặc định: 2]: ").strip() or "2"
    
    if lua_chon == "1":
        trainer = HuanLuyenMoHinh(loai_mo_hinh='co_ban')
    elif lua_chon == "2":
        trainer = HuanLuyenMoHinh(loai_mo_hinh='transfer_learning', ten_mo_hinh_goc='MobileNetV2')
    elif lua_chon == "3":
        trainer = HuanLuyenMoHinh(loai_mo_hinh='transfer_learning', ten_mo_hinh_goc='ResNet50')
    elif lua_chon == "4":
        trainer = HuanLuyenMoHinh(loai_mo_hinh='transfer_learning', ten_mo_hinh_goc='EfficientNetB0')
    else:
        print("Lựa chọn không hợp lệ, sử dụng MobileNetV2")
        trainer = HuanLuyenMoHinh(loai_mo_hinh='transfer_learning', ten_mo_hinh_goc='MobileNetV2')
    
    # Bắt đầu huấn luyện
    trainer.huan_luyen_day_du(so_epoch=ch.SO_EPOCH)

