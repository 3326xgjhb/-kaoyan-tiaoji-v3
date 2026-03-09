"""历年分数线模型"""
from sqlalchemy import Column, Integer, String
from app.database import Base


class ScoreLine(Base):
    __tablename__ = "score_lines"
    id = Column(Integer, primary_key=True, autoincrement=True)
    year = Column(Integer, nullable=False, comment="年份")
    category = Column(String(50), comment="学科门类")
    region = Column(String(1), comment="A区/B区")
    total_score = Column(Integer, comment="总分线")
    politics_score = Column(Integer, comment="政治单科线")
    english_score = Column(Integer, comment="英语单科线")
    math_score = Column(Integer, comment="数学/专业课单科线")
