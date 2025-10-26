"""
Ứng dụng web phân loại sâu hại trên cây sầu riêng sử dụng Streamlit
"""

import streamlit as st
import numpy as np
import pandas as pd
from PIL import Image
import tensorflow as tf
from tensorflow import keras
import os
import cv2
import matplotlib.pyplot as plt

import cau_hinh as ch


# Cấu hình trang
st.set_page_config(
    page_title="Phân loại sâu hại sầu riêng",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS tùy chỉnh
st.markdown("""
<style>
    .main-title {
        text-align: center;
        color: #2c3e50;
        font-size: 42px;
        font-weight: bold;
        margin-bottom: 10px;
    }
    .sub-title {
        text-align: center;
        color: #7f8c8d;
        font-size: 18px;
        margin-bottom: 30px;
    }
    .info-box {
        background-color: #ecf0f1;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }
    .warning-box {
        background-color: #fff3cd;
        padding: 15px;
        border-radius: 10px;
        border-left: 5px solid #ffc107;
        margin: 10px 0;
    }
    .success-box {
        background-color: #d4edda;
        padding: 15px;
        border-radius: 10px;
        border-left: 5px solid #28a745;
        margin: 10px 0;
    }
    .danger-box {
        background-color: #f8d7da;
        padding: 15px;
        border-radius: 10px;
        border-left: 5px solid #dc3545;
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)


@st.cache_resource
def tai_mo_hinh():
    """Tải mô hình đã huấn luyện"""
    if os.path.exists(ch.DUONG_DAN_MO_HINH):
        danh_sach_mo_hinh = [f for f in os.listdir(ch.DUONG_DAN_MO_HINH) if f.endswith('.h5')]
        if danh_sach_mo_hinh:
            # Lấy mô hình mới nhất
            mo_hinh_moi_nhat = sorted(danh_sach_mo_hinh)[-1]
            duong_dan = os.path.join(ch.DUONG_DAN_MO_HINH, mo_hinh_moi_nhat)
            return keras.models.load_model(duong_dan)
    return None


def tien_xu_ly_anh(anh_upload):
    """Tiền xử lý ảnh trước khi dự đoán"""
    # Chuyển sang PIL Image nếu cần
    if not isinstance(anh_upload, Image.Image):
        anh = Image.open(anh_upload)
    else:
        anh = anh_upload
    
    # Resize
    anh = anh.resize(ch.KICH_THUOC_ANH)
    
    # Chuyển sang array và chuẩn hóa
    anh_array = np.array(anh) / 255.0
    
    # Thêm batch dimension
    anh_array = np.expand_dims(anh_array, axis=0)
    
    return anh_array


def du_doan_anh(mo_hinh, anh_array):
    """Dự đoán loại sâu hại"""
    du_doan = mo_hinh.predict(anh_array, verbose=0)
    chi_so_lop = np.argmax(du_doan[0])
    do_tin_cay = du_doan[0][chi_so_lop] * 100
    
    loai_sau = ch.LOAI_SAU_HAI[chi_so_lop]
    
    return loai_sau, do_tin_cay, du_doan[0]


def hien_thi_thong_tin_sau_hai(loai_sau):
    """Hiển thị thông tin chi tiết về sâu hại"""
    thong_tin = ch.MO_TA_SAU_HAI.get(loai_sau, {})
    
    if loai_sau == 'khoe_manh':
        st.markdown('<div class="success-box">', unsafe_allow_html=True)
        st.markdown("### ✅ CÂY KHỎE MẠNH")
        st.markdown(f"**Mô tả:** {thong_tin.get('mo_ta', 'N/A')}")
        st.markdown(f"**Dấu hiệu:** {thong_tin.get('dau_hieu', 'N/A')}")
        st.markdown('</div>', unsafe_allow_html=True)
    else:
        if thong_tin.get('muc_do_nguy_hiem') == 'Cao':
            st.markdown('<div class="danger-box">', unsafe_allow_html=True)
            st.markdown(f"### ⚠️ PHÁT HIỆN SÂU HẠI: {loai_sau.upper().replace('_', ' ')}")
        else:
            st.markdown('<div class="warning-box">', unsafe_allow_html=True)
            st.markdown(f"### ⚠️ PHÁT HIỆN SÂU HẠI: {loai_sau.upper().replace('_', ' ')}")
        
        st.markdown(f"**Tên khoa học:** {thong_tin.get('ten_khoa_hoc', 'N/A')}")
        st.markdown(f"**Mô tả:** {thong_tin.get('mo_ta', 'N/A')}")
        st.markdown(f"**Dấu hiệu:** {thong_tin.get('dau_hieu', 'N/A')}")
        st.markdown(f"**Mức độ nguy hiểm:** {thong_tin.get('muc_do_nguy_hiem', 'N/A')}")
        st.markdown('</div>', unsafe_allow_html=True)


def hien_thi_phuong_phap_phong_tru(loai_sau):
    """Hiển thị phương pháp phòng trừ"""
    st.markdown("### 🛡️ Biện pháp phòng trừ chung")
    
    bien_phap_chung = ch.BIEN_PHAP_PHONG_TRU.get('chung', [])
    for i, bien_phap in enumerate(bien_phap_chung, 1):
        st.markdown(f"{i}. {bien_phap}")
    
    if loai_sau in ch.BIEN_PHAP_PHONG_TRU:
        st.markdown(f"\n### 🎯 Biện pháp đặc hiệu cho {loai_sau.replace('_', ' ')}")
        bien_phap_dac_hieu = ch.BIEN_PHAP_PHONG_TRU[loai_sau]
        for i, bien_phap in enumerate(bien_phap_dac_hieu, 1):
            st.markdown(f"{i}. {bien_phap}")


def hien_thi_thuoc_tru_sau(loai_sau):
    """Hiển thị thông tin thuốc trừ sâu"""
    if loai_sau not in ch.THUOC_TRU_SAU:
        return
    
    st.markdown("### 💊 Thuốc trừ sâu khuyến nghị")
    
    danh_sach_thuoc = ch.THUOC_TRU_SAU[loai_sau]
    
    for i, thuoc in enumerate(danh_sach_thuoc, 1):
        with st.expander(f"🔹 {thuoc['ten_thuoc']}"):
            st.markdown(f"**Liều lượng:** {thuoc['lieu_luong']}")
            st.markdown(f"**Cách dùng:** {thuoc['cach_dung']}")
            st.markdown(f"**Lưu ý:** {thuoc['luu_y']}")


def trang_chu():
    """Trang chủ - Phân loại sâu hại"""
    st.markdown('<h1 class="main-title">🌿 HỆ THỐNG PHÂN LOẠI SÂU HẠI SẦU RIÊNG</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-title">Ứng dụng AI để phát hiện và phân loại sâu hại trên cây sầu riêng</p>', unsafe_allow_html=True)
    
    # Tải mô hình
    mo_hinh = tai_mo_hinh()
    
    if mo_hinh is None:
        st.error("❌ Không tìm thấy mô hình. Vui lòng huấn luyện mô hình trước.")
        return
    
    st.success("✅ Đã tải mô hình thành công!")
    
    # Upload ảnh
    st.markdown("### 📤 Tải ảnh lên")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        anh_upload = st.file_uploader(
            "Chọn ảnh lá sầu riêng cần phân tích",
            type=['jpg', 'jpeg', 'png'],
            help="Hỗ trợ định dạng: JPG, JPEG, PNG"
        )
    
    with col2:
        st.markdown("**Hướng dẫn chụp ảnh:**")
        st.markdown("- Chụp ảnh rõ nét, đủ ánh sáng")
        st.markdown("- Lá sầu riêng chiếm phần lớn trong khung hình")
        st.markdown("- Tránh chụp mờ, tối hoặc quá sáng")
        st.markdown("- Có thể chụp nhiều lá cùng lúc")
    
    if anh_upload is not None:
        st.markdown("---")
        
        # Hiển thị ảnh
        anh_goc = Image.open(anh_upload)
        
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.image(anh_goc, caption="Ảnh đã tải lên", use_container_width=True)
        
        # Nút phân tích
        if st.button("🔍 Phân tích ảnh", use_container_width=True, type="primary"):
            with st.spinner("Đang phân tích..."):
                # Tiền xử lý
                anh_xu_ly = tien_xu_ly_anh(anh_upload)
                
                # Dự đoán
                loai_sau, do_tin_cay, xac_suat = du_doan_anh(mo_hinh, anh_xu_ly)
                
                st.markdown("---")
                
                # Kết quả dự đoán
                st.markdown("## 📊 KẾT QUẢ PHÂN TÍCH")
                
                col1, col2 = st.columns([1, 1])
                
                with col1:
                    # Thông tin chính
                    st.markdown('<div class="info-box">', unsafe_allow_html=True)
                    st.markdown(f"### Kết quả: **{loai_sau.replace('_', ' ').upper()}**")
                    st.markdown(f"### Độ tin cậy: **{do_tin_cay:.2f}%**")
                    st.markdown('</div>', unsafe_allow_html=True)
                    
                    # Biểu đồ xác suất
                    st.markdown("### 📈 Phân bố xác suất")
                    df_xac_suat = pd.DataFrame({
                        'Loại': ch.LOAI_SAU_HAI,
                        'Xác suất (%)': xac_suat * 100
                    }).sort_values('Xác suất (%)', ascending=True)
                    
                    fig, ax = plt.subplots(figsize=(10, 6))
                    colors = ['#e74c3c' if loai == loai_sau else '#3498db' for loai in df_xac_suat['Loại']]
                    ax.barh(df_xac_suat['Loại'], df_xac_suat['Xác suất (%)'], color=colors)
                    ax.set_xlabel('Xác suất (%)', fontsize=12)
                    ax.set_title('Xác suất cho từng loại sâu hại', fontsize=14, fontweight='bold')
                    ax.grid(axis='x', alpha=0.3)
                    plt.tight_layout()
                    st.pyplot(fig)
                
                with col2:
                    # Thông tin chi tiết
                    hien_thi_thong_tin_sau_hai(loai_sau)
                
                # Phương pháp phòng trừ và thuốc trừ sâu
                if loai_sau != 'khoe_manh':
                    st.markdown("---")
                    st.markdown("## 🔧 HƯỚNG DẪN PHÒNG TRỪ VÀ XỬ LÝ")
                    
                    tab1, tab2 = st.tabs(["💊 Thuốc trừ sâu", "🛡️ Biện pháp phòng trừ"])
                    
                    with tab1:
                        hien_thi_thuoc_tru_sau(loai_sau)
                    
                    with tab2:
                        hien_thi_phuong_phap_phong_tru(loai_sau)


def trang_thong_tin():
    """Trang thông tin về các loại sâu hại"""
    st.markdown('<h1 class="main-title">📚 THÔNG TIN VỀ SÂU HẠI SẦU RIÊNG</h1>', unsafe_allow_html=True)
    
    st.markdown("""
    Dưới đây là thông tin chi tiết về các loại sâu hại phổ biến trên cây sầu riêng 
    mà hệ thống có thể nhận diện:
    """)
    
    for loai in ch.LOAI_SAU_HAI:
        st.markdown("---")
        thong_tin = ch.MO_TA_SAU_HAI.get(loai, {})
        
        with st.expander(f"### {loai.replace('_', ' ').upper()}", expanded=False):
            col1, col2 = st.columns([2, 1])
            
            with col1:
                st.markdown(f"**Tên khoa học:** {thong_tin.get('ten_khoa_hoc', 'N/A')}")
                st.markdown(f"**Mô tả:** {thong_tin.get('mo_ta', 'N/A')}")
                st.markdown(f"**Dấu hiệu:** {thong_tin.get('dau_hieu', 'N/A')}")
                st.markdown(f"**Mức độ nguy hiểm:** {thong_tin.get('muc_do_nguy_hiem', 'N/A')}")
            
            with col2:
                if thong_tin.get('muc_do_nguy_hiem') == 'Cao':
                    st.error(f"⚠️ Nguy hiểm cao")
                elif thong_tin.get('muc_do_nguy_hiem') == 'Trung bình':
                    st.warning(f"⚠️ Nguy hiểm trung bình")
                else:
                    st.success(f"✅ Không nguy hiểm")


def trang_huong_dan():
    """Trang hướng dẫn sử dụng"""
    st.markdown('<h1 class="main-title">📖 HƯỚNG DẪN SỬ DỤNG</h1>', unsafe_allow_html=True)
    
    st.markdown("""
    ## 🎯 Giới thiệu
    
    Ứng dụng **Phân loại sâu hại sầu riêng** sử dụng công nghệ trí tuệ nhân tạo (AI) 
    và học sâu (Deep Learning) để tự động nhận diện và phân loại các loại sâu hại 
    trên cây sầu riêng.
    
    ## 🚀 Cách sử dụng
    
    ### Bước 1: Chụp/Chọn ảnh
    - Chụp ảnh lá sầu riêng có dấu hiệu bị sâu hại
    - Đảm bảo ảnh rõ nét, đủ ánh sáng
    - Lá sầu riêng nên chiếm phần lớn trong khung hình
    
    ### Bước 2: Tải ảnh lên
    - Vào trang "🏠 Trang chủ"
    - Nhấn nút "Browse files" để chọn ảnh từ thiết bị
    - Hỗ trợ định dạng: JPG, JPEG, PNG
    
    ### Bước 3: Phân tích
    - Nhấn nút "🔍 Phân tích ảnh"
    - Hệ thống sẽ tự động phân tích và đưa ra kết quả
    
    ### Bước 4: Xem kết quả
    - Xem loại sâu hại được phát hiện
    - Xem độ tin cậy của dự đoán
    - Xem thông tin chi tiết về sâu hại
    - Xem hướng dẫn phòng trừ và thuốc trừ sâu
    
    ## 🔬 Công nghệ sử dụng
    
    - **Mô hình:** Convolutional Neural Network (CNN)
    - **Framework:** TensorFlow/Keras
    - **Giao diện:** Streamlit
    - **Ngôn ngữ:** Python
    
    ## ⚠️ Lưu ý
    
    - Kết quả chỉ mang tính chất tham khảo
    - Nên kết hợp với kiến thức chuyên môn để đưa ra quyết định cuối cùng
    - Tuân thủ hướng dẫn sử dụng thuốc trừ sâu an toàn
    """)


def main():
    """Hàm chính"""
    
    # Sidebar
    st.sidebar.title("📋 MENU")
    
    trang = st.sidebar.radio(
        "Chọn trang:",
        ["🏠 Trang chủ", "📚 Thông tin sâu hại", "📖 Hướng dẫn"],
        label_visibility="collapsed"
    )
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("### ℹ️ Thông tin")
    st.sidebar.info("""
    **Ứng dụng phân loại sâu hại sầu riêng**
    
    Phiên bản: 1.0.0
    
    Phát triển bằng AI & Deep Learning
    """)
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 📞 Liên hệ")
    st.sidebar.markdown("Email: support@example.com")
    st.sidebar.markdown("Hotline: 0123-456-789")
    
    # Hiển thị trang tương ứng
    if trang == "🏠 Trang chủ":
        trang_chu()
    elif trang == "📚 Thông tin sâu hại":
        trang_thong_tin()
    elif trang == "📖 Hướng dẫn":
        trang_huong_dan()


if __name__ == "__main__":
    main()

