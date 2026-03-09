"""
后端启动脚本
============
使用方法：python run.py
启动后访问 http://127.0.0.1:8000/docs 查看 API 文档

首次启动会自动：
1. 创建 SQLite 数据库文件
2. 建立所有数据表
3. 从 JSON 文件导入 490所院校 + 61个专业 + 23000+条调剂数据
"""
import sys
import os

# 确保 backend 目录在 Python 路径中，以便正确导入 app 包
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    print("正在启动后端服务...", flush=True)
    import uvicorn
    print("uvicorn 导入成功", flush=True)
    from app.main import app
    print("app 导入成功，开始启动服务器...", flush=True)
    # 启动 FastAPI 服务，监听 8000 端口
    uvicorn.run(app, host="127.0.0.1", port=8000, log_level="info")
except Exception as e:
    print(f"启动失败: {e}", flush=True)
    import traceback
    traceback.print_exc()
