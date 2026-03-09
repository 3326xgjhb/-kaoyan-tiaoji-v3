"""应用配置文件"""
import os
from dotenv import load_dotenv

# 加载 .env 文件
_base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
load_dotenv(os.path.join(_base_dir, ".env"))

# 数据库使用绝对路径，避免工作目录问题
_default_db = f"sqlite:///{os.path.join(_base_dir, 'kaoyan_tiaoji.db')}"
DATABASE_URL = os.getenv("DATABASE_URL", _default_db)
if DATABASE_URL == "sqlite:///./kaoyan_tiaoji.db":
    DATABASE_URL = _default_db

REDIS_URL = os.getenv("REDIS_URL", None)
APP_ENV = os.getenv("APP_ENV", "development")
APP_PORT = int(os.getenv("APP_PORT", 8000))
