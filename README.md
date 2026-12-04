# 智能机器人 (Intelligent Robot)

基于 **FastAPI + SQLAlchemy ORM + SQLite** 的后端服务与 **Vue 3 + Vite** 的前端工程。

> ⚠️ **当前状态说明**：本次前端仅为脚手架初始化，尚未接入后端 API。后端已提供完整的流式聊天接口与静态页面挂载。

## 📁 目录结构

项目采用前后端分离架构，根目录结构如下：

```text
intelligent-robot/
├── backend/              # 后端服务代码（FastAPI + ORM）
│   ├── static/           # 后端直接挂载的纯 HTML/CSS/JS 静态页面
│   ├── tests/            # pytest 离线测试用例
│   ├── .env              # 环境变量配置（含 API_KEY，已忽略提交）
│   ├── .env.example      # 环境变量模板
│   ├── chat.db           # SQLite 数据库文件（已忽略提交）
│   ├── config.py         # 配置加载
│   ├── conftest.py       # pytest 配置
│   ├── main.py           # FastAPI 入口、路由与 LLM 调用
│   ├── models.py         # SQLAlchemy ORM 模型（Session / Message）
│   ├── pytest.ini        # pytest 配置文件
│   ├── README.md         # 后端详细技术文档（ER 图、API 列表等）
│   ├── requirements.txt  # Python 依赖
│   └── store.py          # 数据库读写与事务管理
│
├── frontend/             # 前端 Vue 3 项目（Vite 脚手架）
│   ├── src/              # 前端源码
│   ├── index.html        # 前端入口
│   ├── package.json      # 前端依赖与脚本
│   └── vite.config.js    # Vite 配置
│
├── .chat_history.json    # 历史会话数据（已忽略提交）
├── .gitignore            # Git 忽略规则
└── README.md             # 本文件（项目总览与启动指南）