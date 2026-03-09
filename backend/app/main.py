"""FastAPI应用入口，注册路由和中间件"""
import json
import os
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base, SessionLocal
from app.models import School, Major, TiaojiInfo, ScoreLine


def load_initial_data():
    """从JSON文件加载初始数据到数据库"""
    db = SessionLocal()
    try:
        # 如果已有数据则跳过
        if db.query(School).count() > 0:
            print("数据库已有数据，跳过导入")
            return

        data_dir = os.path.join(os.path.dirname(__file__), "data")

        # 导入学校数据
        with open(os.path.join(data_dir, "schools.json"), "r", encoding="utf-8") as f:
            schools_data = json.load(f)
            for item in schools_data:
                db.add(School(**item))
            db.commit()
            print(f"导入 {len(schools_data)} 所学校")

        # 导入专业数据
        with open(os.path.join(data_dir, "majors.json"), "r", encoding="utf-8") as f:
            majors_data = json.load(f)
            for item in majors_data:
                db.add(Major(**item))
            db.commit()
            print(f"导入 {len(majors_data)} 个专业")

        # 导入分数线数据
        with open(os.path.join(data_dir, "score_lines.json"), "r", encoding="utf-8") as f:
            lines_data = json.load(f)
            for item in lines_data:
                db.add(ScoreLine(**item))
            db.commit()
            print(f"导入 {len(lines_data)} 条分数线数据")

        # 导入调剂数据（需要关联school_id和major_id）
        with open(os.path.join(data_dir, "tiaoji_data.json"), "r", encoding="utf-8") as f:
            tiaoji_data = json.load(f)
            for item in tiaoji_data:
                # 查找学校ID
                school = db.query(School).filter(School.name == item["school_name"]).first()
                # 查找专业ID
                major = db.query(Major).filter(Major.code == item["major_code"]).first()
                if school and major:
                    tiaoji = TiaojiInfo(
                        school_id=school.id,
                        major_id=major.id,
                        year=item["year"],
                        quota=item.get("quota"),
                        min_score=item.get("min_score"),
                        avg_score=item.get("avg_score"),
                        max_score=item.get("max_score"),
                        national_line=item.get("national_line"),
                        degree_type=item.get("degree_type"),
                        math_type=item.get("math_type"),
                        english_type=item.get("english_type"),
                        discrimination=item.get("discrimination"),
                        admission_ratio=item.get("admission_ratio"),
                        status=item.get("status", "unknown"),
                    )
                    db.add(tiaoji)
            db.commit()
            print(f"导入 {len(tiaoji_data)} 条调剂数据")

        print("初始数据导入完成！")
    except Exception as e:
        print(f"数据导入失败: {e}")
        db.rollback()
    finally:
        db.close()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """应用生命周期管理：启动时建表和导入数据"""
    # 创建所有数据库表
    Base.metadata.create_all(bind=engine)
    print("数据库表创建完成")
    # 导入初始数据
    load_initial_data()
    yield
    print("应用关闭")


# 创建FastAPI应用
app = FastAPI(
    title="考研调剂信息智能聚合平台",
    description="帮助考研调剂考生聚合调剂信息、智能匹配推荐学校的API",
    version="1.0.0",
    lifespan=lifespan,
)

# 配置CORS跨域（允许前端访问）
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
from app.api.schools import router as schools_router
from app.api.tiaoji import router as tiaoji_router
from app.api.recommend import router as recommend_router
from app.api.stats import router as stats_router

app.include_router(schools_router)
app.include_router(tiaoji_router)
app.include_router(recommend_router)
app.include_router(stats_router)


@app.get("/", tags=["根路径"])
def root():
    """API根路径，返回欢迎信息"""
    return {
        "message": "考研调剂信息智能聚合平台 API",
        "docs": "访问 /docs 查看API文档",
        "version": "1.0.0",
    }
