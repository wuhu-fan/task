"""
任务管理系统数据模型
使用Pydantic进行数据验证和序列化
"""

from pydantic import BaseModel, Field
from typing import Optional, List, Generic, TypeVar
from datetime import datetime, date
from enum import Enum

# 泛型类型
T = TypeVar('T')

# ============= 枚举定义 =============
class TaskStatus(str, Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"

class TaskPriority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"

class TaskCategory(str, Enum):
    WORK = "work"
    PERSONAL = "personal"
    STUDY = "study"
    HEALTH = "health"
    SHOPPING = "shopping"
    OTHER = "other"

# ============= 核心模型 =============
class Task(BaseModel):
    """任务模型"""
    id: Optional[int] = None
    title: str = Field(..., min_length=1, max_length=200, description="任务标题")
    description: Optional[str] = Field(None, max_length=1000, description="任务描述")
    status: TaskStatus = Field(TaskStatus.PENDING, description="任务状态")
    priority: TaskPriority = Field(TaskPriority.MEDIUM, description="任务优先级")
    category: TaskCategory = Field(TaskCategory.OTHER, description="任务分类")
    due_date: Optional[date] = Field(None, description="截止日期")
    completed_date: Optional[datetime] = Field(None, description="完成时间")
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    is_completed: bool = Field(False, description="是否已完成")
    tags: Optional[List[str]] = Field(default_factory=list, description="标签列表")

    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat(),
            date: lambda v: v.isoformat()
        }

# ============= 请求模型 =============
class TaskRequest(BaseModel):
    """任务创建/更新请求"""
    title: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=1000)
    priority: TaskPriority = Field(TaskPriority.MEDIUM)
    category: TaskCategory = Field(TaskCategory.OTHER)
    due_date: Optional[date] = None
    tags: Optional[List[str]] = Field(default_factory=list)

class TaskStatusUpdate(BaseModel):
    """任务状态更新请求"""
    status: TaskStatus

# ============= 响应模型 =============
class ApiResponse(BaseModel, Generic[T]):
    """统一API响应格式"""
    success: bool
    message: str
    data: Optional[T] = None
    timestamp: Optional[datetime] = Field(default_factory=datetime.now)
    error_code: Optional[str] = None

    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }

class TaskStats(BaseModel):
    """任务统计信息"""
    total_tasks: int = Field(0, description="总任务数")
    pending_tasks: int = Field(0, description="待处理任务数")
    in_progress_tasks: int = Field(0, description="进行中任务数")
    completed_tasks: int = Field(0, description="已完成任务数")
    cancelled_tasks: int = Field(0, description="已取消任务数")
    overdue_tasks: int = Field(0, description="逾期任务数")
    completion_rate: float = Field(0.0, description="完成率")
    
    # 按优先级统计
    urgent_tasks: int = Field(0, description="紧急任务数")
    high_priority_tasks: int = Field(0, description="高优先级任务数")
    medium_priority_tasks: int = Field(0, description="中优先级任务数")
    low_priority_tasks: int = Field(0, description="低优先级任务数")
    
    # 按分类统计
    work_tasks: int = Field(0, description="工作任务数")
    personal_tasks: int = Field(0, description="个人任务数")
    study_tasks: int = Field(0, description="学习任务数")
    other_tasks: int = Field(0, description="其他任务数")

# ============= 辅助函数 =============
def get_priority_display_name(priority: TaskPriority) -> str:
    """获取优先级显示名称"""
    display_names = {
        TaskPriority.LOW: "低",
        TaskPriority.MEDIUM: "中",
        TaskPriority.HIGH: "高",
        TaskPriority.URGENT: "紧急"
    }
    return display_names.get(priority, "未知")

def get_status_display_name(status: TaskStatus) -> str:
    """获取状态显示名称"""
    display_names = {
        TaskStatus.PENDING: "待处理",
        TaskStatus.IN_PROGRESS: "进行中",
        TaskStatus.COMPLETED: "已完成",
        TaskStatus.CANCELLED: "已取消"
    }
    return display_names.get(status, "未知")

def get_category_display_name(category: TaskCategory) -> str:
    """获取分类显示名称"""
    display_names = {
        TaskCategory.WORK: "工作",
        TaskCategory.PERSONAL: "个人",
        TaskCategory.STUDY: "学习",
        TaskCategory.HEALTH: "健康",
        TaskCategory.SHOPPING: "购物",
        TaskCategory.OTHER: "其他"
    }
    return display_names.get(category, "未知")

def get_priority_color(priority: TaskPriority) -> str:
    """获取优先级颜色"""
    colors = {
        TaskPriority.LOW: "#28a745",      # 绿色
        TaskPriority.MEDIUM: "#ffc107",   # 黄色
        TaskPriority.HIGH: "#fd7e14",     # 橙色
        TaskPriority.URGENT: "#dc3545"    # 红色
    }
    return colors.get(priority, "#6c757d")

def get_status_color(status: TaskStatus) -> str:
    """获取状态颜色"""
    colors = {
        TaskStatus.PENDING: "#6c757d",      # 灰色
        TaskStatus.IN_PROGRESS: "#007bff",  # 蓝色
        TaskStatus.COMPLETED: "#28a745",    # 绿色
        TaskStatus.CANCELLED: "#dc3545"     # 红色
    }
    return colors.get(status, "#6c757d")
