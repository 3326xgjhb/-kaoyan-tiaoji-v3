"""学校相关API"""
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import Optional, List
from app.database import get_db
from app.models.school import School
from app.schemas.school import SchoolResponse

router = APIRouter(prefix="/api/schools", tags=["学校"])


@router.get("")
def get_schools(
    page: int = Query(1, ge=1, description="页码"),
    page_size: int = Query(20, ge=1, le=100, description="每页数量"),
    region: Optional[str] = Query(None, description="A区/B区"),
    level: Optional[str] = Query(None, description="学校层次"),
    province: Optional[str] = Query(None, description="省份"),
    keyword: Optional[str] = Query(None, description="搜索关键词"),
    db: Session = Depends(get_db),
):
    """获取学校列表，支持分页和筛选，返回总数"""
    query = db.query(School)
    if region:
        query = query.filter(School.region == region)
    if level:
        query = query.filter(School.level == level)
    if province:
        query = query.filter(School.province == province)
    if keyword:
        query = query.filter(School.name.contains(keyword))

    total = query.count()
    offset = (page - 1) * page_size
    schools = query.offset(offset).limit(page_size).all()

    data = []
    for s in schools:
        data.append({
            "id": s.id, "name": s.name, "code": s.code,
            "province": s.province, "city": s.city,
            "region": s.region, "level": s.level, "website": s.website,
        })
    return {"total": total, "data": data}


@router.get("/{school_id}")
def get_school_detail(school_id: int, db: Session = Depends(get_db)):
    """获取学校详情"""
    school = db.query(School).filter(School.id == school_id).first()
    if not school:
        return {"error": "学校不存在"}
    return school
