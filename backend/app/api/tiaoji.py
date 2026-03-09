"""调剂信息API"""
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import Optional
from app.database import get_db
from app.models.tiaoji_info import TiaojiInfo
from app.models.school import School
from app.models.major import Major

router = APIRouter(prefix="/api/tiaoji", tags=["调剂信息"])


@router.get("")
def get_tiaoji_list(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    year: Optional[int] = None,
    school_id: Optional[int] = None,
    major_code: Optional[str] = None,
    min_score: Optional[int] = None,
    status: Optional[str] = None,
    degree_type: Optional[str] = None,
    math_type: Optional[str] = None,
    english_type: Optional[str] = None,
    region: Optional[str] = None,
    level: Optional[str] = None,
    keyword: Optional[str] = None,
    db: Session = Depends(get_db),
):
    """获取调剂信息列表，支持丰富筛选"""
    query = db.query(
        TiaojiInfo, School.name.label("school_name"), School.region.label("school_region"),
        School.level.label("school_level"), School.province.label("school_province"),
        Major.name.label("major_name"), Major.code.label("major_code_val"),
    ).join(
        School, TiaojiInfo.school_id == School.id, isouter=True
    ).join(
        Major, TiaojiInfo.major_id == Major.id, isouter=True
    )

    if year:
        query = query.filter(TiaojiInfo.year == year)
    if school_id:
        query = query.filter(TiaojiInfo.school_id == school_id)
    if major_code:
        query = query.filter(Major.code == major_code)
    if min_score:
        query = query.filter(TiaojiInfo.min_score >= min_score)
    if status:
        query = query.filter(TiaojiInfo.status == status)
    if degree_type:
        query = query.filter(TiaojiInfo.degree_type == degree_type)
    if math_type:
        query = query.filter(TiaojiInfo.math_type == math_type)
    if english_type:
        query = query.filter(TiaojiInfo.english_type == english_type)
    if region:
        query = query.filter(School.region == region)
    if level:
        query = query.filter(School.level == level)
    if keyword:
        query = query.filter(School.name.contains(keyword))

    total = query.count()
    offset = (page - 1) * page_size
    results = query.offset(offset).limit(page_size).all()

    data = []
    for tiaoji, school_name, school_region, school_level, school_province, major_name, major_code_val in results:
        item = {
            "id": tiaoji.id,
            "school_name": school_name,
            "school_region": school_region,
            "school_level": school_level,
            "school_province": school_province,
            "major_name": major_name,
            "major_code": major_code_val,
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
        data.append(item)
    return {"total": total, "data": data}
