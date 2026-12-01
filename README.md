# Phân tích và Trực quan hóa Mối quan hệ giữa Tăng trưởng Kinh tế, Lạm phát và Thị trường Lao động (2010–2023)

Đồ án sử dụng bộ dữ liệu *Global Economic Indicators (2010–2025) – World Bank* (nguồn tải: Kaggle) và lọc phạm vi phân tích chuẩn **2010–2023**.

## Cấu trúc thư mục quy ước

```text
.
├── QUY_UOC.md                            # Tài liệu quy ước chung bắt buộc
├── README.md                             # Tổng quan dự án và hướng dẫn chạy
├── requirements.txt                      # Danh sách thư viện Python
├── data/
│   ├── raw/
│   │   └── world_bank_data_2025.csv      # Dữ liệu gốc
│   └── processed/
│       └── world_bank_2010_2023.csv      # Dữ liệu chuẩn (3.038 dòng × 16 cột, 2010–2023)
├── notebooks/
│   ├── TV1_data_quality.ipynb            # [Hoàn thành] Khảo sát, lọc, chất lượng dữ liệu & missing
│   ├── TV2_descriptive_statistics.ipynb  # [TV2] Thống kê mô tả, phân phối, ngoại lệ, bản đồ
│   ├── TV3_relationship_analysis.ipynb   # [TV3] Tương quan Pearson/Spearman, 2 User Stories
│   └── TV4_time_series_analysis.ipynb    # [TV4] Chuỗi thời gian, 3 giai đoạn, độ bất định
├── app/
│   └── dashboard.py                      # [TV5] Dashboard tương tác Streamlit + Plotly
├── outputs/
│   ├── tables/                           # Các bảng kết quả CSV dùng cho báo cáo & kiểm thử
│   └── figures/                          # Các biểu đồ PNG chất lượng cao (300 DPI)
└── report/
    ├── sections/                         # Các file báo cáo Word từng thành viên
    └── final_report.docx                 # [TV2] Báo cáo tổng hợp cuối cùng
```

## Hướng dẫn bắt đầu nhanh

1. **Cài đặt thư viện:**
   ```bash
   pip install -r requirements.txt
   ```
2. **Đọc quy ước chung trước khi code:** Xem chi tiết tại [QUY_UOC.md](QUY_UOC.md).
3. **Đọc đúng file dữ liệu chuẩn  của nhóm:**
   ```python
   import pandas as pd

   # Lưu ý: giữ country_id không bị nhận nhầm 'NA' (Namibia) nếu có thao tác viết hoa mã ISO
   df = pd.read_csv(
       "data/processed/world_bank_2010_2023.csv",
       keep_default_na=True,
       na_values=[""],
   )
   ```
   *(Mã `country_id` trong file chuẩn đang là chữ thường 2 ký tự, ví dụ Namibia = `na`, nên đọc mặc định bằng `pd.read_csv("data/processed/world_bank_2010_2023.csv")` vẫn giữ nguyên `'na'`; tuy nhiên cần lưu ý khi chuyển sang chữ hoa `NA` cho ISO-2.)*

## Trạng thái tiến độ

- [x] **Giai đoạn 0:** Chốt quy ước chung, cấu trúc thư mục, tên file và quy tắc xử lý dữ liệu (`QUY_UOC.md`).
- [ ] **Giai đoạn 1 (TV1):** Hoàn thành `notebooks/TV1_data_quality.ipynb`, bàn giao `data/processed/world_bank_2010_2023.csv`, bảng chất lượng, từ điển dữ liệu, bảng kiểm tra `country_id` cho TV2 và 2 biểu đồ missingness.
- [ ] **Giai đoạn 2 (TV2, TV3, TV4, TV5):** Phân tích song song và dựng khung dashboard.
- [ ] **Giai đoạn 3–5:** Kiểm tra chéo, tích hợp, kiểm thử và hoàn thiện báo cáo cuối.