"""
Task Manager System - FastAPI Backend
ISYS3001 配置管理和采购管理演示项目
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import uvicorn
import os
from datetime import datetime
from typing import List, Optional

from app.models import Task, TaskRequest, TaskStatusUpdate, ApiResponse, TaskStats, TaskStatus, TaskPriority, TaskCategory
from app.services import TaskService, StatsService

# 创建FastAPI应用
app = FastAPI(
    title="Task Manager System",
    description="ISYS3001 配置管理演示项目 - 任务管理系统",
    version="1.0.0"
)

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 挂载静态文件
app.mount("/static", StaticFiles(directory="frontend"), name="static")

# 初始化服务
task_service = TaskService()
stats_service = StatsService()

# 首页路由
@app.get("/")
async def read_index():
    """服务前端页面"""
    return FileResponse('frontend/index.html')

# ============= 健康检查 =============
@app.get("/api/health")
async def health_check():
    """健康检查端点"""
    return ApiResponse(
        success=True,
        message="Task Management System is running normally",
        data={
            "status": "UP",
            "service": "Task Manager System API",
            "version": "1.0.0",
            "timestamp": datetime.now(),
            "description": "ISYS3001 Configuration Management Demo Project - Task Management System"
        }
    )

# ============= 任务管理API =============
@app.get("/api/tasks", response_model=ApiResponse[List[Task]])
async def get_all_tasks():
    """Get all tasks"""
    try:
        tasks = await task_service.get_all_tasks()
        return ApiResponse(success=True, message="Tasks retrieved successfully", data=tasks)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to retrieve tasks: {str(e)}")

@app.get("/api/tasks/{task_id}", response_model=ApiResponse[Task])
async def get_task_by_id(task_id: int):
    """Get task by ID"""
    try:
        task = await task_service.get_task_by_id(task_id)
        if task:
            return ApiResponse(success=True, message="Task retrieved successfully", data=task)
        else:
            raise HTTPException(status_code=404, detail="Task not found")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to retrieve task: {str(e)}")

@app.post("/api/tasks", response_model=ApiResponse[Task])
async def create_task(task_request: TaskRequest):
    """Create new task"""
    try:
        task = await task_service.create_task(task_request)
        return ApiResponse(success=True, message="Task created successfully", data=task)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to create task: {str(e)}")

@app.put("/api/tasks/{task_id}", response_model=ApiResponse[Task])
async def update_task(task_id: int, task_request: TaskRequest):
    """Update task"""
    try:
        task = await task_service.update_task(task_id, task_request)
        if task:
            return ApiResponse(success=True, message="Task updated successfully", data=task)
        else:
            raise HTTPException(status_code=404, detail="Task not found")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to update task: {str(e)}")

@app.patch("/api/tasks/{task_id}/status", response_model=ApiResponse[Task])
async def update_task_status(task_id: int, status_update: TaskStatusUpdate):
    """Update task status"""
    try:
        task = await task_service.update_task_status(task_id, status_update.status)
        if task:
            return ApiResponse(success=True, message="Task status updated successfully", data=task)
        else:
            raise HTTPException(status_code=404, detail="Task not found")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to update task status: {str(e)}")

@app.patch("/api/tasks/{task_id}/toggle", response_model=ApiResponse[Task])
async def toggle_task_completion(task_id: int):
    """Toggle task completion status"""
    try:
        task = await task_service.toggle_task_completion(task_id)
        if task:
            action = "completed" if task.is_completed else "marked as pending"
            return ApiResponse(success=True, message=f"Task {action} successfully", data=task)
        else:
            raise HTTPException(status_code=404, detail="Task not found")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to toggle task status: {str(e)}")

@app.delete("/api/tasks/{task_id}", response_model=ApiResponse)
async def delete_task(task_id: int):
    """Delete task"""
    try:
        success = await task_service.delete_task(task_id)
        if success:
            return ApiResponse(success=True, message="Task deleted successfully")
        else:
            raise HTTPException(status_code=404, detail="Task not found")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to delete task: {str(e)}")

# ============= 任务查询API =============
@app.get("/api/tasks/search", response_model=ApiResponse[List[Task]])
async def search_tasks(keyword: str):
    """搜索任务"""
    try:
        tasks = await task_service.search_tasks(keyword)
        return ApiResponse(success=True, message="搜索任务成功", data=tasks)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"搜索任务失败: {str(e)}")

@app.get("/api/tasks/status/{status}", response_model=ApiResponse[List[Task]])
async def get_tasks_by_status(status: TaskStatus):
    """根据状态获取任务"""
    try:
        tasks = await task_service.get_tasks_by_status(status)
        return ApiResponse(success=True, message="获取任务成功", data=tasks)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取任务失败: {str(e)}")

@app.get("/api/tasks/priority/{priority}", response_model=ApiResponse[List[Task]])
async def get_tasks_by_priority(priority: TaskPriority):
    """根据优先级获取任务"""
    try:
        tasks = await task_service.get_tasks_by_priority(priority)
        return ApiResponse(success=True, message="获取任务成功", data=tasks)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取任务失败: {str(e)}")

@app.get("/api/tasks/category/{category}", response_model=ApiResponse[List[Task]])
async def get_tasks_by_category(category: TaskCategory):
    """根据分类获取任务"""
    try:
        tasks = await task_service.get_tasks_by_category(category)
        return ApiResponse(success=True, message="获取任务成功", data=tasks)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取任务失败: {str(e)}")

@app.get("/api/tasks/overdue", response_model=ApiResponse[List[Task]])
async def get_overdue_tasks():
    """获取逾期任务"""
    try:
        tasks = await task_service.get_overdue_tasks()
        return ApiResponse(success=True, message="获取逾期任务成功", data=tasks)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取逾期任务失败: {str(e)}")

@app.get("/api/tasks/due-today", response_model=ApiResponse[List[Task]])
async def get_tasks_due_today():
    """获取今天到期的任务"""
    try:
        tasks = await task_service.get_tasks_due_today()
        return ApiResponse(success=True, message="获取今日任务成功", data=tasks)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取今日任务失败: {str(e)}")

@app.get("/api/tasks/completed", response_model=ApiResponse[List[Task]])
async def get_completed_tasks():
    """获取已完成任务"""
    try:
        tasks = await task_service.get_completed_tasks()
        return ApiResponse(success=True, message="获取已完成任务成功", data=tasks)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取已完成任务失败: {str(e)}")

@app.get("/api/tasks/pending", response_model=ApiResponse[List[Task]])
async def get_pending_tasks():
    """获取待处理任务"""
    try:
        tasks = await task_service.get_pending_tasks()
        return ApiResponse(success=True, message="获取待处理任务成功", data=tasks)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取待处理任务失败: {str(e)}")

# ============= 统计信息API =============
@app.get("/api/stats", response_model=ApiResponse[TaskStats])
async def get_task_stats():
    """获取任务统计信息"""
    try:
        stats = await stats_service.get_task_stats()
        return ApiResponse(success=True, message="获取统计信息成功", data=stats)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取统计信息失败: {str(e)}")

# 启动服务器
if __name__ == "__main__":
    print("""
╔════════════════════════════════════════════════════════════╗
║                任务管理系统启动成功                          ║
║                                                            ║
║  🚀 FastAPI服务器: http://localhost:8000                   ║
║  🏥 健康检查: http://localhost:8000/api/health              ║
║  📝 任务API: http://localhost:8000/api/tasks               ║
║  📊 统计API: http://localhost:8000/api/stats               ║
║  📖 API文档: http://localhost:8000/docs                    ║
║                                                            ║
║  ISYS3001 配置管理演示项目 - Python FastAPI版本             ║
╚════════════════════════════════════════════════════════════╝
    """)
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
