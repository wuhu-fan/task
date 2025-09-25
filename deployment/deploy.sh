#!/bin/bash

# Task Manager 部署脚本
# 用于自动化部署流程

set -e

echo "🚀 开始部署 Task Manager 应用..."

# 检查环境
check_requirements() {
    echo "📋 检查部署要求..."
    
    if ! command -v node &> /dev/null; then
        echo "❌ Node.js 未安装"
        exit 1
    fi
    
    if ! command -v npm &> /dev/null; then
        echo "❌ npm 未安装"
        exit 1
    fi
    
    echo "✅ 环境检查通过"
}

# 构建应用
build_application() {
    echo "🔨 构建应用..."
    
    # 安装依赖
    if [ -f "package.json" ]; then
        echo "📦 安装 Node.js 依赖..."
        npm install
    fi
    
    # 创建必要的目录
    mkdir -p backend/data
    mkdir -p logs
    
    echo "✅ 应用构建完成"
}

# 部署应用
deploy_application() {
    echo "🚢 启动应用..."
    
    # 停止可能运行的进程
    pkill -f "node backend/server.js" || true
    
    # 启动应用
    echo "🌟 启动 Task Manager 服务器..."
    npm start &
    
    echo "✅ 应用启动完成"
}

# 健康检查
health_check() {
    echo "🏥 执行健康检查..."
    
    # 等待服务启动
    sleep 5
    
    # 检查服务状态
    if curl -f http://localhost:3000/api/health > /dev/null 2>&1; then
        echo "✅ 应用健康检查通过"
    else
        echo "❌ 应用健康检查失败，请检查日志"
        exit 1
    fi
}

# 显示部署信息
show_deployment_info() {
    echo "
╔════════════════════════════════════════════════════════════╗
║                    部署完成！                               ║
║                                                            ║
║  🌐 应用地址: http://localhost:3000                         ║
║  📊 健康检查: http://localhost:3000/api/health              ║
║  📁 项目目录: $(pwd)                                        ║
║                                                            ║
║  管理命令:                                                  ║
║  • 开发模式: npm run dev                                    ║
║  • 生产模式: npm start                                      ║
║  • 停止服务: pkill -f 'node backend/server.js'             ║
╚════════════════════════════════════════════════════════════╝
    "
}

# 主函数
main() {
    check_requirements
    build_application
    deploy_application
    health_check
    show_deployment_info
}

# 执行部署
main
