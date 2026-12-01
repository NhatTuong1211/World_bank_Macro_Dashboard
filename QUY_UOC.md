# GIAI ĐOẠN 0 — QUY ƯỚC CHUNG BẮT BUỘC CỦA NHÓM

> **Đề tài:** *Phân tích và trực quan hóa mối quan hệ giữa tăng trưởng kinh tế, lạm phát và thị trường lao động tại các quốc gia trên thế giới giai đoạn 2010–2023*  
> **Trạng thái:** Đã chốt quy ước để làm cơ sở triển khai Giai đoạn 1 – 5.

---

## 1. Thông tin chung, Nguồn dữ liệu & Câu hỏi nghiên cứu

| Hạng mục | Quy ước thống nhất |
| :--- | :--- |
| **Nguồn dữ liệu gốc** | Global Economic Indicators (2010–2025) – World Bank (tải từ Kaggle) |
| **URL nguồn dữ liệu** | https://www.kaggle.com/datasets/tanishksharma9905/global-economic-indicators-20102025 |
| **Tệp gốc (Raw CSV)** | `data/raw/world_bank_data_2025.csv` *(3.472 dòng × 16 cột, 217 nền kinh tế, năm 2010–2025)* |
| **Tệp chuẩn dùng chung** | `data/processed/world_bank_2010_2023.csv` *(3.038 dòng × 16 cột, 217 nền kinh tế, năm 2010–2023)* |
| **Phạm vi thời gian** | **2010–2023** *(loại 2024 do thiếu 89,12% và loại 2025 do thiếu 100% giá trị số)* |
| **Đơn vị quan sát** | 01 quốc gia hoặc vùng lãnh thổ trong 01 năm |
| **Khóa quan sát** | `country_id` + `year` *(đã kiểm chứng: 0 dòng thiếu khóa, 0 bản ghi trùng lặp)* |
| **4 biến cốt lõi** | `GDP Growth (% Annual)`, `Inflation (CPI %)`, `Unemployment Rate (%)`, `GDP per Capita (Current USD)` |

### 05 Câu hỏi nghiên cứu
- **RQ1:** Tăng trưởng GDP, lạm phát và thất nghiệp biến động như thế nào trong giai đoạn 2010–2023?
- **RQ2:** Mối liên hệ giữa tăng trưởng GDP và lạm phát thể hiện ra sao trong dữ liệu?
- **RQ3:** Tỷ lệ thất nghiệp có mối liên hệ như thế nào với GDP bình quân đầu người giữa các quốc gia? 
- **RQ4:** Xu hướng và mối liên hệ có khác nhau giữa các quốc gia hoặc giai đoạn không? 
- **RQ5:** Dữ liệu thiếu, ngoại lệ và chênh lệch quy mô kinh tế ảnh hưởng thế nào đến phân tích và diễn giải? 

---

## 2. Phân công nhiệm vụ & Sản phẩm bàn giao (TV1–TV5)

| Thành viên | Vai trò chính | Notebook / Mã nguồn | Bảng & Hình đầu ra bắt buộc | Phần Word phụ trách |
| :--- | :--- | :--- | :--- | :--- |
| **TV1** | Quản lý dữ liệu, tiền xử lý, chất lượng dữ liệu & tổng hợp nội dung | `notebooks/TV1_data_quality.ipynb` | `data/processed/world_bank_2010_2023.csv`<br>`outputs/tables/data_quality_summary.csv`<br>`outputs/tables/data_dictionary.csv`<br>`outputs/tables/country_id_check_for_TV2.csv`<br>`outputs/tables/missingness_by_year.csv`<br>`outputs/figures/missingness_by_variable.png`<br>`outputs/figures/missingness_by_year.png` | `report/sections/TV1_data_and_context.docx`<br>Chương 1 (gồm 1.5), Chương 2, mục 4.8, mục 4.10, mục 5.7, Tóm tắt, Abstract, Tài liệu tham khảo; gửi bảng phân công cho TV5 (Phụ lục D) |
| **TV2** | Thống kê mô tả, phân phối, ngoại lệ, dữ liệu không gian & ghép báo cáo cuối | `notebooks/TV2_descriptive_statistics.ipynb` | `outputs/tables/descriptive_statistics.csv`<br>`outputs/tables/outlier_candidates.csv`<br>`outputs/tables/spatial_matching_report.csv`<br>`outputs/figures/hist_gdp_growth.png`<br>`outputs/figures/hist_inflation_cpi.png`<br>`outputs/figures/boxplot_inflation_unemployment.png`<br>`outputs/figures/distribution_gdp_per_capita.png`<br>`outputs/figures/choropleth_[chỉ số]_[năm].png` | `report/sections/TV2_descriptive_analysis.docx`<br>Chương 4 (4.1–4.3, 4.9); ghép `report/final_report.docx`, Phụ lục A–B, hoàn thiện `README.md` |
| **TV3** | Phân tích quan hệ giữa các biến, 2 User Stories & tiêu chí nghiệm thu | `notebooks/TV3_relationship_analysis.ipynb` | `outputs/tables/correlation_matrix.csv`<br>`outputs/tables/correlation_pairwise_n.csv`<br>`outputs/tables/acceptance_criteria.csv`<br>`outputs/figures/scatter_gdp_growth_inflation.png`<br>`outputs/figures/scatter_unemployment_gdp_per_capita.png`<br>`outputs/figures/correlation_heatmap.png` | `report/sections/TV3_user_stories_and_relationships.docx`<br>Chương 3 (3.1–3.4), Chương 4 (4.4–4.5) |
| **TV4** | Xu hướng chuỗi thời gian, so sánh 3 giai đoạn & độ bất định | `notebooks/TV4_time_series_analysis.ipynb` | `outputs/tables/year_summary_2010_2023.csv`<br>`outputs/tables/period_comparison.csv`<br>`outputs/figures/line_gdp_growth_by_year.png`<br>`outputs/figures/line_inflation_by_year.png`<br>`outputs/figures/line_unemployment_by_year.png`<br>`outputs/figures/line_gdp_per_capita_by_year.png`<br>`outputs/figures/trend_with_uncertainty.png` *(tùy chọn)* | `report/sections/TV4_time_series.docx`<br>Chương 4 (4.6–4.7) |
| **TV5** | Thiết kế trực quan, dashboard Streamlit + Plotly, kiểm thử & đánh giá | `app/dashboard.py`<br>`requirements.txt` | `outputs/figures/dashboard_wireframe.png`<br>`outputs/figures/dashboard_screenshot.png`<br>`outputs/tables/dashboard_test_cases.csv` *(+ bảng đối chiếu KPI, danh sách lỗi)* | `report/sections/TV5_dashboard_design_evaluation.docx`<br>Chương 3 (3.5–3.7), Chương 5 (5.1–5.6), Phụ lục C, D |

---

## 3. Quy ước cấu trúc thư mục & Tên tệp

Cả nhóm bắt buộc giữ nguyên cấu trúc thư mục sau và dùng **đường dẫn tương đối từ thư mục gốc dự án**:

```text
.
├── GIAI_DOAN_0_QUY_UOC.md
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   ├── raw/
│   │   └── world_bank_data_2025.csv
│   └── processed/
│       └── world_bank_2010_2023.csv
├── notebooks/
│   ├── TV1_data_quality.ipynb
│   ├── TV2_descriptive_statistics.ipynb
│   ├── TV3_relationship_analysis.ipynb
│   └── TV4_time_series_analysis.ipynb
├── app/
│   └── dashboard.py
├── outputs/
│   ├── tables/
│   └── figures/
└── report/
    ├── sections/
    └── final_report.docx
```

> **Lưu ý khi chạy Notebook trong `notebooks/`:** Nên xác định gốc dự án bằng `PROJECT_ROOT = Path.cwd().parent if Path.cwd().name == "notebooks" else Path.cwd()` để notebook chạy đúng dù khởi chạy từ thư mục gốc hay từ `notebooks/`.

---

## 4. Quy ước về Dữ liệu, Tên cột & Thang đo

1. **Giữ nguyên 100% tên 16 cột gốc trong file CSV dùng chung** (`data/processed/world_bank_2010_2023.csv`). Có thể dùng nhãn ngắn khi hiển thị trên biểu đồ/dashboard nhưng **không đổi tên cột trong file dữ liệu dùng chung**:
   - Định danh & Thời gian: `country_name`, `country_id`, `year`
   - 4 biến cốt lõi (`role = biến cốt lõi`):
     - `GDP Growth (% Annual)`
     - `Inflation (CPI %)`
     - `Unemployment Rate (%)`
     - `GDP per Capita (Current USD)`
   - 9 biến phụ (`role = biến phụ`):
     - `GDP (Current USD)`, `Interest Rate (Real, %)`, `Inflation (GDP Deflator, %)`, `Current Account Balance (% GDP)`, `Government Expense (% of GDP)`, `Government Revenue (% of GDP)`, `Tax Revenue (% of GDP)`, `Gross National Income (USD)`, `Public Debt (% of GDP)`
2. **Thang đo (`scale_type`) bắt buộc trong từ điển dữ liệu:** Phân loại đúng theo 5 nhóm `Định danh`, `Thứ tự`, `Tỉ lệ`, `Thời gian`, `Không gian` (xem chi tiết tại `outputs/tables/data_dictionary.csv`).
3. **Lưu ý kỹ thuật quan trọng về `country_id` :**
   - Toàn bộ 217 `country_id` đều là nền kinh tế (quốc gia/vùng lãnh thổ), **không có mã tổng hợp khu vực/nhóm thu nhập** (như World, OECD, Euro area).
   - Có **02 mã không thuộc chuẩn ISO 3166-1 alpha-2 chính thức**: `jg` (Channel Islands) và `xk` (Kosovo — mã *user-assigned*).
   - **Bẫy mã `'na'` (Namibia):** Trong CSV chuẩn, `country_id` ở dạng chữ thường (`na`). Nếu chuyển sang chữ hoa (`NA`) rồi xuất/đọc lại bằng Pandas mà không cấu hình `keep_default_na=False`, Pandas sẽ đọc nhầm Namibia thành `NaN`.

---

## 5. Quy ước xử lý Dữ liệu thiếu (Missing Data) & Ngoại lệ (Outliers)

### 5.1. Quy tắc Missing Data
- **KHÔNG thay ô trống bằng `0`**.
- **KHÔNG tự động nội suy hoặc điền giá trị (imputation)** nếu chưa có phương pháp được cả nhóm thống nhất.
- **KHÔNG dùng một tỷ lệ missing duy nhất** cho mọi phân tích; luôn dùng tập quan sát hợp lệ riêng cho từng phép tính và **ghi rõ cỡ mẫu $N$** trên mọi bảng/biểu đồ:
  - **TV1:** Thống kê missing toàn bộ dữ liệu theo biến, theo năm và bàn giao bảng chất lượng. Không kết luận cơ chế thiếu là MCAR/MAR/MNAR chỉ từ biểu đồ.
  - **TV2:** Tính thống kê mô tả trên các giá trị hợp lệ riêng của từng biến (không `dropna()` toàn bảng cho cả 4 biến).
  - **TV3:** Tính tương quan trên các cặp quan sát hợp lệ (*pairwise complete*) và ghi $N$ riêng cho từng cặp biến.
  - **TV4:** Tính thống kê theo năm trên các quan sát hợp lệ của từng năm và ghi $N$ theo từng năm/giai đoạn.
  - **TV5:** Khi không đủ dữ liệu hợp lệ trên dashboard, hiển thị thông báo rõ ràng; không tự thay bằng `0` và không để ứng dụng crash.

### 5.2. Quy tắc Ngoại lệ (Outliers)
- Phát hiện ứng viên ngoại lệ bằng quy tắc **IQR**: $[Q_1 - 1.5 \times \text{IQR},\; Q_3 + 1.5 \times \text{IQR}]$.
- Giá trị vượt ngưỡng IQR chỉ là **ứng viên ngoại lệ**, không tự động là lỗi dữ liệu → phải kiểm tra ngữ cảnh kinh tế (ví dụ khủng hoảng, chiến tranh, COVID-19, siêu lạm phát).
- **KHÔNG tự động xóa ngoại lệ** chỉ vì vượt ngưỡng IQR. Nếu có phép phân tích cần loại/biến đổi, phải ghi rõ lý do và đánh giá tác động.

---

## 6. Hai User Stories thống nhất

- **User Story 1 — Cấp chuyên viên/vận hành:**
  > *"Là nhà phân tích kinh tế vĩ mô, tôi muốn theo dõi và so sánh tăng trưởng GDP với lạm phát theo thời gian và giữa các quốc gia để nhận diện xu hướng, giai đoạn biến động và các trường hợp cần phân tích sâu hơn."*
- **User Story 2 — Cấp quản lý/chiến lược:**
  > *"Là nhà hoạch định chính sách kinh tế (cấp quản lý/chiến lược), tôi muốn nhìn nhanh bức tranh so sánh tỷ lệ thất nghiệp và GDP bình quân đầu người giữa các quốc gia để nhận diện những quốc gia có thị trường lao động khác biệt so với mức thu nhập, từ đó xác định các trường hợp ưu tiên cần nghiên cứu sâu hơn trước khi đưa ra định hướng chính sách."*

---

## 7. Quy ước Code Python, Biểu đồ & Diễn giải thống kê

### 7.1. Chuẩn Notebook & Mã nguồn
- Mỗi thành viên duy trì đúng 01 notebook theo quy ước đặt tên.
- Notebook phải kết hợp **Markdown giải thích mục đích, quy trình, kết quả và nhận xét** — không chỉ có các ô code rời rạc.
- Notebook bắt buộc chạy sạch từ đầu đến cuối (**Restart Kernel & Run All**), không phụ thuộc biến rác từ phiên chạy trước.
- Đặt `RANDOM_STATE = 42` nếu có dùng thuật toán ngẫu nhiên (bootstrap, jitter, v.v.).
- **Không viết nhận xét/kết luận trước khi chạy code**; không dùng số liệu minh họa giả lập thay cho kết quả thực nghiệm.

### 7.2. Chuẩn Biểu đồ & Khả năng tiếp cận
- Mọi biểu đồ xuất ra `outputs/figures/` lưu định dạng `.png`, độ phân giải tối thiểu **300 DPI**, có đủ: **tiêu đề rõ thông điệp, nhãn trục, đơn vị, chú giải khi cần, cỡ mẫu $N$ và ghi chú nguồn (`Nguồn: World Bank (2010–2023)`)**.
- Tối ưu **Data-Ink Ratio** (bỏ viền trên/phải thừa, lưới mờ, tránh trang trí không mang thông tin).
- Đề xuất bảng màu thân thiện người mù màu & in trắng đen (theo hệ màu Okabe–Ito / Colorblind-safe, TV5 sẽ tinh chỉnh và chuẩn hóa thêm ở Giai đoạn 2):
  - Màu chính (nhấn nhóm cốt lõi): `#0072B2` (Xanh dương đậm)
  - Màu cảnh báo / nhấn mạnh phụ: `#D55E00` (Cam đỏ đậm)
  - Màu trung tính / biến phụ: `#8C96A0` (Xám xanh trung tính)
  - Thang màu tuần tự (heatmap/choropleth): `YlGnBu` hoặc `Cividis` / `Blues` (giữ được thứ tự sáng–tối khi in thang xám).

### 7.3. Quy ước Diễn giải Thống kê
- **Tương quan ≠ Nhân quả:** Pearson đo liên hệ tuyến tính, Spearman đo liên hệ đơn điệu theo thứ hạng; tuyệt đối không suy luận quan hệ nhân quả.
- **Biến đổi log cho `GDP per Capita`:** Chỉ áp dụng cho giá trị dương (`> 0`) và ghi rõ số quan sát bị loại (trong file chuẩn 2010–2023 có `0` giá trị $\le 0$, chỉ có `100` giá trị thiếu).
- **Trung bình theo năm/giai đoạn:** Phải ghi rõ là **trung bình không trọng số** giữa các quốc gia có dữ liệu hợp lệ, không đồng nghĩa chỉ số toàn cầu có trọng số theo GDP/dân số.
- **Đơn vị USD hiện hành:** Khi phân tích `GDP per Capita (Current USD)`, luôn nêu giới hạn chịu ảnh hưởng bởi lạm phát và tỷ giá.
- **Khoảng tin cậy (CI):** Nếu tính CI 95%, phải nêu rõ phương pháp, giả định và hạn chế (các quan sát quốc gia lặp lại qua năm không độc lập); không diễn giải dải CI là "chứa 95% số quốc gia".

---

## 8. Quy tắc GitHub
- **Không sửa trực tiếp file của thành viên khác** (mỗi người chỉ commit vào notebook, bảng/hình và file `.docx` thuộc phạm vi mình phụ trách).
- **Không sửa file trong `data/raw/` và `data/processed/`** trừ TV1 khi có thông báo thống nhất của cả nhóm.
- **Quy tắc nhánh (khuyến nghị):** Mỗi thành viên tạo nhánh riêng theo dạng `feat/tv2-descriptive`, `feat/tv3-relationships`, `feat/tv4-timeseries`, `feat/tv5-dashboard`, sau đó tạo Pull Request vào `main` để kiểm tra chéo.
- Luôn `git pull` trước khi làm việc và **kiểm tra kỹ không commit file rác** (`.DS_Store`, `.ipynb_checkpoints`, `~$*.docx` đã được chặn sẵn trong `.gitignore`).