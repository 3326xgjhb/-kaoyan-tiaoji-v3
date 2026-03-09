"""
学校模型（School）
==================
存储全国490所研招院校的基本信息，包括：
- 学校名称、代码（教育部编码）
- 所在省份、城市
- 所属地区（A区/B区，影响国家线）
- 学校层次（985/211/双非）
- 研究生院官网链接
"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime
from app.database import Base


class School(Base):
    """学校表：存储院校基本信息"""
    __tablename__ = "schools"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False, comment="学校名称")
    code = Column(String(20), comment="学校代码（教育部编码，如10001）")
    province = Column(String(20), comment="省份")
    city = Column(String(50), comment="城市")
    region = Column(String(1), comment="A区/B区（A区国家线高于B区10分）")
    level = Column(String(50), comment="层次：985/211/双非")
    website = Column(String(200), comment="研究生院官网URL")
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)
