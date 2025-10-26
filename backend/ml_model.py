"""
Module xử lý Machine Learning Model
"""

import os
import sys
import numpy as np
from PIL import Image
import tensorflow as tf
from tensorflow import keras
from typing import Dict, Tuple
import json

# Thêm thư mục gốc vào path để import cau_hinh
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import cau_hinh as ch

from config import settings


class MLModelService:
    """Service xử lý ML Model"""
    
    def __init__(self):
        self.model = None
        self.model_loaded = False
        self.class_names = ch.LOAI_SAU_HAI
        
    def load_model(self):
        """Tải mô hình"""
        if self.model_loaded:
            return
        
        model_path = settings.MODEL_PATH
        
        if not os.path.exists(model_path):
            # Tìm mô hình mới nhất trong thư mục
            model_dir = os.path.dirname(model_path)
            if os.path.exists(model_dir):
                models = [f for f in os.listdir(model_dir) if f.endswith('.h5')]
                if models:
                    model_path = os.path.join(model_dir, sorted(models)[-1])
        
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Không tìm thấy mô hình tại: {model_path}")
        
        print(f"Đang tải mô hình từ: {model_path}")
        self.model = keras.models.load_model(model_path)
        self.model_loaded = True
        print("✓ Đã tải mô hình thành công")
    
    def preprocess_image(self, image_path: str) -> np.ndarray:
        """
        Tiền xử lý ảnh
        
        Args:
            image_path: Đường dẫn đến ảnh
            
        Returns:
            Mảng numpy đã được xử lý
        """
        # Đọc ảnh
        image = Image.open(image_path)
        
        # Resize
        image = image.resize(ch.KICH_THUOC_ANH)
        
        # Chuyển sang RGB nếu cần
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        # Chuyển sang array và chuẩn hóa
        image_array = np.array(image) / 255.0
        
        # Thêm batch dimension
        image_array = np.expand_dims(image_array, axis=0)
        
        return image_array
    
    def predict(self, image_path: str) -> Dict:
        """
        Dự đoán loại sâu hại
        
        Args:
            image_path: Đường dẫn đến ảnh
            
        Returns:
            Dictionary chứa kết quả dự đoán
        """
        # Tải mô hình nếu chưa tải
        if not self.model_loaded:
            self.load_model()
        
        # Tiền xử lý ảnh
        image_array = self.preprocess_image(image_path)
        
        # Dự đoán
        predictions = self.model.predict(image_array, verbose=0)
        
        # Lấy kết quả
        class_index = np.argmax(predictions[0])
        confidence = float(predictions[0][class_index] * 100)
        pest_type = self.class_names[class_index]
        
        # Tạo dictionary xác suất cho tất cả các lớp
        all_probabilities = {
            self.class_names[i]: float(predictions[0][i] * 100)
            for i in range(len(self.class_names))
        }
        
        # Lấy thông tin chi tiết
        pest_info = ch.MO_TA_SAU_HAI.get(pest_type, {})
        pesticides = ch.THUOC_TRU_SAU.get(pest_type, [])
        prevention_methods = ch.BIEN_PHAP_PHONG_TRU.get(pest_type, [])
        
        result = {
            'pest_type': pest_type,
            'confidence': confidence,
            'all_probabilities': all_probabilities,
            'pest_info': pest_info,
            'pesticides': pesticides,
            'prevention_methods': prevention_methods
        }
        
        return result
    
    def batch_predict(self, image_paths: list) -> list:
        """
        Dự đoán nhiều ảnh
        
        Args:
            image_paths: Danh sách đường dẫn ảnh
            
        Returns:
            Danh sách kết quả dự đoán
        """
        results = []
        for image_path in image_paths:
            try:
                result = self.predict(image_path)
                results.append(result)
            except Exception as e:
                results.append({
                    'error': str(e),
                    'image_path': image_path
                })
        
        return results


# Singleton instance
ml_service = MLModelService()

