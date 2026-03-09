"""
数据库连接和 Session 管理
========================
使用 SQLAlchemy ORM 管理数据库连接。
开发阶段使用 SQLite（零配置，数据存储在本地 .db 文件中）。
生产环境可切换为 MySQL，只需修改 .env 中的 DATABASE_URL。
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from app.config import DATABASE_URL

# 创建数据库引擎
# SQLite 需要设置 check_same_thread=False 以支持多线程访问
if DATABASE_URL.startswith("sqlite"):
    engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
else:
    engine = create_engine(DATABASE_URL)

# 创建数据库会话工厂
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    """所有 ORM 模型的基类"""
    pass


def get_db():
    """
    FastAPI 依赖注入函数：获取数据库 Session
    每个请求获取一个独立的 Session，请求结束后自动关闭
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
