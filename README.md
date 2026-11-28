# DUA Edu Survey Analysis

Dự án phân tích dữ liệu được thu thập từ khảo sát chân dung & trải nghiệm người dùng đối với sản phẩm website `duaedu.net`. Được thực hiện đầy đủ từ bước thu thập đến làm sạch, xử lý, sau đó phân tích và cuối cùng là trực quan hóa. Dự án này đem lại cái nhìn tổng quan cho tình hình hoạt động của website cũng như trải nghiệm thực tế của người dùng, qua đó giúp đội ngũ marketing & product điều chỉnh phương án nhằm cải thiện chất lượng sản phẩm.

---

## 1. Cấu trúc dự án

```text
project-DA/
├── data/                                 # Thư mục dữ liệu
│   ├── survey_responses_raw.csv          # Dữ liệu khảo sát thô (210 dòng)
│   ├── survey_responses_cleaned.csv      # Dữ liệu sau làm sạch (192 dòng)
│   ├── fact_survey_responses.csv         # Bảng Fact trung tâm (Star Schema)
│   ├── bridge_primary_goal.csv           # Bảng Bridge: Mục tiêu học tập
│   ├── bridge_desired_courses.csv        # Bảng Bridge: Khóa học mong muốn
│   ├── bridge_pain_points.csv            # Bảng Bridge: Rào cản tự học
│   └── bridge_selection_criteria.csv     # Bảng Bridge: Tiêu chí chọn nền tảng
├── data_wrangling/                       # Scripts xử lý & chuẩn hóa dữ liệu
│   ├── data_cleaning.py                  # Làm sạch, dedup, chuẩn hóa danh mục
│   ├── data_qa.py                        # Kiểm tra chất lượng & toàn vẹn dữ liệu
│   └── normalize_for_powerbi.py          # Tách mô hình Star Schema cho Power BI
├── eda/                                  # Scripts phân tích khám phá (EDA)
│   ├── Q1.py                             # Phân tích nhân khẩu học & nguồn tiếp cận
│   ├── Q2.py                             # Phân tích rào cản, khóa học & tiêu chí
│   └── Q3.py                             # Phân tích giao diện & điểm trải nghiệm
├── dashboard.pbix                        # Báo cáo trực quan hóa Power BI
├── BUSINESS_QUESTIONS.md                 # Khung câu hỏi kinh doanh & KPI
├── DATA_DICTIONARY.md                    # Từ điển dữ liệu & mô hình quan hệ bảng
├── .gitignore                            # Cấu hình bỏ qua file không cần thiết
└── README.md                             # Tài liệu tổng quan dự án
```

---

## 2. Công nghệ sử dụng

- **Ngôn ngữ & Thư viện:** Python 3.x (`pandas`, `pathlib`, `re`)
- **BI & Trực quan hóa:** Microsoft Power BI (Star Schema data modeling)
- **Quản lý phiên bản:** Git & GitHub

---

## 3. Hướng dẫn chạy dự án

### Bước 1: Làm sạch dữ liệu
```bash
python data_wrangling/data_cleaning.py
```

### Bước 2: Kiểm tra chất lượng dữ liệu (QA)
```bash
python data_wrangling/data_qa.py
```

### Bước 3: Tạo mô hình Star Schema cho Power BI
```bash
python data_wrangling/normalize_for_powerbi.py
```

### Bước 4: Chạy phân tích EDA
```bash
python eda/Q1.py
python eda/Q2.py
python eda/Q3.py
```

### Bước 5: Xem Dashboard
Mở file `dashboard.pbix` bằng **Power BI Desktop** để xem các trang phân tích trực quan.
