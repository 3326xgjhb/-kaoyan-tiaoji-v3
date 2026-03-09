"""调剂信息模型"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, Float, Date, DateTime, ForeignKey
from app.database import Base


class TiaojiInfo(Base):
    __tablename__ = "tiaoji_infos"
    id = Column(Integer, primary_key=True, autoincrement=True)
    school_id = Column(Integer, ForeignKey("schools.id"), comment="关联学校")
    major_id = Column(Integer, ForeignKey("majors.id"), comment="关联专业")
    year = Column(Integer, nullable=False, comment="年份")
    quota = Column(Integer, comment="调剂名额")
    min_score = Column(Integer, comment="最低录取分数")
    avg_score = Column(Integer, comment="平均录取分数")
    max_score = Column(Integer, comment="最高录取分数")
    national_line = Column(Integer, comment="当年国家线")
    degree_type = Column(String(10), comment="学硕/专硕")
    math_type = Column(String(20), comment="数学一/数学二/数学三/无")
    english_type = Column(String(20), comment="英语一/英语二")
    discrimination = Column(String(20), comment="学历歧视：无/轻微/较严重")
    admission_ratio = Column(Float, comment="调剂录取比例，如3.5表示3.5:1")
    requirements = Column(Text, comment="调剂要求")
    contact_info = Column(Text, comment="联系方式")
    source_url = Column(String(500), comment="信息来源URL")
    publish_date = Column(Date, comment="发布日期")
    status = Column(String(10), default="unknown", comment="状态：open/closed/unknown")
    created_at = Column(DateTime, default=datetime.now)
