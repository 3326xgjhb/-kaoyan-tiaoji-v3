"""
FastAPI 应用入口
=================
功能：
1. 创建 FastAPI 应用实例，配置 CORS 跨域中间件
2. 注册所有 API 路由（学校、调剂信息、智能推荐、统计分析）
3. 应用启动时自动建表并从 JSON 文件导入初始数据到 SQLite 数据库
"""
import json
import os
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base, SessionLocal
from app.models import School, Major, TiaojiInfo, ScoreLine


def load_initial_data():
    """
    从 JSON 文件加载初始数据到数据库
    包括：490所院校、61个专业、2022-2026年国家线、23000+条调剂数据
    仅在数据库为空时执行，避免重复导入
    """
    db = SessionLocal()
    try:
        # 如果已有数据则跳过，防止重复导入
        if db.query(School).count() > 0:
            print("数据库已有数据，跳过导入")
            return

        data_dir = os.path.join(os.path.dirname(__file__), "data")

        # 第1步：导入学校数据（490所，含985/211/双非，A区+B区）
        with open(os.path.join(data_dir, "schools.json"), "r", encoding="utf-8") as f:
            schools_data = json.load(f)
            for item in schools_data:
                db.add(School(**item))
            db.commit()
            print(f"导入 {len(schools_data)} 所学校")

        # 第2步：导入专业数据（61个，覆盖8大学科门类）
        with open(os.path.join(data_dir, "majors.json"), "r", encoding="utf-8") as f:
            majors_data = json.load(f)
            for item in majors_data:
                db.add(Major(**item))
            db.commit()
            print(f"导入 {len(majors_data)} 个专业")

        # 第3步：导入国家线数据（2022-2026年，8大门类，A/B区）
        with open(os.path.join(data_dir, "score_lines.json"), "r", encoding="utf-8") as f:
            lines_data = json.load(f)
            for item in lines_data:
                db.add(ScoreLine(**item))
            db.commit()
            print(f"导入 {len(lines_data)} 条分数线数据")

        # 第4步：导入调剂数据（需要关联 school_id 和 major_id）
        # 每条数据包含：学校、专业、年份、名额、分数、国家线、学位类型、
        # 数学/英语类型、学历歧视程度、调剂录取比例等字段
        with open(os.path.join(data_dir, "tiaoji_data.json"), "r", encoding="utf-8") as f:
            tiaoji_data = json.load(f)
            for item in tiaoji_data:
                # 通过学校名称查找对应的 school_id
                school = db.query(School).filter(School.name == item["school_name"]).first()
                # 通过专业代码查找对应的 major_id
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
    """应用生命周期管理：启动时自动建表和导入数据"""
    # 根据 ORM 模型自动创建所有数据库表
    Base.metadata.create_all(bind=engine)
    print("数据库表创建完成")
    # 首次启动时从 JSON 导入初始数据
    load_initial_data()
    yield
    print("应用关闭")


# 创建 FastAPI 应用实例
app = FastAPI(
    title="考研调剂信息智能聚合平台",
    description="帮助考研调剂考生聚合调剂信息、智能匹配推荐学校的API",
    version="3.0.0",
    lifespan=lifespan,
)

# 配置 CORS 跨域（允许前端 Vite 开发服务器访问后端 API）
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册 4 个 API 路由模块
from app.api.schools import router as schools_router      # 院校库 API
from app.api.tiaoji import router as tiaoji_router        # 调剂信息 API
from app.api.recommend import router as recommend_router   # 智能推荐 API
from app.api.stats import router as stats_router          # 统计分析 API

app.include_router(schools_router)
app.include_router(tiaoji_router)
app.include_router(recommend_router)
app.include_router(stats_router)


@app.get("/", tags=["根路径"])
def root():
    """API 根路径，返回欢迎信息和版本号"""
    return {
        "message": "考研调剂信息智能聚合平台 API",
        "docs": "访问 /docs 查看API文档",
        "version": "3.0.0",
    }
