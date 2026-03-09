"""智能推荐API"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.tiaoji import RecommendRequest
from app.services.recommend import get_recommendations

router = APIRouter(prefix="/api/recommend", tags=["智能推荐"])


@router.post("")
def recommend(request: RecommendRequest, db: Session = Depends(get_db)):
    """根据考生信息进行智能推荐"""
    try:
        result = get_recommendations(db, request)
        return result
    except Exception as e:
        return {"error": str(e), "recommendations": []}
