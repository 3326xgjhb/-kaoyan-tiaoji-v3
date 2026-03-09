"""专业相关的Pydantic模型"""
from pydantic import BaseModel
from typing import Optional


class MajorBase(BaseModel):
    code: str
    name: str
    category: Optional[str] = None
    degree_type: Optional[str] = None
    math_type: Optional[str] = None
    english_type: Optional[str] = None


class MajorResponse(MajorBase):
    id: int

    class Config:
        from_attributes = True
