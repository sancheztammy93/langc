# 双AI协作系统

这是一个基于FastAPI的双AI协作系统，实现了AI助手与用户的智能对话，并通过持续学习来优化用户体验。

## 主要特性

- 智能对话：基于GPT-4/Claude的对话引擎
- 用户画像：自动学习用户偏好和习惯
- 持续优化：通过反馈循环不断改进交互体验
- 安全可靠：完整的用户认证和数据保护机制

## 技术栈

- FastAPI：高性能异步Web框架
- TimescaleDB：时序数据存储（聊天记录）
- Neo4j：图数据库（用户画像）
- Sentence-Transformers：文本向量化
- SpaCy：自然语言处理

## 快速开始

1. 安装依赖：
```bash
pip install -r requirements.txt
python -m spacy download zh_core_web_sm
```

2. 配置环境变量：
创建 `.env` 文件并设置必要的环境变量：
```env
SECRET_KEY=your-secret-key
TIMESCALEDB_URL=your-timescaledb-url
NEO4J_URL=your-neo4j-url
```

3. 启动服务：
```bash
uvicorn app.main:app --reload
```

## API文档

启动服务后访问：
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 主要模块

1. 聊天引擎 (`app/ai/chat_engine.py`)
   - 负责处理用户输入
   - 生成智能回复
   - 触发用户画像更新

2. 画像引擎 (`app/ai/profile_manager.py`)
   - 维护用户画像
   - 特征提取
   - 渐进式学习

3. API路由
   - `/api/chat/*`: 聊天相关接口
   - `/api/profile/*`: 用户画像相关接口

## 贡献指南

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request 