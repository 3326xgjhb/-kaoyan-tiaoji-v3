"""智能推荐算法"""
from sqlalchemy.orm import Session
from sqlalchemy import and_
from app.models.tiaoji_info import TiaojiInfo
from app.models.school import School
from app.models.major import Major
from app.schemas.tiaoji import RecommendRequest


def get_recommendations(db: Session, request: RecommendRequest):
    """
    根据考生信息进行智能推荐，返回近三年历史数据
    """
    # 构建专业筛选条件
    major_filter = [Major.code == request.major_code]

    # 查询精确匹配的调剂信息
    base_query = db.query(TiaojiInfo, School, Major).join(
        School, TiaojiInfo.school_id == School.id
    ).join(
        Major, TiaojiInfo.major_id == Major.id
    )

    results = base_query.filter(Major.code == request.major_code).all()

    # 如果允许相近专业且精确匹配不够，扩展到同一级学科
    if request.allow_related_major and len(set((t.school_id, t.major_id) for t, s, m in results)) < 10:
        if len(request.major_code) >= 4:
            prefix = request.major_code[:4]
            results = base_query.filter(Major.code.startswith(prefix)).all()

    # 按学位类型筛选
    if request.degree_type:
        results = [(t, s, m) for t, s, m in results if t.degree_type == request.degree_type]

    # 按数学类型筛选
    if request.math_type:
        results = [(t, s, m) for t, s, m in results if t.math_type == request.math_type]

    # 按英语类型筛选
    if request.english_type:
        results = [(t, s, m) for t, s, m in results if t.english_type == request.english_type]

    # 按学校层次筛选
    if request.school_level_preference:
        results = [(t, s, m) for t, s, m in results if request.school_level_preference in (s.level or "")]

    # 按地区偏好筛选
    if request.region_preference:
        results = [(t, s, m) for t, s, m in results if request.region_preference in (s.province or "")]

    # 按学校+专业分组，聚合近三年数据
    school_major_groups = {}
    for tiaoji, school, major in results:
        key = (school.id, major.id)
        if key not in school_major_groups:
            school_major_groups[key] = {
                "school": school,
                "major": major,
                "years": {}
            }
        school_major_groups[key]["years"][tiaoji.year] = {
            "year": tiaoji.year,
            "quota": tiaoji.quota,
            "min_score": tiaoji.min_score,
            "avg_score": tiaoji.avg_score,
            "max_score": tiaoji.max_score,
            "national_line": tiaoji.national_line,
            "degree_type": tiaoji.degree_type,
            "math_type": tiaoji.math_type,
            "english_type": tiaoji.english_type,
            "discrimination": tiaoji.discrimination,
            "admission_ratio": tiaoji.admission_ratio,
            "status": tiaoji.status,
        }

    # 计算推荐分数并排序
    recommendations = []
    for key, group in school_major_groups.items():
        school = group["school"]
        major = group["major"]
        years_data = group["years"]

        # 取历年有分数的数据计算
        avg_scores = [v["avg_score"] for v in years_data.values() if v["avg_score"] is not None]
        min_scores = [v["min_score"] for v in years_data.values() if v["min_score"] is not None]
        quotas = [v["quota"] for v in years_data.values() if v["quota"] is not None]

        hist_avg = int(sum(avg_scores) / len(avg_scores)) if avg_scores else None
        hist_min = min(min_scores) if min_scores else None
        avg_quota = int(sum(quotas) / len(quotas)) if quotas else None

        # 1. 分数匹配度（40%）
        score_match = 50
        if hist_avg:
            diff = request.score - hist_avg
            if diff >= 20: score_match = 100
            elif diff >= 10: score_match = 90
            elif diff >= 0: score_match = 75
            elif diff >= -10: score_match = 50
            elif diff >= -20: score_match = 30
            else: score_match = 10

        # 2. 专业匹配度（25%）
        major_match = 100 if major.code == request.major_code else 80

        # 3. 调剂成功率（20%）
        success_rate = 50
        if avg_quota:
            if avg_quota >= 20: success_rate = 90
            elif avg_quota >= 10: success_rate = 75
            elif avg_quota >= 5: success_rate = 60
            else: success_rate = 40

        # 4. 地区匹配（15%）
        region_match = 70
        if request.region_preference:
            if school.province and request.region_preference in school.province:
                region_match = 100
            else:
                region_match = 40

        total_score = int(score_match * 0.4 + major_match * 0.25 + success_rate * 0.2 + region_match * 0.15)

        # 风险等级
        if hist_avg:
            if request.score > hist_avg + 10: risk_level = "保底"
            elif request.score >= hist_avg - 10: risk_level = "稳妥"
            else: risk_level = "冲刺"
        else:
            risk_level = "稳妥"

        # 推荐理由
        reasons = []
        if score_match >= 75: reasons.append("分数匹配度高")
        if major_match == 100: reasons.append("专业完全对口")
        if success_rate >= 75: reasons.append("名额充足")
        if school.level and "985" in school.level: reasons.append("985院校")
        elif school.level and "211" in school.level: reasons.append("211院校")

        # 获取最新一条的歧视和调剂比信息
        latest_year = max(years_data.keys())
        latest = years_data[latest_year]

        # 近三年数据列表（按年份降序）
        history = []
        for y in sorted(years_data.keys(), reverse=True)[:3]:
            history.append(years_data[y])

        recommendations.append({
            "school_name": school.name,
            "major_name": major.name,
            "major_code": major.code,
            "match_score": min(total_score, 100),
            "risk_level": risk_level,
            "historical_min_score": hist_min,
            "historical_avg_score": hist_avg,
            "quota": avg_quota,
            "province": school.province,
            "school_level": school.level,
            "school_region": school.region,
            "degree_type": latest.get("degree_type"),
            "math_type": latest.get("math_type"),
            "english_type": latest.get("english_type"),
            "discrimination": latest.get("discrimination"),
            "admission_ratio": latest.get("admission_ratio"),
            "reason": "，".join(reasons) if reasons else "综合匹配度较好",
            "history": history,
        })

    # 按匹配分数降序
    recommendations.sort(key=lambda x: x["match_score"], reverse=True)

    return {"recommendations": recommendations[:30]}
