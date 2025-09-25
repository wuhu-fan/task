"""
任务管理系统业务服务层
处理所有业务逻辑和数据操作
"""

import json
import os
import aiofiles
from typing import List, Optional
from datetime import datetime, date
from app.models import (
    Task, TaskRequest, TaskStats, TaskStatus, TaskPriority, TaskCategory
)

# ============= 基础服务类 =============
class BaseService:
    """基础服务类，提供JSON文件操作"""
    
    def __init__(self, data_file: str):
        self.data_file = data_file
        self.ensure_data_directory()
    
    def ensure_data_directory(self):
        """确保数据目录存在"""
        os.makedirs("data", exist_ok=True)
    
    async def load_data(self) -> List[dict]:
        """从JSON文件加载数据"""
        if not os.path.exists(self.data_file):
            return []
        
        try:
            async with aiofiles.open(self.data_file, 'r', encoding='utf-8') as f:
                content = await f.read()
                return json.loads(content) if content.strip() else []
        except Exception as e:
            print(f"加载数据失败 {self.data_file}: {e}")
            return []
    
    async def save_data(self, data: List[dict]):
        """保存数据到JSON文件"""
        try:
            async with aiofiles.open(self.data_file, 'w', encoding='utf-8') as f:
                await f.write(json.dumps(data, ensure_ascii=False, indent=2, default=str))
        except Exception as e:
            print(f"保存数据失败 {self.data_file}: {e}")
            raise

# ============= 任务服务 =============
class TaskService(BaseService):
    """任务管理服务"""
    
    def __init__(self):
        super().__init__("data/tasks.json")
        self.next_id = 1
    
    async def _get_next_id(self) -> int:
        """获取下一个ID"""
        tasks_data = await self.load_data()
        if tasks_data:
            self.next_id = max(task.get('id', 0) for task in tasks_data) + 1
        return self.next_id
    
    def _dict_to_task(self, data: dict) -> Task:
        """将字典转换为Task对象"""
        # 处理日期字段
        if isinstance(data.get('due_date'), str):
            try:
                data['due_date'] = datetime.fromisoformat(data['due_date']).date()
            except:
                data['due_date'] = None
        
        # 处理时间戳字段
        for field in ['created_at', 'updated_at', 'completed_date']:
            if isinstance(data.get(field), str):
                try:
                    data[field] = datetime.fromisoformat(data[field])
                except:
                    data[field] = None
        
        # 确保tags是列表
        if not isinstance(data.get('tags'), list):
            data['tags'] = []
        
        return Task(**data)
    
    def _task_to_dict(self, task: Task) -> dict:
        """将Task对象转换为字典"""
        data = task.dict()
        # 确保日期和时间格式正确
        if data.get('due_date'):
            data['due_date'] = data['due_date'].isoformat() if isinstance(data['due_date'], date) else data['due_date']
        for field in ['created_at', 'updated_at', 'completed_date']:
            if data.get(field):
                data[field] = data[field].isoformat() if isinstance(data[field], datetime) else data[field]
        return data
    
    async def get_all_tasks(self) -> List[Task]:
        """获取所有任务"""
        tasks_data = await self.load_data()
        return [self._dict_to_task(task_data) for task_data in tasks_data]
    
    async def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """根据ID获取任务"""
        tasks_data = await self.load_data()
        for task_data in tasks_data:
            if task_data.get('id') == task_id:
                return self._dict_to_task(task_data)
        return None
    
    async def create_task(self, task_request: TaskRequest) -> Task:
        """创建新任务"""
        # 创建Task对象
        task = Task(
            id=await self._get_next_id(),
            title=task_request.title,
            description=task_request.description,
            status=TaskStatus.PENDING,
            priority=task_request.priority,
            category=task_request.category,
            due_date=task_request.due_date,
            created_at=datetime.now(),
            updated_at=datetime.now(),
            is_completed=False,
            tags=task_request.tags or []
        )
        
        # 保存到文件
        tasks_data = await self.load_data()
        tasks_data.append(self._task_to_dict(task))
        await self.save_data(tasks_data)
        
        return task
    
    async def update_task(self, task_id: int, task_request: TaskRequest) -> Optional[Task]:
        """更新任务"""
        tasks_data = await self.load_data()
        
        for i, task_data in enumerate(tasks_data):
            if task_data.get('id') == task_id:
                # 保留原有的状态和时间戳
                original_status = task_data.get('status', TaskStatus.PENDING)
                original_completed_date = task_data.get('completed_date')
                
                # 更新字段
                task_data.update({
                    'title': task_request.title,
                    'description': task_request.description,
                    'priority': task_request.priority,
                    'category': task_request.category,
                    'due_date': task_request.due_date.isoformat() if task_request.due_date else None,
                    'tags': task_request.tags or [],
                    'updated_at': datetime.now().isoformat()
                })
                
                # 保持原有状态
                task_data['status'] = original_status
                task_data['completed_date'] = original_completed_date
                task_data['is_completed'] = original_status == TaskStatus.COMPLETED
                
                await self.save_data(tasks_data)
                return self._dict_to_task(task_data)
        
        return None
    
    async def update_task_status(self, task_id: int, status: TaskStatus) -> Optional[Task]:
        """更新任务状态"""
        tasks_data = await self.load_data()
        
        for i, task_data in enumerate(tasks_data):
            if task_data.get('id') == task_id:
                # 更新状态
                task_data['status'] = status
                task_data['is_completed'] = status == TaskStatus.COMPLETED
                task_data['updated_at'] = datetime.now().isoformat()
                
                # 如果标记为完成，设置完成时间
                if status == TaskStatus.COMPLETED:
                    task_data['completed_date'] = datetime.now().isoformat()
                elif status != TaskStatus.COMPLETED:
                    task_data['completed_date'] = None
                
                await self.save_data(tasks_data)
                return self._dict_to_task(task_data)
        
        return None
    
    async def toggle_task_completion(self, task_id: int) -> Optional[Task]:
        """切换任务完成状态"""
        task = await self.get_task_by_id(task_id)
        if not task:
            return None
        
        new_status = TaskStatus.COMPLETED if not task.is_completed else TaskStatus.PENDING
        return await self.update_task_status(task_id, new_status)
    
    async def delete_task(self, task_id: int) -> bool:
        """删除任务"""
        tasks_data = await self.load_data()
        original_length = len(tasks_data)
        
        tasks_data = [task for task in tasks_data if task.get('id') != task_id]
        
        if len(tasks_data) < original_length:
            await self.save_data(tasks_data)
            return True
        return False
    
    async def search_tasks(self, keyword: str) -> List[Task]:
        """搜索任务"""
        tasks = await self.get_all_tasks()
        keyword = keyword.lower()
        
        return [
            task for task in tasks
            if keyword in task.title.lower() or
               (task.description and keyword in task.description.lower()) or
               any(keyword in tag.lower() for tag in task.tags)
        ]
    
    async def get_tasks_by_status(self, status: TaskStatus) -> List[Task]:
        """根据状态获取任务"""
        tasks = await self.get_all_tasks()
        return [task for task in tasks if task.status == status]
    
    async def get_tasks_by_priority(self, priority: TaskPriority) -> List[Task]:
        """根据优先级获取任务"""
        tasks = await self.get_all_tasks()
        return [task for task in tasks if task.priority == priority]
    
    async def get_tasks_by_category(self, category: TaskCategory) -> List[Task]:
        """根据分类获取任务"""
        tasks = await self.get_all_tasks()
        return [task for task in tasks if task.category == category]
    
    async def get_overdue_tasks(self) -> List[Task]:
        """获取逾期任务"""
        tasks = await self.get_all_tasks()
        today = date.today()
        
        return [
            task for task in tasks
            if task.due_date and task.due_date < today and not task.is_completed
        ]
    
    async def get_tasks_due_today(self) -> List[Task]:
        """获取今天到期的任务"""
        tasks = await self.get_all_tasks()
        today = date.today()
        
        return [
            task for task in tasks
            if task.due_date == today and not task.is_completed
        ]
    
    async def get_completed_tasks(self) -> List[Task]:
        """获取已完成任务"""
        return await self.get_tasks_by_status(TaskStatus.COMPLETED)
    
    async def get_pending_tasks(self) -> List[Task]:
        """获取待处理任务"""
        return await self.get_tasks_by_status(TaskStatus.PENDING)

# ============= 统计服务 =============
class StatsService:
    """统计信息服务"""
    
    def __init__(self):
        self.task_service = TaskService()
    
    async def get_task_stats(self) -> TaskStats:
        """获取任务统计信息"""
        # 获取所有任务
        tasks = await self.task_service.get_all_tasks()
        
        total_tasks = len(tasks)
        
        # 按状态统计
        pending_tasks = len([t for t in tasks if t.status == TaskStatus.PENDING])
        in_progress_tasks = len([t for t in tasks if t.status == TaskStatus.IN_PROGRESS])
        completed_tasks = len([t for t in tasks if t.status == TaskStatus.COMPLETED])
        cancelled_tasks = len([t for t in tasks if t.status == TaskStatus.CANCELLED])
        
        # 逾期任务
        today = date.today()
        overdue_tasks = len([
            t for t in tasks
            if t.due_date and t.due_date < today and not t.is_completed
        ])
        
        # 完成率
        completion_rate = (completed_tasks / total_tasks) if total_tasks > 0 else 0.0
        
        # 按优先级统计
        urgent_tasks = len([t for t in tasks if t.priority == TaskPriority.URGENT])
        high_priority_tasks = len([t for t in tasks if t.priority == TaskPriority.HIGH])
        medium_priority_tasks = len([t for t in tasks if t.priority == TaskPriority.MEDIUM])
        low_priority_tasks = len([t for t in tasks if t.priority == TaskPriority.LOW])
        
        # 按分类统计
        work_tasks = len([t for t in tasks if t.category == TaskCategory.WORK])
        personal_tasks = len([t for t in tasks if t.category == TaskCategory.PERSONAL])
        study_tasks = len([t for t in tasks if t.category == TaskCategory.STUDY])
        other_tasks = len([t for t in tasks if t.category in [TaskCategory.HEALTH, TaskCategory.SHOPPING, TaskCategory.OTHER]])
        
        return TaskStats(
            total_tasks=total_tasks,
            pending_tasks=pending_tasks,
            in_progress_tasks=in_progress_tasks,
            completed_tasks=completed_tasks,
            cancelled_tasks=cancelled_tasks,
            overdue_tasks=overdue_tasks,
            completion_rate=round(completion_rate, 2),
            urgent_tasks=urgent_tasks,
            high_priority_tasks=high_priority_tasks,
            medium_priority_tasks=medium_priority_tasks,
            low_priority_tasks=low_priority_tasks,
            work_tasks=work_tasks,
            personal_tasks=personal_tasks,
            study_tasks=study_tasks,
            other_tasks=other_tasks
        )
