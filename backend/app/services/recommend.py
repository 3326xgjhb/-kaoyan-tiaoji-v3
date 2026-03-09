"""
智能推荐算法模块
=================
核心功能：根据考生的分数、专业、偏好等信息，从数据库中匹配最合适的调剂院校。

推荐逻辑：
1. 先按专业代码精确匹配，如果结果不足且允许相近专业，则扩展到同一级学科（前4位代码相同）
2. 根据用户选择的筛选条件（学位类型、数学类型、英语类型、学校层次、地区偏好）过滤
3. 按学校+专业分组，聚合近三年历史数据
4. 计算综合匹配分数（0-100），权重分配：
   - 分数匹配度 40%：考生分数与学校历年平均录取分的差值
   - 专业匹配度 25%：完全对口100分，相近专业80分
   - 调剂成功率 20%：基于历年名额数量估算
   - 地区匹配度 15%：是否符合考生的地区偏好
5. 标注风险等级：保底（高于均分10+）、稳妥（±10以内）、冲刺（低于均分10+）
6. 返回前30条推荐结果，每条包含近三年调剂数据明细
"""
from sqlalchemy.orm import Session
from sqlalchemy import and_
from app.models.tiaoji_info import TiaojiInfo
from app.models.school import School
from app.models.major import Major
from app.schemas.tiaoji import RecommendRequest


def get_recommendations(db: Session, request: RecommendRequest):
    """
    根据考生信息进行智能推荐

    参数:
        db: 数据库会话
        request: 包含考生分数、专业代码、学位类型、数学/英语类型、
                 地区偏好、学校层次偏好、是否允许相近专业等信息

    返回:
        dict: 包含 recommendations 列表，每项含学校信息、匹配分数、
              风险等级、推荐理由、近三年历史数据等
    """
    # ========== 第1步：查询匹配的调剂数据 ==========
    base_query = db.query(TiaojiInfo, School, Major).join(
        School, TiaojiInfo.school_id == School.id
    ).join(
        Major, TiaojiInfo.major_id == Major.id
    )

    # 先按专业代码精确匹配
    results = base_query.filter(Major.code == request.major_code).all()

    # 如果精确匹配结果不足（<10所学校）且允许相近专业，扩展到同一级学科
    # 例如：085404（计算机技术）扩展到 0854xx（电子信息类）
    if request.allow_related_major and len(set((t.school_id, t.major_id) for t, s, m in results)) < 10:
        if len(request.major_code) >= 4:
            prefix = request.major_code[:4]
            results = base_query.filter(Major.code.startswith(prefix)).all()

    # ========== 第2步：按用户选择的条件过滤 ==========
    if request.degree_type:  # 学硕/专硕
        results = [(t, s, m) for t, s, m in results if t.degree_type == request.degree_type]

    if request.math_type:  # 数学一/数学二/数学三/无
        results = [(t, s, m) for t, s, m in results if t.math_type == request.math_type]

    if request.english_type:  # 英语一/英语二
        results = [(t, s, m) for t, s, m in results if t.english_type == request.english_type]

    if request.school_level_preference:  # 985/211/双非
        results = [(t, s, m) for t, s, m in results if request.school_level_preference in (s.level or "")]

    if request.region_preference:  # 地区偏好（如"云南"、"广西"）
        results = [(t, s, m) for t, s, m in results if request.region_preference in (s.province or "")]

    # ========== 第3步：按学校+专业分组，聚合多年数据 ==========
    school_major_groups = {}
    for tiaoji, school, major in results:
        key = (school.id, major.id)
        if key not in school_major_groups:
            school_major_groups[key] = {
                "school": school,
                "major": major,
                "years": {}
            }
        # 存储每一年的详细数据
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

    # ========== 第4步：计算匹配分数并生成推荐结果 ==========
    recommendations = []
    for key, group in school_major_groups.items():
        school = group["school"]
        major = group["major"]
        years_data = group["years"]

        # 计算历年平均分和最低分（用于匹配度计算）
        avg_scores = [v["avg_score"] for v in years_data.values() if v["avg_score"] is not None]
        min_scores = [v["min_score"] for v in years_data.values() if v["min_score"] is not None]
        quotas = [v["quota"] for v in years_data.values() if v["quota"] is not None]

        hist_avg = int(sum(avg_scores) / len(avg_scores)) if avg_scores else None
        hist_min = min(min_scores) if min_scores else None
        avg_quota = int(sum(quotas) / len(quotas)) if quotas else None

        # --- 分数匹配度（权重40%）---
        # 考生分数与学校历年平均录取分的差值越大，匹配度越高
        score_match = 50
        if hist_avg:
            diff = request.score - hist_avg
            if diff >= 20: score_match = 100    # 远超均分，非常安全
            elif diff >= 10: score_match = 90   # 高于均分，比较安全
            elif diff >= 0: score_match = 75    # 刚好达到均分
            elif diff >= -10: score_match = 50  # 略低于均分，有风险
            elif diff >= -20: score_match = 30  # 明显低于均分
            else: score_match = 10              # 远低于均分，风险很大

        # --- 专业匹配度（权重25%）---
        major_match = 100 if major.code == request.major_code else 80

        # --- 调剂成功率（权重20%）---
        # 名额越多，调剂成功的概率越大
        success_rate = 50
        if avg_quota:
            if avg_quota >= 20: success_rate = 90
            elif avg_quota >= 10: success_rate = 75
            elif avg_quota >= 5: success_rate = 60
            else: success_rate = 40

        # --- 地区匹配度（权重15%）---
        region_match = 70  # 无偏好时给中等分
        if request.region_preference:
            if school.province and request.region_preference in school.province:
                region_match = 100  # 完全匹配地区偏好
            else:
                region_match = 40   # 不匹配

        # 加权计算综合匹配分数
        total_score = int(score_match * 0.4 + major_match * 0.25 + success_rate * 0.2 + region_match * 0.15)

        # ========== 第5步：判断风险等级 ==========
        if hist_avg:
            if request.score > hist_avg + 10: risk_level = "保底"   # 分数远超均分
            elif request.score >= hist_avg - 10: risk_level = "稳妥"  # 分数在均分附近
            else: risk_level = "冲刺"                                 # 分数低于均分
        else:
            risk_level = "稳妥"

        # 生成推荐理由
        reasons = []
        if score_match >= 75: reasons.append("分数匹配度高")
        if major_match == 100: reasons.append("专业完全对口")
        if success_rate >= 75: reasons.append("名额充足")
        if school.level and "985" in school.level: reasons.append("985院校")
        elif school.level and "211" in school.level: reasons.append("211院校")

        # 获取最新年份的歧视和调剂比信息
        latest_year = max(years_data.keys())
        latest = years_data[latest_year]

        # 取近三年数据（按年份降序），用于前端展示历史趋势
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
            "history": history,  # 近三年调剂数据明细
        })

    # 按匹配分数降序排列，返回前30条
    recommendations.sort(key=lambda x: x["match_score"], reverse=True)

    return {"recommendations": recommendations[:30]}
