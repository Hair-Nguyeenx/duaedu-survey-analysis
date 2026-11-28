# Data Dictionary — DUA Edu Survey Analysis

## 1. Tổng quan hệ thống dữ liệu

Hệ thống dữ liệu phục vụ khảo sát nhu cầu học Data thực tế của người dùng DUA Edu (192 phản hồi hợp lệ sau làm sạch). 

Dữ liệu được tổ chức theo 2 tầng:
- **Tầng xử lý (Data Processing Layer):** Dữ liệu thô và dữ liệu đã làm sạch dạng phẳng (flat table).
- **Tầng phân tích & Báo cáo (Data Modeling Layer — Star Schema):** Dữ liệu được chuẩn hóa thành mô hình hình sao (Star Schema) với 1 bảng Fact trung tâm và 4 bảng Bridge/Dimension nhằm tối ưu cho Power BI và giải quyết triệt để các câu hỏi khảo sát dạng chọn nhiều (multi-select).

---

## 2. Danh mục & Chức năng các bảng

### 2.1 Tầng dữ liệu xử lý (Processing)

| Tên bảng / File | Chức năng chính |
|-----------------|-----------------|
| `data/survey_responses_raw.csv` | Chứa dữ liệu phản hồi khảo sát thô ban đầu (210 dòng) thu thập từ biểu mẫu, bao gồm cả thông tin định danh (email), các câu trả lời trùng lặp và chuỗi tự do (free-text). |
| `data/survey_responses_cleaned.csv` | Dữ liệu dạng bảng phẳng sau tiền xử lý (192 dòng): đã loại bỏ bản ghi trùng lặp (deduplication theo email/timestamp), chuẩn hóa khoảng trắng, sửa lỗi chính tả, gom nhóm các giá trị nhỏ/free-text vào danh mục chuẩn. |

---

### 2.2 Tầng mô hình dữ liệu phân tích (Star Schema)

| Tên bảng / File | Phân loại | Chức năng chính |
|-----------------|-----------|-----------------|
| `data/fact_survey_responses.csv` | **Fact Table** | Lưu trữ thông tin phản hồi cấp độ cá nhân (mỗi dòng là 1 người trả lời — `respondent_id`). Chứa các thuộc tính nhân khẩu học, vai trò hiện tại, nguồn tiếp cận, mô hình giao diện mong muốn, phản hồi định tính và các chỉ số đo lường trải nghiệm (`exp_score`, `ui_ux_score`, `avg_score`, phân nhóm hài lòng). |
| `data/bridge_primary_goal.csv` | **Bridge / Dim Table** | Unpivot từ câu hỏi multi-select về mục tiêu học tập. Mỗi dòng tương ứng với một mục tiêu của người học, được gán nhóm danh mục (Taxonomy: Kiến thức & Tư duy, Kỹ năng & Thực hành, Nghề nghiệp & Việc làm, Cộng đồng & Quyền lợi). |
| `data/bridge_desired_courses.csv` | **Bridge / Dim Table** | Unpivot từ câu hỏi multi-select về các nội dung / khóa học mà người dùng mong muốn DUA Edu đào tạo (Tư duy dữ liệu, Case study thực tế, AI cho DA, v.v.). |
| `data/bridge_pain_points.csv` | **Bridge / Dim Table** | Unpivot từ câu hỏi multi-select và ý kiến tự do về khó khăn, rào cản khi tự học Data. Phân nhóm theo danh mục rào cản (Tài nguyên & Thực hành, Lộ trình, Chất lượng tài liệu). |
| `data/bridge_selection_criteria.csv` | **Bridge / Dim Table** | Unpivot từ câu hỏi multi-select về các tiêu chí người học cân nhắc khi lựa chọn nền tảng học tập (Tài nguyên phong phú, Roadmap, Tiếng Việt, Giao diện, Gamification). |

---

## 3. Mối quan hệ giữa các bảng (Data Relationships)

Mô hình dữ liệu phân tích được liên kết theo kiến trúc **Star Schema** thông qua khóa định danh người học `respondent_id`:

```
                       ┌───────────────────────────────┐
                       │  bridge_primary_goal          │
                       │  (Mục tiêu học tập)           │
                       └──────────────┬────────────────┘
                                      │ (N)
                                      │
                                      │ (1)
┌──────────────────────────────┐      │      ┌──────────────────────────────┐
│ bridge_desired_courses       │ (N)  │  (N) │ bridge_pain_points           │
│ (Khóa học mong muốn)         ├──────┼──────┤ (Rào cản tự học)             │
└──────────────────────────────┘ (1)  │  (1) └──────────────────────────────┘
                                      │
                                      │ (1)
                       ┌──────────────┴────────────────┐
                       │  fact_survey_responses        │
                       │  (Bảng Fact trung tâm)        │
                       └──────────────┬────────────────┘
                                      │ (1)
                                      │
                                      │ (N)
                       ┌──────────────┴────────────────┐
                       │  bridge_selection_criteria    │
                       │  (Tiêu chí chọn nền tảng)     │
                       └───────────────────────────────┘
```

### Chi tiết quan hệ:

- **Khóa chính (PK):** `respondent_id` trong `fact_survey_responses`.
- **Khóa ngoại (FK):** `respondent_id` trong 4 bảng Bridge.
- **Loại quan hệ (Cardinality):** **1 - Nhiều (1:N)** từ `fact_survey_responses` tới từng bảng Bridge:
  - `fact_survey_responses (1)` ─── `(N) bridge_primary_goal`
  - `fact_survey_responses (1)` ─── `(N) bridge_desired_courses`
  - `fact_survey_responses (1)` ─── `(N) bridge_pain_points`
  - `fact_survey_responses (1)` ─── `(N) bridge_selection_criteria`
- **Cấu hình trên Power BI:**
  - Hướng lọc (Cross-filter direction): Hỗ trợ lọc đa chiều (Single hoặc Both tùy yêu cầu phân tích theo role hoặc theo đặc tính lựa chọn).
  - Tách bảng Bridge giúp loại bỏ hoàn toàn hiện tượng duplicate dữ liệu khi đếm KPI và tính toán điểm số trung bình trên bảng Fact.
