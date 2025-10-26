"""
Module đánh giá mô hình phân loại sâu hại
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from sklearn.metrics import precision_score, recall_score, f1_score
import tensorflow as tf
from tensorflow import keras

import cau_hinh as ch
from xu_ly_du_lieu import QuanLyDuLieu


class DanhGiaMoHinh:
    """Lớp đánh giá hiệu suất mô hình"""
    
    def __init__(self, duong_dan_mo_hinh):
        """
        Khởi tạo
        
        Args:
            duong_dan_mo_hinh: Đường dẫn đến file mô hình đã huấn luyện
        """
        self.duong_dan_mo_hinh = duong_dan_mo_hinh
        self.mo_hinh = None
        self.test_generator = None
        self.y_true = None
        self.y_pred = None
        
        # Tạo thư mục kết quả
        os.makedirs(ch.DUONG_DAN_KET_QUA, exist_ok=True)
    
    def tai_mo_hinh(self):
        """Tải mô hình đã huấn luyện"""
        print(f"\nĐang tải mô hình từ: {self.duong_dan_mo_hinh}")
        
        if not os.path.exists(self.duong_dan_mo_hinh):
            raise FileNotFoundError(f"Không tìm thấy mô hình: {self.duong_dan_mo_hinh}")
        
        self.mo_hinh = keras.models.load_model(self.duong_dan_mo_hinh)
        print("✓ Đã tải mô hình thành công")
        
        return self.mo_hinh
    
    def chuan_bi_du_lieu_kiem_tra(self):
        """Chuẩn bị dữ liệu kiểm tra"""
        print("\nChuẩn bị dữ liệu kiểm tra...")
        
        qld = QuanLyDuLieu()
        _, self.test_generator = qld.tao_data_generator(ch.SO_BATCH)
        
        print(f"✓ Số batch kiểm tra: {len(self.test_generator)}")
        print(f"✓ Số mẫu kiểm tra: {self.test_generator.samples}")
    
    def du_doan(self):
        """Thực hiện dự đoán trên tập kiểm tra"""
        print("\nĐang thực hiện dự đoán...")
        
        # Dự đoán
        y_pred_proba = self.mo_hinh.predict(self.test_generator, verbose=1)
        self.y_pred = np.argmax(y_pred_proba, axis=1)
        
        # Lấy nhãn thực tế
        self.y_true = self.test_generator.classes
        
        print("✓ Hoàn thành dự đoán")
        
        return self.y_pred, self.y_true
    
    def tinh_chi_so_danh_gia(self):
        """Tính các chỉ số đánh giá"""
        if self.y_pred is None or self.y_true is None:
            self.du_doan()
        
        print("\n" + "=" * 80)
        print("CÁC CHỈ SỐ ĐÁNH GIÁ MÔ HÌNH")
        print("=" * 80)
        
        # Độ chính xác tổng thể
        accuracy = accuracy_score(self.y_true, self.y_pred)
        print(f"\n1. Độ chính xác (Accuracy): {accuracy:.4f} ({accuracy*100:.2f}%)")
        
        # Precision, Recall, F1-Score
        precision = precision_score(self.y_true, self.y_pred, average='weighted')
        recall = recall_score(self.y_true, self.y_pred, average='weighted')
        f1 = f1_score(self.y_true, self.y_pred, average='weighted')
        
        print(f"2. Precision (trung bình): {precision:.4f} ({precision*100:.2f}%)")
        print(f"3. Recall (trung bình): {recall:.4f} ({recall*100:.2f}%)")
        print(f"4. F1-Score (trung bình): {f1:.4f} ({f1*100:.2f}%)")
        
        # Báo cáo chi tiết
        print("\n" + "-" * 80)
        print("BÁO CÁO CHI TIẾT THEO TỪNG LỚP:")
        print("-" * 80)
        
        ten_lop = list(self.test_generator.class_indices.keys())
        bao_cao = classification_report(
            self.y_true, 
            self.y_pred, 
            target_names=ten_lop,
            digits=4
        )
        print(bao_cao)
        
        # Lưu báo cáo
        duong_dan_luu = os.path.join(ch.DUONG_DAN_KET_QUA, 'bao_cao_danh_gia.txt')
        with open(duong_dan_luu, 'w', encoding='utf-8') as f:
            f.write("=" * 80 + "\n")
            f.write("BÁO CÁO ĐÁNH GIÁ MÔ HÌNH PHÂN LOẠI SÂU HẠI SẦU RIÊNG\n")
            f.write("=" * 80 + "\n\n")
            f.write(f"Accuracy: {accuracy:.4f} ({accuracy*100:.2f}%)\n")
            f.write(f"Precision: {precision:.4f} ({precision*100:.2f}%)\n")
            f.write(f"Recall: {recall:.4f} ({recall*100:.2f}%)\n")
            f.write(f"F1-Score: {f1:.4f} ({f1*100:.2f}%)\n\n")
            f.write("-" * 80 + "\n")
            f.write("BÁO CÁO CHI TIẾT:\n")
            f.write("-" * 80 + "\n")
            f.write(bao_cao)
        
        print(f"\n✓ Đã lưu báo cáo vào: {duong_dan_luu}")
        
        return {
            'accuracy': accuracy,
            'precision': precision,
            'recall': recall,
            'f1_score': f1
        }
    
    def ve_ma_tran_nham_lan(self, luu_anh=True):
        """Vẽ ma trận nhầm lẫn (Confusion Matrix)"""
        if self.y_pred is None or self.y_true is None:
            self.du_doan()
        
        # Tính ma trận nhầm lẫn
        cm = confusion_matrix(self.y_true, self.y_pred)
        
        # Tạo figure
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(20, 8))
        
        ten_lop = list(self.test_generator.class_indices.keys())
        
        # Ma trận số lượng
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=ten_lop, 
                   yticklabels=ten_lop, ax=ax1, cbar_kws={'label': 'Số lượng'})
        ax1.set_title('Ma trận nhầm lẫn (Số lượng)', fontsize=14, fontweight='bold')
        ax1.set_xlabel('Dự đoán', fontsize=12)
        ax1.set_ylabel('Thực tế', fontsize=12)
        
        # Ma trận phần trăm
        cm_percent = cm.astype('float') / cm.sum(axis=1)[:, np.newaxis] * 100
        sns.heatmap(cm_percent, annot=True, fmt='.2f', cmap='YlOrRd', 
                   xticklabels=ten_lop, yticklabels=ten_lop, ax=ax2,
                   cbar_kws={'label': 'Phần trăm (%)'})
        ax2.set_title('Ma trận nhầm lẫn (Phần trăm)', fontsize=14, fontweight='bold')
        ax2.set_xlabel('Dự đoán', fontsize=12)
        ax2.set_ylabel('Thực tế', fontsize=12)
        
        plt.suptitle('MA TRẬN NHẦM LẪN', fontsize=16, fontweight='bold', y=1.00)
        plt.tight_layout()
        
        if luu_anh:
            duong_dan_luu = os.path.join(ch.DUONG_DAN_KET_QUA, 'ma_tran_nham_lan.png')
            plt.savefig(duong_dan_luu, dpi=300, bbox_inches='tight')
            print(f"✓ Đã lưu ma trận nhầm lẫn: {duong_dan_luu}")
        
        plt.show()
    
    def ve_bieu_do_chi_so(self, luu_anh=True):
        """Vẽ biểu đồ các chỉ số đánh giá"""
        if self.y_pred is None or self.y_true is None:
            self.du_doan()
        
        ten_lop = list(self.test_generator.class_indices.keys())
        
        # Tính các chỉ số cho từng lớp
        precision_per_class = precision_score(self.y_true, self.y_pred, average=None)
        recall_per_class = recall_score(self.y_true, self.y_pred, average=None)
        f1_per_class = f1_score(self.y_true, self.y_pred, average=None)
        
        # Tạo DataFrame
        df = pd.DataFrame({
            'Loại sâu hại': ten_lop,
            'Precision': precision_per_class,
            'Recall': recall_per_class,
            'F1-Score': f1_per_class
        })
        
        # Vẽ biểu đồ
        fig, ax = plt.subplots(figsize=(14, 8))
        
        x = np.arange(len(ten_lop))
        width = 0.25
        
        ax.bar(x - width, df['Precision'], width, label='Precision', color='#3498db')
        ax.bar(x, df['Recall'], width, label='Recall', color='#2ecc71')
        ax.bar(x + width, df['F1-Score'], width, label='F1-Score', color='#e74c3c')
        
        ax.set_xlabel('Loại sâu hại', fontsize=12, fontweight='bold')
        ax.set_ylabel('Giá trị', fontsize=12, fontweight='bold')
        ax.set_title('CÁC CHỈ SỐ ĐÁNH GIÁ THEO TỪNG LỚP', fontsize=14, fontweight='bold')
        ax.set_xticks(x)
        ax.set_xticklabels(ten_lop, rotation=45, ha='right')
        ax.legend()
        ax.grid(axis='y', alpha=0.3)
        ax.set_ylim([0, 1.1])
        
        plt.tight_layout()
        
        if luu_anh:
            duong_dan_luu = os.path.join(ch.DUONG_DAN_KET_QUA, 'chi_so_danh_gia.png')
            plt.savefig(duong_dan_luu, dpi=300, bbox_inches='tight')
            print(f"✓ Đã lưu biểu đồ chỉ số: {duong_dan_luu}")
        
        plt.show()
    
    def danh_gia_toan_dien(self):
        """Thực hiện đánh giá toàn diện mô hình"""
        self.tai_mo_hinh()
        self.chuan_bi_du_lieu_kiem_tra()
        self.du_doan()
        self.tinh_chi_so_danh_gia()
        self.ve_ma_tran_nham_lan()
        self.ve_bieu_do_chi_so()


if __name__ == "__main__":
    print("\n" + "=" * 80)
    print("HỆ THỐNG ĐÁNH GIÁ MÔ HÌNH PHÂN LOẠI SÂU HẠI SẦU RIÊNG")
    print("=" * 80)
    
    # Tìm mô hình mới nhất
    if os.path.exists(ch.DUONG_DAN_MO_HINH):
        danh_sach_mo_hinh = [f for f in os.listdir(ch.DUONG_DAN_MO_HINH) if f.endswith('.h5')]
        
        if danh_sach_mo_hinh:
            print("\nCác mô hình có sẵn:")
            for i, ten_mo_hinh in enumerate(danh_sach_mo_hinh, 1):
                print(f"{i}. {ten_mo_hinh}")
            
            lua_chon = input(f"\nChọn mô hình (1-{len(danh_sach_mo_hinh)}): ").strip()
            
            try:
                idx = int(lua_chon) - 1
                duong_dan_mo_hinh = os.path.join(ch.DUONG_DAN_MO_HINH, danh_sach_mo_hinh[idx])
            except:
                duong_dan_mo_hinh = os.path.join(ch.DUONG_DAN_MO_HINH, danh_sach_mo_hinh[0])
            
            # Đánh giá
            danh_gia = DanhGiaMoHinh(duong_dan_mo_hinh)
            danh_gia.danh_gia_toan_dien()
        else:
            print("\n❌ Không tìm thấy mô hình nào. Hãy huấn luyện mô hình trước.")
    else:
        print("\n❌ Thư mục mô hình không tồn tại. Hãy huấn luyện mô hình trước.")

