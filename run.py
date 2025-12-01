#!/usr/bin/env python3
"""
《命令行咖啡馆》启动脚本
"""

import os
import sys

# 添加当前目录到Python路径
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

def main():
    """启动游戏服务器"""
    print("=" * 50)
    print("☕ 欢迎来到命令行咖啡馆！")
    print("   Linux命令学习游戏")
    print("=" * 50)
    print()
    
    # 检查依赖
    print("🔍 检查依赖...")
    try:
        import flask
        print("✅ Flask 已安装")
    except ImportError:
        print("❌ Flask 未安装，请运行: pip install -r requirements.txt")
        return
    
    # 启动服务器
    print()
    print("🚀 正在启动服务器...")
    print()
    print("📡 服务器地址: http://localhost:5000")
    print("🎮 游戏说明:")
    print("   - 在终端中输入Linux命令")
    print("   - 完成教学任务来解锁新区域")
    print("   - 学习命令的同时经营咖啡馆")
    print()
    print("💡 提示:")
    print("   - 输入 'help' 查看可用命令")
    print("   - 使用 Tab 键进行自动补全")
    print("   - 方向键 ↑↓ 查看命令历史")
    print()
    print("=" * 50)
    
    # 导入并启动应用
    from app import app
    app.run(debug=True, host='0.0.0.0', port=5000)

if __name__ == '__main__':
    main()