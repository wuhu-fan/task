// Task Manager JavaScript
class TaskManager {
    constructor() {
        this.tasks = [];
        this.currentFilter = 'all';
        this.apiBaseUrl = '/api/tasks';
        this.init();
    }

    init() {
        this.loadTasks();
        this.bindEvents();
    }

    // 绑定事件
    bindEvents() {
        // 表单提交
        document.getElementById('taskForm').addEventListener('submit', (e) => {
            e.preventDefault();
            this.addTask();
        });

        // 过滤按钮
        document.querySelectorAll('.filter-btn').forEach(btn => {
            btn.addEventListener('click', (e) => {
                this.setFilter(e.target.dataset.filter);
            });
        });
    }

    // 添加任务
    async addTask() {
        const title = document.getElementById('taskTitle').value.trim();
        const description = document.getElementById('taskDescription').value.trim();
        const priority = document.getElementById('taskPriority').value;
        const dueDate = document.getElementById('taskDueDate').value;

        if (!title) {
            alert('Please enter a task title');
            return;
        }

        const taskData = {
            title,
            description,
            priority,
            dueDate
        };

        try {
            const response = await fetch(`${this.apiBaseUrl}`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(taskData)
            });

            const result = await response.json();
            
            if (result.success) {
                await this.loadTasks(); // Reload task list
                this.clearForm();
                this.showMessage('Task added successfully!', 'success');
            } else {
                this.showMessage('Failed to add task: ' + result.message, 'error');
            }
        } catch (error) {
            console.error('Failed to add task:', error);
            this.showMessage('Failed to add task: Network error', 'error');
        }
    }

    // Toggle task completion status
    async toggleTask(id) {
        try {
            const response = await fetch(`${this.apiBaseUrl}/${id}/toggle`, {
                method: 'PATCH',
                headers: {
                    'Content-Type': 'application/json',
                }
            });

            const result = await response.json();
            
            if (result.success) {
                await this.loadTasks(); // Reload task list
                this.showMessage(result.message, 'success');
            } else {
                this.showMessage('Failed to toggle task status: ' + result.message, 'error');
            }
        } catch (error) {
            console.error('Failed to toggle task status:', error);
            this.showMessage('Failed to toggle task status: Network error', 'error');
        }
    }

    // Delete task
    async deleteTask(id) {
        if (confirm('Are you sure you want to delete this task?')) {
            try {
                const response = await fetch(`${this.apiBaseUrl}/${id}`, {
                    method: 'DELETE',
                    headers: {
                        'Content-Type': 'application/json',
                    }
                });

                const result = await response.json();
                
                if (result.success) {
                    await this.loadTasks(); // Reload task list
                    this.showMessage('Task deleted successfully!', 'success');
                } else {
                    this.showMessage('Failed to delete task: ' + result.message, 'error');
                }
            } catch (error) {
                console.error('Failed to delete task:', error);
                this.showMessage('Failed to delete task: Network error', 'error');
            }
        }
    }

    // 设置过滤器
    setFilter(filter) {
        this.currentFilter = filter;
        
        // 更新按钮状态
        document.querySelectorAll('.filter-btn').forEach(btn => {
            btn.classList.remove('active');
        });
        document.querySelector(`[data-filter="${filter}"]`).classList.add('active');
        
        this.renderTasks();
    }

    // 获取过滤后的任务
    getFilteredTasks() {
        switch (this.currentFilter) {
            case 'completed':
                return this.tasks.filter(task => task.completed);
            case 'pending':
                return this.tasks.filter(task => !task.completed);
            default:
                return this.tasks;
        }
    }

    // 渲染任务列表
    renderTasks() {
        const tasksList = document.getElementById('tasksList');
        const filteredTasks = this.getFilteredTasks();

        if (filteredTasks.length === 0) {
            tasksList.innerHTML = `
                <div class="empty-state">
                    <h3>No Tasks Found</h3>
                    <p>Add a new task to get started!</p>
                </div>
            `;
            return;
        }

        tasksList.innerHTML = filteredTasks.map(task => this.createTaskHTML(task)).join('');
    }

    // 创建任务HTML
    createTaskHTML(task) {
        const priorityClass = `priority-${task.priority}`;
        const priorityText = {
            'urgent': '🔴 Urgent',
            'high': '🟠 High Priority',
            'medium': '🟡 Medium Priority',
            'low': '🟢 Low Priority'
        };

        const dueDate = task.dueDate ? new Date(task.dueDate).toLocaleDateString('en-US') : 'No due date';
        const createdDate = new Date(task.createdAt).toLocaleDateString('en-US');

        return `
            <div class="task-item ${task.completed ? 'completed' : ''}">
                <div class="task-header">
                    <div class="task-title">${this.escapeHtml(task.title)}</div>
                    <span class="task-priority ${priorityClass}">${priorityText[task.priority]}</span>
                </div>
                ${task.description ? `<div class="task-description">${this.escapeHtml(task.description)}</div>` : ''}
                <div class="task-meta">
                    <span>📅 ${createdDate} | ⏰ ${dueDate}</span>
                    <div class="task-actions">
                        <button class="btn-small btn-complete" onclick="taskManager.toggleTask(${task.id})">
                            ${task.completed ? '↩️ Undo' : '✅ Complete'}
                        </button>
                        <button class="btn-small btn-delete" onclick="taskManager.deleteTask(${task.id})">
                            🗑️ Delete
                        </button>
                    </div>
                </div>
            </div>
        `;
    }

    // HTML转义
    escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }

    // 清空表单
    clearForm() {
        document.getElementById('taskForm').reset();
    }

    // 显示消息
    showMessage(message, type) {
        // 简单的消息提示
        const messageDiv = document.createElement('div');
        messageDiv.textContent = message;
        messageDiv.style.cssText = `
            position: fixed;
            top: 20px;
            right: 20px;
            padding: 12px 24px;
            background: ${type === 'success' ? '#2ed573' : '#ff4757'};
            color: white;
            border-radius: 5px;
            z-index: 1000;
            animation: slideIn 0.3s ease;
        `;

        document.body.appendChild(messageDiv);

        setTimeout(() => {
            messageDiv.remove();
        }, 3000);
    }

    // 保存任务到本地存储
    saveTasks() {
        try {
            localStorage.setItem('tasks', JSON.stringify(this.tasks));
        } catch (e) {
            console.error('保存任务失败:', e);
        }
    }

    // 从后端API加载任务
    async loadTasks() {
        try {
            const response = await fetch(`${this.apiBaseUrl}`);
            const result = await response.json();
            
            if (result.success) {
                this.tasks = result.data || [];
            } else {
                console.error('加载任务失败:', result.message);
                this.tasks = [];
            }
            this.renderTasks();
        } catch (error) {
            console.error('加载任务失败:', error);
            this.tasks = [];
            this.renderTasks();
        }
    }

    // 导出任务数据
    exportTasks() {
        const dataStr = JSON.stringify(this.tasks, null, 2);
        const dataBlob = new Blob([dataStr], {type: 'application/json'});
        const url = URL.createObjectURL(dataBlob);
        const link = document.createElement('a');
        link.href = url;
        link.download = 'tasks.json';
        link.click();
        URL.revokeObjectURL(url);
    }

    // 获取统计信息
    getStats() {
        const total = this.tasks.length;
        const completed = this.tasks.filter(t => t.completed).length;
        const pending = total - completed;
        const highPriority = this.tasks.filter(t => t.priority === 'high' && !t.completed).length;

        return {
            total,
            completed,
            pending,
            highPriority
        };
    }
}

// 添加CSS动画
const style = document.createElement('style');
style.textContent = `
    @keyframes slideIn {
        from {
            transform: translateX(100%);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
`;
document.head.appendChild(style);

// 初始化应用
const taskManager = new TaskManager();

// 添加键盘快捷键
document.addEventListener('keydown', (e) => {
    // Ctrl + Enter 快速添加任务
    if (e.ctrlKey && e.key === 'Enter') {
        e.preventDefault();
        document.getElementById('taskForm').dispatchEvent(new Event('submit'));
    }
});

// 页面加载完成后的初始化
document.addEventListener('DOMContentLoaded', () => {
    console.log('Task Manager 应用已启动');
    
    // 添加一些示例任务（仅在首次访问时）
    if (taskManager.tasks.length === 0) {
        const sampleTasks = [
            {
                id: Date.now() + 1,
                title: '完成ISYS3001作业',
                description: '实施配置管理和采购管理实践',
                priority: 'high',
                dueDate: '2025-09-29',
                completed: false,
                createdAt: new Date().toISOString()
            },
            {
                id: Date.now() + 2,
                title: '学习Git分支策略',
                description: '掌握feature branch和main branch的使用',
                priority: 'medium',
                dueDate: '',
                completed: true,
                createdAt: new Date().toISOString()
            }
        ];
        
        taskManager.tasks = sampleTasks;
        taskManager.saveTasks();
        taskManager.renderTasks();
    }
});
