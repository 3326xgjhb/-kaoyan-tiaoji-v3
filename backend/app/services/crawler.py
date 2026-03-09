"""爬虫服务（预留，开发阶段使用JSON静态数据）"""


def run_crawler():
    """手动触发爬虫（暂未实现）"""
    return {"status": "not_implemented", "message": "爬虫功能开发中，当前使用静态JSON数据"}


def get_crawler_status():
    """获取爬虫状态"""
    return {"status": "idle", "last_run": None, "message": "爬虫功能开发中"}
