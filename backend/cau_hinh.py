"""
Cấu hình cho ứng dụng phân loại sâu hại trên cây sầu riêng
"""

import os

# Đường dẫn dữ liệu
DUONG_DAN_DU_LIEU = 'du_lieu'
DUONG_DAN_ANH_HUAN_LUYEN = os.path.join(DUONG_DAN_DU_LIEU, 'huan_luyen')
DUONG_DAN_ANH_KIEM_TRA = os.path.join(DUONG_DAN_DU_LIEU, 'kiem_tra')
DUONG_DAN_MO_HINH = 'mo_hinh'
DUONG_DAN_KET_QUA = 'ket_qua'

# Tham số mô hình
KICH_THUOC_ANH = (224, 224)
SO_BATCH = 32
SO_EPOCH = 50
TY_LE_HOC = 0.001
TY_LE_DROPOUT = 0.5

# Các loại sâu hại trên cây sầu riêng
LOAI_SAU_HAI = [
    'sau_duc_trai',
    'sau_don_la',
    'trich_cay',
    'bo_xanh',
    'sau_cuon_la',
    'khoe_manh'  # Lá khỏe mạnh (không bị sâu hại)
]

# Mô tả chi tiết từng loại sâu hại
MO_TA_SAU_HAI = {
    'sau_duc_trai': {
        'ten_khoa_hoc': 'Phytophthora palmivora',
        'mo_ta': 'Sâu đục trái sầu riêng, gây hại nghiêm trọng làm trái bị thối và rụng non',
        'dau_hieu': 'Trái có lỗ đen nhỏ, mủ chảy ra, thịt trái bị nâu đen',
        'muc_do_nguy_hiem': 'Cao'
    },
    'sau_don_la': {
        'ten_khoa_hoc': 'Helopeltis spp.',
        'mo_ta': 'Bọ đốt cành và trái, gây hại lá, cành non và trái non',
        'dau_hieu': 'Lá có đốm nâu, cháy rìa, lá bị khô và rụng',
        'muc_do_nguy_hiem': 'Trung bình'
    },
    'trich_cay': {
        'ten_khoa_hoc': 'Tetranychus spp.',
        'mo_ta': 'Nhện đỏ hút nhựa lá, gây ra đốm vàng và khô lá',
        'dau_hieu': 'Lá có đốm vàng nhỏ, lá bị khô, có mạng nhện mỏng',
        'muc_do_nguy_hiem': 'Trung bình'
    },
    'bo_xanh': {
        'ten_khoa_hoc': 'Rhynchocoris spp.',
        'mo_ta': 'Bọ xít hút nhựa cây, gây héo lá và chậm phát triển',
        'dau_hieu': 'Lá bị biến dạng, vàng úa, cây sinh trưởng kém',
        'muc_do_nguy_hiem': 'Trung bình'
    },
    'sau_cuon_la': {
        'ten_khoa_hoc': 'Orthaga exvinacea',
        'mo_ta': 'Sâu cuốn lá sầu riêng, ăn lá non và làm lá cuốn lại',
        'dau_hieu': 'Lá bị cuộn lại, bên trong có sâu, lá bị thủng',
        'muc_do_nguy_hiem': 'Cao'
    },
    'khoe_manh': {
        'ten_khoa_hoc': 'N/A',
        'mo_ta': 'Lá sầu riêng khỏe mạnh, không bị sâu bệnh',
        'dau_hieu': 'Lá xanh tươi, không có vết bệnh',
        'muc_do_nguy_hiem': 'Không'
    }
}

# Thuốc trừ sâu cho từng loại sâu hại
THUOC_TRU_SAU = {
    'sau_duc_trai': [
        {
            'ten_thuoc': 'Imidacloprid 25% WP',
            'lieu_luong': '20-25g/20 lít nước',
            'cach_dung': 'Phun lên trái và tán lá 2-3 lần, cách 7-10 ngày',
            'luu_y': 'Phun vào sáng sớm hoặc chiều mát. Ngừng phun trước thu hoạch 15 ngày'
        },
        {
            'ten_thuoc': 'Abamectin 1.8% EC',
            'lieu_luong': '15-20ml/20 lít nước',
            'cach_dung': 'Phun đều lên tán lá và trái',
            'luu_y': 'Luân phiên với thuốc khác để tránh kháng thuốc'
        },
        {
            'ten_thuoc': 'Lambda-cyhalothrin 2.5% EC',
            'lieu_luong': '20ml/20 lít nước',
            'cach_dung': 'Phun khi phát hiện sâu hại',
            'luu_y': 'Không phun khi trời mưa hoặc gió lớn'
        }
    ],
    'sau_don_la': [
        {
            'ten_thuoc': 'Thiamethoxam 25% WG',
            'lieu_luong': '10-15g/20 lít nước',
            'cach_dung': 'Phun đều lên lá và cành non',
            'luu_y': 'Phun 2-3 lần, cách 7 ngày'
        },
        {
            'ten_thuoc': 'Acetamiprid 20% SP',
            'lieu_luong': '10g/20 lít nước',
            'cach_dung': 'Phun vào buổi sáng sớm',
            'luu_y': 'Tránh phun khi nhiệt độ cao'
        }
    ],
    'trich_cay': [
        {
            'ten_thuoc': 'Abamectin 1.8% EC',
            'lieu_luong': '20ml/20 lít nước',
            'cach_dung': 'Phun đều mặt dưới lá',
            'luu_y': 'Phun 2-3 lần, cách 7-10 ngày'
        },
        {
            'ten_thuoc': 'Spiromesifen 24% SC',
            'lieu_luong': '15ml/20 lít nước',
            'cach_dung': 'Phun khi phát hiện nhện đỏ',
            'luu_y': 'Đặc hiệu với nhện đỏ'
        }
    ],
    'bo_xanh': [
        {
            'ten_thuoc': 'Imidacloprid 25% WP',
            'lieu_luong': '20g/20 lít nước',
            'cach_dung': 'Phun lên lá và thân cây',
            'luu_y': 'Phun 2 lần, cách 10 ngày'
        },
        {
            'ten_thuoc': 'Deltamethrin 2.5% EC',
            'lieu_luong': '20ml/20 lít nước',
            'cach_dung': 'Phun đều toàn bộ tán lá',
            'luu_y': 'Hiệu quả cao với bọ xít'
        }
    ],
    'sau_cuon_la': [
        {
            'ten_thuoc': 'Chlorpyrifos 40% EC',
            'lieu_luong': '30ml/20 lít nước',
            'cach_dung': 'Phun vào tán lá, đặc biệt lá non',
            'luu_y': 'Phun khi sâu còn nhỏ, chưa cuốn lá'
        },
        {
            'ten_thuoc': 'Cypermethrin 10% EC',
            'lieu_luong': '20ml/20 lít nước',
            'cach_dung': 'Phun 2-3 lần, cách 7 ngày',
            'luu_y': 'Phun đều cả mặt trên và dưới lá'
        }
    ],
    'khoe_manh': [
        {
            'ten_thuoc': 'Không cần thuốc',
            'lieu_luong': 'N/A',
            'cach_dung': 'Tiếp tục chăm sóc và theo dõi',
            'luu_y': 'Bón phân đầy đủ, tưới nước hợp lý để cây khỏe mạnh'
        }
    ]
}

# Biện pháp phòng trừ tổng hợp
BIEN_PHAP_PHONG_TRU = {
    'chung': [
        'Thường xuyên kiểm tra vườn cây, phát hiện sớm sâu hại',
        'Cắt tỉa cành bệnh, lá vàng để tăng thông thoáng',
        'Vệ sinh vườn cây, thu gom lá rụng, trái hỏng',
        'Bón phân cân đối NPK để cây khỏe',
        'Tưới nước đầy đủ, tránh úng ngập',
        'Sử dụng bẫy đèn, bẫy mùi để bắt côn trùng'
    ],
    'sau_duc_trai': [
        'Bọc trái khi trái còn nhỏ bằng túi ni lông',
        'Thu gom và tiêu hủy trái bị nhiễm',
        'Phun thuốc phòng bệnh định kỳ'
    ],
    'sau_don_la': [
        'Loại bỏ cành lá bị bệnh',
        'Tránh bón phân đạm quá nhiều'
    ],
    'trich_cay': [
        'Tăng độ ẩm xung quanh cây',
        'Phun nước rửa sạch nhện đỏ'
    ],
    'bo_xanh': [
        'Dùng bẫy màu vàng để bắt bọ',
        'Trồng cây xen canh để đuổi bọ'
    ],
    'sau_cuon_la': [
        'Thu gom lá cuốn có sâu và tiêu hủy',
        'Sử dụng kẻ thù tự nhiên như ong ký sinh'
    ]
}

