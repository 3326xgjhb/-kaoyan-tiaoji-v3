"""专业模型"""
from sqlalchemy import Column, Integer, String
from app.database import Base


class Major(Base):
    __tablename__ = "majors"
    id = Column(Integer, primary_key=True, autoincrement=True)
    code = Column(String(20), nullable=False, comment="专业代码")
    name = Column(String(100), nullable=False, comment="专业名称")
    category = Column(String(50), comment="学科门类")
    degree_type = Column(String(10), comment="学位类型（学硕/专硕）")
    math_type = Column(String(20), comment="数学类型")
    english_type = Column(String(20), comment="英语类型")
