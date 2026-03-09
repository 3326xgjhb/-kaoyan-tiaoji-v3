"""统计数据API"""
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import Optional
from app.database import get_db
from app.models.score_line import ScoreLine
from app.models.tiaoji_info import TiaojiInfo
from app.models.school import School
from sqlalchemy import func

router = APIRouter(prefix="/api/stats", tags=["统计数据"])


@router.get("/national-lines")
def get_national_lines(
    category: str = Query("工学", description="学科门类"),
    db: Session = Depends(get_db),
):
    """获取历年国家线趋势"""
    try:
        lines = db.query(ScoreLine).filter(
            ScoreLine.category == category
        ).order_by(ScoreLine.year).all()

        data = {}
        for line in lines:
            if line.year not in data:
                data[line.year] = {}
            data[line.year][line.region] = {
                "total_score": line.total_score,
                "politics_score": line.politics_score,
                "english_score": line.english_score,
                "math_score": line.math_score,
            }
        return {"category": category, "data": data}
    except Exception as e:
        return {"error": str(e)}


@router.get("/school-popularity")
def get_school_popularity(
    year: int = Query(2026, description="年份"),
    top: int = Query(20, description="前N名"),
    db: Session = Depends(get_db),
):
    """获取各校调剂热度排行"""
    try:
        results = db.query(
            School.name,
            func.sum(TiaojiInfo.quota).label("total_quota")
        ).join(
            TiaojiInfo, School.id == TiaojiInfo.school_id
        ).filter(
            TiaojiInfo.year == year
        ).group_by(School.name).order_by(
            func.sum(TiaojiInfo.quota).desc()
        ).limit(top).all()

        data = [{"school_name": r[0], "total_quota": r[1] or 0} for r in results]
        return {"year": year, "data": data}
    except Exception as e:
        return {"error": str(e)}


@router.get("/province-distribution")
def get_province_distribution(
    year: int = Query(2026, description="年份"),
    db: Session = Depends(get_db),
):
    """获取各省调剂名额分布"""
    try:
        results = db.query(
            School.province,
            func.sum(TiaojiInfo.quota).label("total_quota")
        ).join(
            TiaojiInfo, School.id == TiaojiInfo.school_id
        ).filter(
            TiaojiInfo.year == year
        ).group_by(School.province).all()

        data = [{"province": r[0], "total_quota": r[1] or 0} for r in results]
        return {"year": year, "data": data}
    except Exception as e:
        return {"error": str(e)}


@router.get("/score-distribution")
def get_score_distribution(
    year: int = Query(2026, description="年份"),
    major_code: Optional[str] = Query(None, description="专业代码"),
    db: Session = Depends(get_db),
):
    """获取分数段分布"""
    try:
        from app.models.major import Major
        query = db.query(TiaojiInfo.avg_score).join(
            Major, TiaojiInfo.major_id == Major.id
        ).filter(TiaojiInfo.year == year)

        if major_code:
            query = query.filter(Major.code == major_code)

        scores = [r[0] for r in query.all() if r[0] is not None]

        # 按分数段统计
        distribution = {"250以下": 0, "250-270": 0, "270-290": 0, "290-310": 0, "310-330": 0, "330以上": 0}
        for score in scores:
            if score < 250:
                distribution["250以下"] += 1
            elif score < 270:
                distribution["250-270"] += 1
            elif score < 290:
                distribution["270-290"] += 1
            elif score < 310:
                distribution["290-310"] += 1
            elif score < 330:
                distribution["310-330"] += 1
            else:
                distribution["330以上"] += 1

        return {"year": year, "major_code": major_code, "data": distribution}
    except Exception as e:
        return {"error": str(e)}
