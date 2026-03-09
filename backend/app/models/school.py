"""学校模型"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime
from app.database import Base


class School(Base):
    __tablename__ = "schools"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False, comment="学校名称")
    code = Column(String(20), comment="学校代码")
    province = Column(String(20), comment="省份")
    city = Column(String(50), comment="城市")
    region = Column(String(1), comment="A区/B区")
    level = Column(String(50), comment="层次（985/211/双非）")
    website = Column(String(200), comment="研究生院官网")
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)
