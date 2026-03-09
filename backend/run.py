"""后端启动脚本"""
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    print("正在启动后端服务...", flush=True)
    import uvicorn
    print("uvicorn 导入成功", flush=True)
    from app.main import app
    print("app 导入成功，开始启动服务器...", flush=True)
    uvicorn.run(app, host="127.0.0.1", port=8000, log_level="info")
except Exception as e:
    print(f"启动失败: {e}", flush=True)
    import traceback
    traceback.print_exc()
