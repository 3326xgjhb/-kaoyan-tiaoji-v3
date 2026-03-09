# 考研调剂信息智能聚合平台 V3

一站式聚合全国考研调剂信息，智能匹配推荐院校，数据可视化辅助决策。

## 功能特性

- **490所院校**：覆盖全国985/211/双非，A区+B区
- **61个专业**：工学、理学、经济学、管理学、法学、教育学、文学、农学8大门类
- **23000+调剂数据**：含学硕/专硕、数学类型、英语类型、学历歧视、调剂比例
- **智能推荐**：输入分数和专业，AI算法匹配保底/稳妥/冲刺三档，展示近三年历史数据
- **数据可视化**：历年真实国家线趋势（2022-2026）、院校热度、省份分布

## 页面展示

### 首页
![首页](screenshots/01-home.png)

### 院校库（490所，支持分页/筛选）
![院校库](screenshots/02-schools.png)

### 调剂信息（23000+条，支持多维度筛选）
![调剂信息](screenshots/03-tiaoji.png)

### 智能推荐（保底/稳妥/冲刺三档 + 近三年历史数据）
![智能推荐](screenshots/04-recommend.png)

### 数据分析（国家线趋势/院校热度/省份分布）
![数据分析](screenshots/05-stats.png)

## 技术栈

- **前端**：Vue 3 + Vite + Element Plus + ECharts
- **后端**：Python FastAPI + SQLAlchemy + SQLite
- **推荐算法**：基于分数匹配度、专业相近度、调剂成功率、地区偏好的加权评分

## 快速启动

### 后端
```bash
cd backend
pip install -r requirements.txt
python run.py
```
后端运行在 http://127.0.0.1:8000 ，API文档访问 http://127.0.0.1:8000/docs

### 前端
```bash
cd frontend
npm install
npx vite
```
前端运行在 http://127.0.0.1:5173

## 项目结构

```
├── backend/
│   ├── app/
│   │   ├── api/            # API路由（学校/调剂/推荐/统计）
│   │   ├── models/         # 数据库模型
│   │   ├── schemas/        # Pydantic验证模型
│   │   ├── services/       # 业务逻辑（推荐算法）
│   │   ├── data/           # JSON数据（490所院校、61专业、23000+调剂数据）
│   │   ├── main.py         # FastAPI入口
│   │   ├── database.py     # 数据库连接
│   │   └── config.py       # 配置文件
│   ├── generate_data.py    # 数据生成脚本
│   ├── requirements.txt
│   └── run.py
└── frontend/
    ├── src/
    │   ├── views/           # 5个页面（首页/院校库/调剂信息/智能推荐/数据分析）
    │   ├── api/             # API请求封装
    │   ├── router/          # 路由配置
    │   └── App.vue
    ├── package.json
    └── vite.config.js
```
