# 任务管理系统 (Task Manager System)

ISYS3001 配置管理和采购管理演示项目 - 学生1

## 项目简介

这是一个基于Python FastAPI和前端三件套(HTML/CSS/JavaScript)开发的现代化任务管理系统，用于演示配置管理和采购管理的实际应用。

## 技术栈

- **后端**: Python 3.8+, FastAPI, Pydantic, Uvicorn
- **前端**: HTML5, CSS3, JavaScript (ES6+)
- **数据存储**: JSON文件 (模拟数据库)
- **异步处理**: aiofiles, async/await
- **API文档**: 自动生成的OpenAPI/Swagger文档
- **配置管理**: Git, 环境配置文件

## 功能特性

### 📝 任务管理
- 任务增删改查 (CRUD操作)
- 任务状态管理 (待处理、进行中、已完成、已取消)
- 任务优先级设置 (低、中、高、紧急)
- 任务分类管理 (工作、个人、学习、健康、购物等)
- 任务截止日期设置
- 任务标签系统

### 🔍 任务查询
- 实时搜索功能 (按标题、描述、标签搜索)
- 状态过滤 (显示特定状态的任务)
- 优先级过滤
- 分类过滤
- 逾期任务查询
- 今日到期任务查询

### 📊 统计分析
- 任务完成率统计
- 按状态分类统计
- 按优先级分类统计
- 按分类统计
- 逾期任务统计
- 实时数据更新

### 🎯 用户体验
- 响应式设计，支持移动端
- 直观的用户界面
- 实时状态更新
- 任务完成动画效果
- 键盘快捷键支持

## 项目结构

```
task-manager/
├── app/                    # FastAPI应用
│   ├── __init__.py
│   ├── main.py            # 主应用和路由
│   ├── models.py          # Pydantic数据模型
│   └── services.py        # 业务逻辑服务层
├── frontend/              # 前端静态文件
│   ├── index.html         # 主页面
│   ├── styles.css         # 样式文件
│   └── script.js          # JavaScript逻辑
├── data/                  # JSON数据文件
│   └── tasks.json         # 任务数据
├── config/                # 配置文件
├── deployment/            # 部署脚本
├── requirements.txt       # Python依赖
├── start.py              # 启动脚本
└── README.md
```

## 安装和运行

### 环境要求
- Python 3.8 或更高版本
- pip (Python包管理器)

### 安装步骤
1. 克隆仓库到本地
```bash
git clone <repository-url>
cd task-manager
```

2. 安装Python依赖
```bash
pip install -r requirements.txt
```

3. 启动服务器
```bash
python start.py
```
或者
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

4. 访问应用
- 前端界面: http://localhost:8000
- API文档: http://localhost:8000/docs
- 健康检查: http://localhost:8000/api/health

## API端点

### 基础任务管理
- `GET /api/tasks` - 获取所有任务
- `POST /api/tasks` - 创建新任务
- `GET /api/tasks/{id}` - 获取指定任务
- `PUT /api/tasks/{id}` - 更新任务
- `DELETE /api/tasks/{id}` - 删除任务

### 任务状态管理
- `PATCH /api/tasks/{id}/status` - 更新任务状态
- `PATCH /api/tasks/{id}/toggle` - 切换任务完成状态

### 任务查询
- `GET /api/tasks/search?keyword=` - 搜索任务
- `GET /api/tasks/status/{status}` - 按状态获取任务
- `GET /api/tasks/priority/{priority}` - 按优先级获取任务
- `GET /api/tasks/category/{category}` - 按分类获取任务
- `GET /api/tasks/overdue` - 获取逾期任务
- `GET /api/tasks/due-today` - 获取今日到期任务
- `GET /api/tasks/completed` - 获取已完成任务
- `GET /api/tasks/pending` - 获取待处理任务

### 统计信息
- `GET /api/stats` - 获取任务统计信息
- `GET /api/health` - 健康检查

## 数据模型

### 任务 (Task)
```python
{
    "id": 1,
    "title": "任务标题",
    "description": "任务描述",
    "status": "pending|in_progress|completed|cancelled",
    "priority": "low|medium|high|urgent",
    "category": "work|personal|study|health|shopping|other",
    "due_date": "2024-02-15",
    "completed_date": "2024-02-10T15:30:00",
    "created_at": "2024-01-01T10:00:00",
    "updated_at": "2024-01-01T10:00:00",
    "is_completed": false,
    "tags": ["标签1", "标签2"]
}
```

### 任务统计 (TaskStats)
```python
{
    "total_tasks": 10,
    "pending_tasks": 3,
    "in_progress_tasks": 2,
    "completed_tasks": 4,
    "cancelled_tasks": 1,
    "overdue_tasks": 1,
    "completion_rate": 0.4,
    "urgent_tasks": 1,
    "high_priority_tasks": 2,
    "medium_priority_tasks": 5,
    "low_priority_tasks": 2
}
```

## 分支策略

- `main`: 主分支，稳定版本
- `develop`: 开发分支
- `feature/*`: 功能分支
- `hotfix/*`: 热修复分支

## 配置管理实践

本项目实施了以下配置管理实践：

### 版本控制
- Git版本控制和分支管理
- 提交信息规范化 (feat/fix/docs/style/refactor)
- 功能分支开发模式
- 代码审查流程

### 环境配置
- 开发/生产环境配置分离
- 环境变量管理
- 配置文件模板化
- 敏感信息保护

### 依赖管理
- requirements.txt管理Python依赖
- 版本锁定确保环境一致性
- 虚拟环境隔离
- 依赖安全性检查

### 代码质量
- 代码结构模块化
- API文档自动生成
- 错误处理和日志记录
- 单元测试覆盖

## 采购管理实践

### 技术选型决策
- **FastAPI vs Flask/Django**: 选择FastAPI因其现代化、高性能、类型提示支持
- **JSON文件 vs 数据库**: 选择JSON文件简化部署，适合演示项目
- **Pydantic**: 数据验证和序列化，提高代码质量和API文档质量

### 工具和服务采购
- **开发工具**: Python, VS Code, Git
- **部署平台**: 本地部署，可扩展到云平台 (AWS, Azure, GCP)
- **监控工具**: 内置健康检查端点，可集成Prometheus/Grafana

### 成本效益分析
- **开发成本**: 使用开源技术栈，降低许可成本
- **维护成本**: 简化的架构，降低运维复杂度
- **扩展成本**: 模块化设计，支持渐进式扩展

## 开发进度

### 已完成功能
- [x] FastAPI后端架构搭建
- [x] Pydantic数据模型定义
- [x] 任务完整CRUD操作
- [x] 任务状态管理
- [x] 任务查询和过滤
- [x] 统计信息API
- [x] 前端界面和交互
- [x] JSON文件数据持久化
- [x] API文档自动生成
- [x] 响应式设计

### 待优化功能
- [ ] 用户认证和授权
- [ ] 任务分享功能
- [ ] 邮件提醒功能
- [ ] 数据导出功能
- [ ] 批量操作功能
- [ ] 任务模板功能

## 测试策略

### 单元测试
- 服务层业务逻辑测试
- 数据模型验证测试
- API端点功能测试

### 集成测试
- 前后端集成测试
- 数据持久化测试
- API响应格式测试

### 性能测试
- API响应时间测试
- 大量数据处理测试
- 并发访问测试

## 部署指南

### 本地部署
1. 安装依赖: `pip install -r requirements.txt`
2. 启动服务: `python start.py`
3. 访问应用: http://localhost:8000

### 生产部署
1. 使用Gunicorn作为WSGI服务器
2. 配置Nginx作为反向代理
3. 设置SSL证书
4. 配置日志和监控

## 许可证

本项目仅用于ISYS3001课程演示，不用于商业用途。

---

**ISYS3001 Managing Software Development Assignment**  
**Student 1 - Task Manager System**  
**Technology Stack: Python FastAPI + HTML/CSS/JavaScript**