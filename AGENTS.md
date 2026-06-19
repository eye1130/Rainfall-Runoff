# 入库流量简易计算 — 项目规则

## 项目一句话
基于径流系数法 Q=CIA 的降雨径流计算工具，科室 3-5 人在局域网内使用。

## 技术栈
- 后端：Python 3.10+，Flask，Flask-SQLAlchemy
- 数据库：SQLite（文件即数据库，零配置）
- 前端：Bootstrap 5 + ECharts 5
- 数据处理：pandas，openpyxl

## 目录结构
```
/
├── AGENTS.md              # 本项目规则
├── 需求文档.md
├── 技术方案.md
├── requirements.txt       # Python 依赖
├── run.py                 # 启动入口
├── install.bat            # 一键安装启动脚本
├── app/
│   ├── __init__.py        # Flask 工厂函数
│   ├── config.py          # 配置
│   ├── models.py          # 数据模型
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── basin.py       # 流域参数 CRUD
│   │   ├── rainfall.py    # 降雨数据管理+导入
│   │   ├── calculate.py   # 径流计算
│   │   └── report.py      # 报表导出
│   ├── services/
│   │   ├── calculator.py  # 径流计算核心逻辑
│   │   ├── importer.py    # 多来源数据导入引擎
│   │   └── exporter.py    # 报表导出服务
│   ├── templates/         # Jinja2 模板
│   └── static/            # CSS/JS
└── data/                  # SQLite 数据库文件目录
```

## 代码规范
- 不要加注释（除非函数功能无法从命名理解）
- 中文 UI 文本，英文代码（变量名、函数名、类名用英文）
- 路由使用蓝图（Blueprint）组织
- 数据库操作在 routes 层通过 services 调用，不在 routes 里直接写 SQL
- 前后端不分离，Jinja2 渲染模板 + ECharts 前端绘图

## 关键算法
径流系数法（推理公式法）：
```
Q = C × I × A / 3.6
```
- Q：入库流量（m³/s）
- C：径流系数（0~1）
- I：降雨强度（mm/h）
- A：集雨面积（km²）
- 3.6：单位换算系数

## 验证命令
```bash
# 安装依赖
pip install -r requirements.txt

# 启动（开发模式）
python run.py

# 启动后浏览器访问
# http://localhost:5000
```

## 设计原则
- 以**最简单直接**的方式解决问题，不要过度工程
- 数据导入支持同类模板自动识别，不同格式手动映射
- 所有操作应在 3 次点击以内完成
