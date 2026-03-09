"""
调剂信息模型（TiaojiInfo）
=========================
核心数据表，存储每所学校每个专业每年的调剂详情，包括：
- 录取分数（最低/平均/最高）、国家线（全国统一，按学科门类+A/B区确定）
- 调剂名额、学位类型（学硕/专硕）
- 考试科目信息（数学一/二/三/无、英语一/二）
- 学历歧视程度（无/轻微/较严重）
- 调剂录取比例（如3.5:1表示3.5个人竞争1个名额）
- 调剂状态（open=开放中、closed=已关闭）

注意：国家线是全国统一的，同一学科门类+同一区域（A/B区）+同一年份的国家线完全相同。
"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, Float, Date, DateTime, ForeignKey
from app.database import Base


class TiaojiInfo(Base):
    """调剂信息表：存储每校每专业每年的调剂数据"""
    __tablename__ = "tiaoji_infos"
    id = Column(Integer, primary_key=True, autoincrement=True)
    school_id = Column(Integer, ForeignKey("schools.id"), comment="关联学校ID")
    major_id = Column(Integer, ForeignKey("majors.id"), comment="关联专业ID")
    year = Column(Integer, nullable=False, comment="年份（2022-2026）")
    quota = Column(Integer, comment="调剂名额（招收人数）")
    min_score = Column(Integer, comment="最低录取分数（2026年为None，尚未录取）")
    avg_score = Column(Integer, comment="平均录取分数")
    max_score = Column(Integer, comment="最高录取分数")
    national_line = Column(Integer, comment="当年国家线（全国统一，按学科门类+A/B区）")
    degree_type = Column(String(10), comment="学位类型：学硕/专硕")
    math_type = Column(String(20), comment="数学科目：数学一/数学二/数学三/无")
    english_type = Column(String(20), comment="英语科目：英语一/英语二")
    discrimination = Column(String(20), comment="学历歧视程度：无/轻微/较严重")
    admission_ratio = Column(Float, comment="调剂录取比例，如3.5表示3.5:1")
    requirements = Column(Text, comment="调剂要求（JSON格式）")
    contact_info = Column(Text, comment="联系方式")
    source_url = Column(String(500), comment="信息来源URL")
    publish_date = Column(Date, comment="发布日期")
    status = Column(String(10), default="unknown", comment="调剂状态：open/closed/unknown")
    created_at = Column(DateTime, default=datetime.now)
