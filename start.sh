#!/bin/bash
# 《命令行咖啡馆》快速启动脚本

echo "☕ 欢迎来到命令行咖啡馆！"
echo "================================"

# 检查Python环境
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 未安装，请先安装Python 3.8+"
    exit 1
fi

echo "✅ Python3 已安装"

# 检查pip
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 未安装，请先安装pip"
    exit 1
fi

echo "✅ pip3 已安装"

# 安装依赖
echo "📦 正在安装依赖..."
pip3 install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✅ 依赖安装完成"
else
    echo "❌ 依赖安装失败，请检查网络连接"
    exit 1
fi

echo ""
echo "🚀 正在启动游戏服务器..."
echo "📡 请在浏览器中访问: http://localhost:5000"
echo "🎮 享受学习Linux命令的乐趣！"
echo ""

# 启动游戏
python3 run.py