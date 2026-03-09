"""调剂信息相关的Pydantic模型"""
from pydantic import BaseModel
from typing import Optional, List, Any
from datetime import date, datetime


class TiaojiBase(BaseModel):
    school_id: int
    major_id: int
    year: int
    quota: Optional[int] = None
    min_score: Optional[int] = None
    avg_score: Optional[int] = None
    max_score: Optional[int] = None
    national_line: Optional[int] = None
    requirements: Optional[str] = None
    contact_info: Optional[str] = None
    source_url: Optional[str] = None
    publish_date: Optional[date] = None
    status: Optional[str] = "unknown"


class RecommendRequest(BaseModel):
    score: int
    major_code: str
    degree_type: Optional[str] = None  # 学硕/专硕
    math_type: Optional[str] = None  # 数学一/数学二/数学三/无
    english_type: Optional[str] = None  # 英语一/英语二
    region_preference: Optional[str] = None  # 地区偏好
    school_level_preference: Optional[str] = None  # 985/211/双非
    allow_related_major: Optional[bool] = True  # 是否允许相近专业调剂
