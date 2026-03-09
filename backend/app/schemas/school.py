"""学校相关的Pydantic模型"""
from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class SchoolBase(BaseModel):
    name: str
    code: Optional[str] = None
    province: Optional[str] = None
    city: Optional[str] = None
    region: Optional[str] = None
    level: Optional[str] = None
    website: Optional[str] = None


class SchoolCreate(SchoolBase):
    pass


class SchoolResponse(SchoolBase):
    id: int
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True
