import os
import re
import pandas as pd
from pathlib import Path

# ============================================================
# 1. CẤU HÌNH ĐƯỜNG DẪN
# ============================================================
BASE_DIR = Path(__file__).resolve().parents[1]
INPUT_PATH = BASE_DIR / "data" / "survey_responses_cleaned.csv"
OUTPUT_DIR = BASE_DIR / "data"

# ============================================================
# 2. ĐỊNH NGHĨA DANH MỤC CHUẨN & PHÂN LOẠI (TAXONOMY)
# ============================================================

# --- Primary Goals ---
STD_GOALS = [
    "Học kiến thức Data nền tảng",
    "Phát triển tư duy phân tích dữ liệu",
    "Học thêm công cụ phân tích dữ liệu (SQL, PowerBI, ...)",
    "Thực hành trên bài toán thực tế",
    "Làm dự án / xây portfolio",
    "Chuyển ngành / tìm việc trong lĩnh vực Data",
    "Học theo lộ trình bài bản",
    "Phục vụ công việc hiện tại",
    "Tham gia cộng đồng, duy trì động lực học",
    "Chuẩn bị phỏng vấn",
    "Nhận các quyền lợi / quà tặng / ưu đãi từ DUA Edu",
]

GOAL_CATEGORY_MAP = {
    "Học kiến thức Data nền tảng": "Kiến thức & Tư duy",
    "Phát triển tư duy phân tích dữ liệu": "Kiến thức & Tư duy",
    "Học theo lộ trình bài bản": "Kiến thức & Tư duy",
    "Học thêm công cụ phân tích dữ liệu (SQL, PowerBI, ...)": "Kỹ năng & Thực hành",
    "Thực hành trên bài toán thực tế": "Kỹ năng & Thực hành",
    "Làm dự án / xây portfolio": "Kỹ năng & Thực hành",
    "Chuyển ngành / tìm việc trong lĩnh vực Data": "Nghề nghiệp & Việc làm",
    "Phục vụ công việc hiện tại": "Nghề nghiệp & Việc làm",
    "Chuẩn bị phỏng vấn": "Nghề nghiệp & Việc làm",
    "Tham gia cộng đồng, duy trì động lực học": "Cộng đồng & Quyền lợi",
    "Nhận các quyền lợi / quà tặng / ưu đãi từ DUA Edu": "Cộng đồng & Quyền lợi",
}

# --- Desired Courses ---
STD_COURSES = [
    "Học tư duy dữ liệu",
    "Giải các case study thực tế",
    "AI ứng dụng dành cho DA",
    "Domain knowledge cho DA",
    "Công cụ phân tích dữ liệu",
    "Luyện phỏng vấn interview",
    "Luyện thi chứng chỉ",
]

# --- Pain Points ---
STD_PAIN_POINTS = [
    "Thiếu dữ liệu thực tế và môi trường để thực hành",
    "Thiếu roadmap",
    "Thiếu tài nguyên học tập (video, sách, bài tập, khóa học, ...)",
    "Tài liệu và nội dung học quá khó hiểu",
    "Không có khó khăn gì đáng kể",
]

PAIN_CATEGORY_MAP = {
    "Thiếu dữ liệu thực tế và môi trường để thực hành": "Tài nguyên & Thực hành",
    "Thiếu tài nguyên học tập (video, sách, bài tập, khóa học, ...)": "Tài nguyên & Thực hành",
    "Thiếu roadmap": "Lộ trình & Định hướng",
    "Tài liệu và nội dung học quá khó hiểu": "Chất lượng tài liệu",
    "Không có khó khăn gì đáng kể": "Không có khó khăn",
    "Khác": "Ý kiến riêng / Khác",
}

# --- Selection Criteria ---
STD_CRITERIA = [
    "Đa dạng tài nguyên học và thực hành (bài tập, dataset, sách, blog, khóa học)",
    "Roadmap rõ ràng",
    "Môi trường thực hành tiện lợi",
    "Giao diện đẹp",
    "Hỗ trợ tiếng Việt",
    "Các tính năng thú vị như đấu trường Arena/ trò chơi/ chuỗi streak",
]

CRITERIA_CATEGORY_MAP = {
    "Đa dạng tài nguyên học và thực hành (bài tập, dataset, sách, blog, khóa học)": "Nội dung & Tài nguyên",
    "Roadmap rõ ràng": "Lộ trình & Định hướng",
    "Môi trường thực hành tiện lợi": "Hạ tầng & Tiện ích",
    "Hỗ trợ tiếng Việt": "Ngôn ngữ & Hỗ trợ",
    "Giao diện đẹp": "Giao diện & Trải nghiệm",
    "Các tính năng thú vị như đấu trường Arena/ trò chơi/ chuỗi streak": "Gamification & Tính năng",
    "Khác": "Khác",
}

# --- Layout Mapping ---
LAYOUT_SHORT_MAP = {
    "Đơn giản, tập trung vào các đầu mục học tập chính và tối giản các tính năng": "Tối giản (Minimalist)",
    "Nhiều tính năng, trò chơi thú vị, cân bằng giữa học và chơi": "Cân bằng học - chơi (Gamified)",
    "Tối giản nhưng vẫn giữ lại một số tính năng nhỏ để tạo ra sự thú vị khi học": "Tối giản + tính năng phụ",
    "Khác": "Khác",
}

# --- Role Grouping Mapping ---
ROLE_GROUP_MAP = {
    "Sinh viên": "Sinh viên",
    "Người đi làm muốn học thêm kĩ năng Phân tích dữ liệu": "Người đi làm (Up-skill)",
    "Người đi làm muốn chuyển sang nghề Data Analyst": "Người đi làm (Chuyển ngành)",
    "Data Analyst": "Data Analyst",
    "Khác": "Khác",
}

BROAD_ROLE_MAP = {
    "Sinh viên": "Sinh viên",
    "Người đi làm muốn học thêm kĩ năng Phân tích dữ liệu": "Người đi làm",
    "Người đi làm muốn chuyển sang nghề Data Analyst": "Người đi làm",
    "Data Analyst": "Data Analyst",
    "Khác": "Khác",
}


def load_cleaned_data(file_path: Path) -> pd.DataFrame:
    """Đọc dữ liệu đã clean và gán respondent_id duy nhất."""
    if not file_path.exists():
        raise FileNotFoundError(f"Không tìm thấy file: {file_path}")
    
    df = pd.read_csv(file_path, encoding="utf-8")
    # Đảm bảo mỗi respondent có 1 ID định danh rõ ràng
    df["respondent_id"] = range(1, len(df) + 1)
    print(f"[LOAD] Đã tải {len(df)} dòng dữ liệu từ {file_path.name}")
    return df


def build_fact_table(df: pd.DataFrame) -> pd.DataFrame:
    """Tạo bảng fact_survey_responses chứa thông tin tổng hợp của từng người phản hồi."""
    fact = pd.DataFrame()
    fact["respondent_id"] = df["respondent_id"]
    
    # Parse timestamp sang chuẩn ISO YYYY-MM-DD để Power BI nhận diện chuẩn Date
    ts_parsed = pd.to_datetime(df["timestamp"], format="%d/%m/%Y", errors="coerce")
    fact["response_date"] = ts_parsed.dt.strftime("%Y-%m-%d")
    
    # Nhân khẩu học & vai trò
    fact["current_role"] = df["current_role"].fillna("Khác")
    fact["role_group"] = fact["current_role"].map(ROLE_GROUP_MAP).fillna("Khác")
    fact["broad_role"] = fact["current_role"].map(BROAD_ROLE_MAP).fillna("Khác")
    fact["source"] = df["source"].fillna("Khác")
    
    # Giao diện mong muốn
    fact["desired_layout"] = df["desired_layout"].fillna("Khác")
    fact["layout_short"] = fact["desired_layout"].map(LAYOUT_SHORT_MAP).fillna("Khác")
    
    # Điểm đánh giá (Metrics)
    fact["exp_score"] = pd.to_numeric(df["exp_score"], errors="coerce").astype("Int64")
    fact["ui_ux_score"] = pd.to_numeric(df["ui_ux_score"], errors="coerce").astype("Int64")
    fact["avg_score"] = ((fact["exp_score"] + fact["ui_ux_score"]) / 2.0).round(2)
    
    # Phân nhóm hài lòng (Satisfaction Segment)
    def categorize_satisfaction(score):
        if pd.isna(score):
            return "Chưa đánh giá"
        if score >= 4.5:
            return "Rất hài lòng (4.5 - 5.0)"
        elif score >= 3.5:
            return "Hài lòng (3.5 - 4.4)"
        else:
            return "Cần cải thiện (< 3.5)"
    
    fact["satisfaction_segment"] = fact["avg_score"].apply(categorize_satisfaction)
    
    # Qualitative feedback flags & text
    fact["negative_feedback"] = df["negative_feedback"].fillna("")
    fact["improvement_suggestion"] = df["improvement_suggestion"].fillna("")
    fact["has_negative_feedback"] = fact["negative_feedback"].str.strip().ne("")
    fact["has_suggestion"] = fact["improvement_suggestion"].str.strip().ne("")
    
    return fact


def build_bridge_goals(df: pd.DataFrame) -> pd.DataFrame:
    """Tạo bảng bridge_primary_goal unpivot mục tiêu học tập."""
    rows = []
    for _, row in df.iterrows():
        resp_id = row["respondent_id"]
        val = str(row["primary_goal"]) if pd.notna(row["primary_goal"]) else ""
        if not val:
            continue
            
        rem = val
        found = []
        for g in sorted(STD_GOALS, key=len, reverse=True):
            if g in rem:
                found.append(g)
                rem = rem.replace(g, "")
        
        rem_clean = rem.strip(" ,")
        for f in found:
            rows.append({
                "respondent_id": resp_id,
                "goal_name": f,
                "goal_category": GOAL_CATEGORY_MAP.get(f, "Khác"),
                "is_standard": True,
                "detail_text": ""
            })
        if rem_clean:
            rows.append({
                "respondent_id": resp_id,
                "goal_name": "Khác",
                "goal_category": "Khác",
                "is_standard": False,
                "detail_text": rem_clean
            })
            
    b_df = pd.DataFrame(rows)
    return b_df


def build_bridge_courses(df: pd.DataFrame) -> pd.DataFrame:
    """Tạo bảng bridge_desired_courses unpivot nội dung/khóa học mong muốn."""
    rows = []
    # Bao gồm cả biến thể lỗi chính tả "Gỉai"
    all_known_courses = STD_COURSES + ["Gỉai các case study thực tế"]
    
    for _, row in df.iterrows():
        resp_id = row["respondent_id"]
        val = str(row["desired_courses"]) if pd.notna(row["desired_courses"]) else ""
        if not val:
            continue
            
        rem = val
        found = []
        for c in sorted(all_known_courses, key=len, reverse=True):
            if c in rem:
                # Chuẩn hóa về chính tả đúng "Giải các case study thực tế"
                std_c = "Giải các case study thực tế" if "case study" in c.lower() else c
                if std_c not in found:
                    found.append(std_c)
                rem = rem.replace(c, "")
                
        rem_clean = rem.strip(" ,")
        for f in found:
            rows.append({
                "respondent_id": resp_id,
                "course_name": f,
                "is_standard": True,
                "detail_text": ""
            })
        if rem_clean:
            rows.append({
                "respondent_id": resp_id,
                "course_name": "Khác",
                "is_standard": False,
                "detail_text": rem_clean
            })
            
    b_df = pd.DataFrame(rows)
    return b_df


def build_bridge_pain_points(df: pd.DataFrame) -> pd.DataFrame:
    """Tạo bảng bridge_pain_points unpivot khó khăn, rào cản."""
    rows = []
    for _, row in df.iterrows():
        resp_id = row["respondent_id"]
        val = str(row["pain_points"]) if pd.notna(row["pain_points"]) else ""
        if not val:
            continue
            
        rem = val
        found = []
        for p in sorted(STD_PAIN_POINTS, key=len, reverse=True):
            if p in rem:
                found.append(p)
                rem = rem.replace(p, "")
                
        rem_clean = rem.strip(" ,")
        for f in found:
            rows.append({
                "respondent_id": resp_id,
                "pain_point": f,
                "pain_category": PAIN_CATEGORY_MAP.get(f, "Khác"),
                "is_standard": True,
                "detail_text": ""
            })
        if rem_clean:
            rows.append({
                "respondent_id": resp_id,
                "pain_point": "Khác",
                "pain_category": "Ý kiến riêng / Khác",
                "is_standard": False,
                "detail_text": rem_clean
            })
            
    b_df = pd.DataFrame(rows)
    return b_df


def build_bridge_criteria(df: pd.DataFrame) -> pd.DataFrame:
    """Tạo bảng bridge_selection_criteria unpivot tiêu chí lựa chọn nền tảng."""
    rows = []
    all_known_criteria = STD_CRITERIA + ["hỗ trợ tiếng Việt"]
    
    for _, row in df.iterrows():
        resp_id = row["respondent_id"]
        val = str(row["selection_criteria"]) if pd.notna(row["selection_criteria"]) else ""
        if not val:
            continue
            
        rem = val
        found = []
        for c in sorted(all_known_criteria, key=len, reverse=True):
            if c in rem:
                std_c = "Hỗ trợ tiếng Việt" if c.lower() == "hỗ trợ tiếng việt" else c
                if std_c not in found:
                    found.append(std_c)
                rem = rem.replace(c, "")
                
        rem_clean = rem.strip(" ,")
        for f in found:
            rows.append({
                "respondent_id": resp_id,
                "criteria_name": f,
                "criteria_category": CRITERIA_CATEGORY_MAP.get(f, "Khác"),
                "is_standard": True,
                "detail_text": ""
            })
        if rem_clean:
            rows.append({
                "respondent_id": resp_id,
                "criteria_name": "Khác",
                "criteria_category": "Khác",
                "is_standard": False,
                "detail_text": rem_clean
            })
            
    b_df = pd.DataFrame(rows)
    return b_df


def run_pipeline():
    print("=" * 65)
    print("BẮT ĐẦU CHUẨN HÓA DỮ LIỆU POWER BI (STAR SCHEMA GENERATION)")
    print("=" * 65)
    
    df = load_cleaned_data(INPUT_PATH)
    
    # 1. Fact Table
    fact_df = build_fact_table(df)
    fact_path = OUTPUT_DIR / "fact_survey_responses.csv"
    fact_df.to_csv(fact_path, index=False, encoding="utf-8-sig")
    print(f"[FACT] Đã xuất {len(fact_df)} dòng -> {fact_path.name}")
    
    # 2. Bridge Goals
    goals_df = build_bridge_goals(df)
    goals_path = OUTPUT_DIR / "bridge_primary_goal.csv"
    goals_df.to_csv(goals_path, index=False, encoding="utf-8-sig")
    print(f"[BRIDGE] Goals: {len(goals_df)} dòng -> {goals_path.name}")
    
    # 3. Bridge Courses
    courses_df = build_bridge_courses(df)
    courses_path = OUTPUT_DIR / "bridge_desired_courses.csv"
    courses_df.to_csv(courses_path, index=False, encoding="utf-8-sig")
    print(f"[BRIDGE] Courses: {len(courses_df)} dòng -> {courses_path.name}")
    
    # 4. Bridge Pain Points
    pain_df = build_bridge_pain_points(df)
    pain_path = OUTPUT_DIR / "bridge_pain_points.csv"
    pain_df.to_csv(pain_path, index=False, encoding="utf-8-sig")
    print(f"[BRIDGE] Pain Points: {len(pain_df)} dòng -> {pain_path.name}")
    
    # 5. Bridge Selection Criteria
    crit_df = build_bridge_criteria(df)
    crit_path = OUTPUT_DIR / "bridge_selection_criteria.csv"
    crit_df.to_csv(crit_path, index=False, encoding="utf-8-sig")
    print(f"[BRIDGE] Criteria: {len(crit_df)} dòng -> {crit_path.name}")
    
    print("\n" + "=" * 65)
    print("TỔNG HỢP KIỂM TRA TÍNH TOÀN VẸN (QA CHECK):")
    print("=" * 65)
    print(f"1. Tổng số respondent trong Fact Table: {fact_df['respondent_id'].nunique()} (Kỳ vọng: 192)")
    print(f"2. Số respondent có Goals: {goals_df['respondent_id'].nunique()}")
    print(f"3. Số respondent có Courses: {courses_df['respondent_id'].nunique()}")
    print(f"4. Số respondent có Pain Points: {pain_df['respondent_id'].nunique()}")
    print(f"5. Số respondent có Criteria: {crit_df['respondent_id'].nunique()}")
    print("\nTop 3 Mục tiêu hàng đầu:")
    print(goals_df["goal_name"].value_counts().head(3).to_string())
    print("\nTop 3 Khóa học mong muốn nhất:")
    print(courses_df["course_name"].value_counts().head(3).to_string())
    print("\nTop 3 Rào cản lớn nhất:")
    print(pain_df["pain_point"].value_counts().head(3).to_string())
    print("=" * 65)
    print("HOÀN TẤT CHUẨN HÓA DỮ LIỆU CHO POWER BI!")


if __name__ == "__main__":
    run_pipeline()
