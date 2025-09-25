#!/usr/bin/env python3
"""
Task Manager System - 使用Conda虚拟环境启动脚本
ISYS3001 配置管理和采购管理演示项目
"""

import subprocess
import sys
import os

def main():
    """使用指定的conda虚拟环境启动FastAPI服务器"""
    
    # 确保在正确的目录
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    # 虚拟环境路径
    venv_python = r"D:\python\conda3\envs\isys3001-projects\python.exe"
    
    print("""
╔════════════════════════════════════════════════════════════╗
║                Task Manager System - FastAPI               ║
║                                                            ║
║  🚀 Starting with Conda Virtual Environment...             ║
║  🐍 Python Environment: D:\python\conda3\envs\isys3001-projects ║
║  📍 Project Directory: {}
║                                                            ║
║  ISYS3001 Configuration Management Demo Project            ║
╚════════════════════════════════════════════════════════════╝
    """.format(os.getcwd()))
    
    # Check if virtual environment exists
    if not os.path.exists(venv_python):
        print("❌ Error: Conda virtual environment not found!")
        print(f"Please ensure the virtual environment exists: {venv_python}")
        return
    
    try:
        # 使用虚拟环境的python启动uvicorn
        cmd = [
            venv_python, "-m", "uvicorn", 
            "app.main:app",
            "--host", "0.0.0.0",
            "--port", "8000",
            "--reload",
            "--log-level", "info"
        ]
        
        print("🚀 Launch Command:", " ".join(cmd))
        print("🌐 Access URLs:")
        print("   Frontend:     http://localhost:8000")
        print("   API Docs:     http://localhost:8000/docs")
        print("   Health Check: http://localhost:8000/api/health")
        print()
        
        # Start server
        subprocess.run(cmd, check=True)
        
    except KeyboardInterrupt:
        print("\n👋 Server stopped")
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to start: {e}")
    except Exception as e:
        print(f"❌ Unknown error: {e}")

if __name__ == "__main__":
    main()
