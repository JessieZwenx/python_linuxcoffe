#!/usr/bin/env python3
"""
《命令行咖啡馆》- Flask Web应用
Linux命令学习游戏的主服务器文件
"""

from flask import Flask, render_template, request, jsonify, session, flash
from flask_session import Session
import json
import os
import re
import subprocess
import random
from datetime import datetime
import uuid

# 导入游戏模块
from game_modules.command_parser import CommandParser
from game_modules.task_system import TaskSystem
from game_modules.game_manager import GameManager
from game_modules.visual_effects import VisualEffects

app = Flask(__name__)
app.secret_key = 'command_cafe_secret_key_2025'
app.config['SESSION_TYPE'] = 'filesystem'
app.config['SESSION_PERMANENT'] = False
app.config['SESSION_USE_SIGNER'] = True
app.config['JSON_AS_ASCII'] = False

# 初始化游戏组件
command_parser = CommandParser()
task_system = TaskSystem()
visual_effects = VisualEffects()
game_manager = GameManager()

Session(app)

@app.before_request
def initialize_session():
    """初始化用户会话"""
    if 'session_id' not in session:
        session['session_id'] = str(uuid.uuid4())
        session['game_state'] = {
            'money': 200,
            'level': 1,
            'xp': 0,
            'xp_to_next': 100,
            'current_task': 1,
            'completed_tasks': [],
            'cafe_areas': {
                'drinks': False,
                'records': False, 
                'staff': False
            },
            'unlocked_commands': ['pwd', 'ls', 'cd'],
            'command_history': [],
            'performance_stats': {
                'commands_executed': 0,
                'successful_commands': 0,
                'failed_commands': 0
            }
        }

@app.route('/')
def index():
    """主页面"""
    return render_template('index.html')

@app.route('/api/game/state')
def get_game_state():
    """获取当前游戏状态"""
    return jsonify(session['game_state'])

@app.route('/api/command/execute', methods=['POST'])
def execute_command():
    """执行命令"""
    data = request.get_json()
    command = data.get('command', '').strip()
    
    if not command:
        return jsonify({
            'success': False,
            'output': '',
            'error': '请输入命令'
        })
    
    # 解析命令
    parsed_command = command_parser.parse(command)
    
    # 执行命令
    result = execute_safe_command(parsed_command)
    
    # 更新游戏统计
    game_state = session['game_state']
    game_state['performance_stats']['commands_executed'] += 1
    
    if result['success']:
        game_state['performance_stats']['successful_commands'] += 1
        game_state['xp'] += 10  # 每次成功命令获得10经验值
        
        # 检查任务完成
        task_completed = task_system.check_task_completion(
            command, game_state['current_task']
        )
        
        if task_completed:
            # 完成任务奖励
            task_reward = task_system.get_task_reward(game_state['current_task'])
            game_state['money'] += task_reward
            game_state['completed_tasks'].append(game_state['current_task'])
            game_state['xp'] += 50  # 完成任务额外奖励
            game_state['current_task'] += 1
            
            # 检查解锁新区域
            check_area_unlock(game_state)
            
            # 检查等级提升
            check_level_up(game_state)
        
        # 添加到命令历史
        game_state['command_history'].append({
            'command': command,
            'timestamp': datetime.now().isoformat(),
            'success': True
        })
        
        # 限制历史记录长度
        if len(game_state['command_history']) > 50:
            game_state['command_history'] = game_state['command_history'][-50:]
            
    else:
        game_state['performance_stats']['failed_commands'] += 1
        game_state['command_history'].append({
            'command': command,
            'timestamp': datetime.now().isoformat(),
            'success': False
        })
    
    session['game_state'] = game_state
    
    return jsonify({
        'success': result['success'],
        'output': result['output'],
        'error': result.get('error', ''),
        'task_completed': task_completed if 'task_completed' in locals() else False,
        'new_task_reward': task_reward if 'task_reward' in locals() else 0,
        'game_state': game_state
    })

@app.route('/api/tasks/current')
def get_current_task():
    """获取当前任务"""
    task = task_system.get_current_task(session['game_state']['current_task'])
    return jsonify(task)

@app.route('/api/tasks/all')
def get_all_tasks():
    """获取所有任务"""
    return jsonify(task_system.get_all_tasks())

@app.route('/api/commands/help/<command_name>')
def get_command_help(command_name):
    """获取命令帮助"""
    help_text = command_parser.get_help(command_name)
    return jsonify({
        'command': command_name,
        'help': help_text
    })

@app.route('/api/commands/suggest')
def suggest_commands():
    """建议命令（基于当前任务）"""
    game_state = session['game_state']
    current_task = game_state['current_task']
    suggestions = task_system.get_command_suggestions(current_task)
    return jsonify(suggestions)

@app.route('/api/achievements/check')
def check_achievements():
    """检查成就"""
    game_state = session['game_state']
    achievements = game_manager.check_achievements(game_state)
    return jsonify(achievements)

@app.route('/api/visualize/<command>')
def visualize_command(command):
    """获取命令可视化效果"""
    effect = visual_effects.get_command_effect(command)
    return jsonify(effect)

@app.route('/api/reset_game', methods=['POST'])
def reset_game():
    """重置游戏"""
    session['game_state'] = {
        'money': 200,
        'level': 1,
        'xp': 0,
        'xp_to_next': 100,
        'current_task': 1,
        'completed_tasks': [],
        'cafe_areas': {
            'drinks': False,
            'records': False,
            'staff': False
        },
        'unlocked_commands': ['pwd', 'ls', 'cd'],
        'command_history': [],
        'performance_stats': {
            'commands_executed': 0,
            'successful_commands': 0,
            'failed_commands': 0
        }
    }
    return jsonify({'success': True})

@app.route('/api/leaderboard')
def get_leaderboard():
    """获取排行榜（模拟数据）"""
    # 模拟排行榜数据
    leaderboard = [
        {'name': 'Linux Master', 'score': 15420, 'level': 15},
        {'name': 'Command Guru', 'score': 12890, 'level': 12},
        {'name': 'Terminal Pro', 'score': 9850, 'level': 10},
        {'name': 'Shell Expert', 'score': 7630, 'level': 8},
        {'name': 'Your Rank', 'score': session['game_state']['xp'], 'level': session['game_state']['level']}
    ]
    return jsonify(leaderboard)

def execute_safe_command(parsed_command):
    """安全执行命令（在沙盒环境中）"""
    command_type = parsed_command['type']
    args = parsed_command['args']
    
    try:
        if command_type == 'pwd':
            return simulate_pwd()
        elif command_type == 'ls':
            return simulate_ls(args)
        elif command_type == 'cd':
            return simulate_cd(args)
        elif command_type == 'mkdir':
            return simulate_mkdir(args)
        elif command_type == 'touch':
            return simulate_touch(args)
        elif command_type == 'cat':
            return simulate_cat(args)
        elif command_type == 'find':
            return simulate_find(args)
        elif command_type == 'useradd':
            return simulate_useradd(args)
        elif command_type == 'ps':
            return simulate_ps()
        elif command_type == 'kill':
            return simulate_kill(args)
        else:
            return {
                'success': False,
                'error': f'命令 "{command_type}" 尚未实现或不支持'
            }
    except Exception as e:
        return {
            'success': False,
            'error': f'命令执行错误: {str(e)}'
        }

def simulate_pwd():
    """模拟 pwd 命令"""
    return {
        'success': True,
        'output': '/home/guest/cafe'
    }

def simulate_ls(args):
    """模拟 ls 命令"""
    game_state = session['game_state']
    
    # 基础目录结构
    directories = []
    files = []
    
    # 根据解锁区域显示对应内容
    if game_state['cafe_areas']['drinks']:
        directories.append('Drinks/')
    if game_state['cafe_areas']['records']:
        directories.append('Records/')
    if game_state['cafe_areas']['staff']:
        directories.append('Staff/')
    
    # 基础文件
    files.extend(['menu.txt', 'orders.txt', 'cafe_config.txt'])
    
    # 构造输出
    output_parts = []
    if directories:
        output_parts.append('\n'.join(directories))
    if files:
        output_parts.append('\n'.join(files))
    
    output = '\n'.join(output_parts) if output_parts else '(空目录)'
    
    return {
        'success': True,
        'output': output
    }

def simulate_cd(args):
    """模拟 cd 命令"""
    target = args[0] if args else '~'
    
    # 简化的cd实现
    if target in ['~', '/home/guest']:
        return {
            'success': True,
            'output': f'已切换到目录: {target}'
        }
    else:
        return {
            'success': True,
            'output': f'目录切换到: {target} (模拟模式)'
        }

def simulate_mkdir(args):
    """模拟 mkdir 命令"""
    if not args:
        return {
            'success': False,
            'error': 'mkdir: 缺少操作数'
        }
    
    directory = args[0]
    game_state = session['game_state']
    
    # 检查目录创建是否匹配任务要求
    if 'Cafe' in directory:
        if 'Drinks' in directory:
            game_state['cafe_areas']['drinks'] = True
        if 'Records' in directory:
            game_state['cafe_areas']['records'] = True
        if 'Staff' in directory:
            game_state['cafe_areas']['staff'] = True
        
        return {
            'success': True,
            'output': f'目录 "{directory}" 创建成功'
        }
    else:
        return {
            'success': True,
            'output': f'目录 "{directory}" 创建成功 (模拟)'
        }

def simulate_touch(args):
    """模拟 touch 命令"""
    if not args:
        return {
            'success': False,
            'error': 'touch: 缺少文件名'
        }
    
    filename = args[0]
    return {
        'success': True,
        'output': f'文件 "{filename}" 创建成功'
    }

def simulate_cat(args):
    """模拟 cat 命令"""
    if not args:
        return {
            'success': False,
            'error': 'cat: 缺少文件名'
        }
    
    filename = args[0]
    
    # 模拟不同文件的内容
    if filename == 'menu.txt':
        content = """咖啡馆菜单：
1. 拿铁咖啡 - ¥25
2. 卡布奇诺 - ¥28
3. 美式咖啡 - ¥20
4. 摩卡 - ¥30
5. 焦糖玛奇朵 - ¥32"""
    elif filename == 'orders.txt':
        content = """今日订单：
#001 拿铁咖啡 - 正在进行
#002 卡布奇诺 - 待制作
#003 美式咖啡 - 已完成"""
    elif filename == 'cafe_config.txt':
        content = """咖啡馆配置：
营业时间: 08:00-22:00
最大客流: 50人
当前状态: 营业中
活跃员工: 3人"""
    else:
        content = f'文件 "{filename}" 的内容 (模拟)'
    
    return {
        'success': True,
        'output': content
    }

def simulate_find(args):
    """模拟 find 命令"""
    return {
        'success': True,
        'output': 'find 命令功能 (模拟模式)'
    }

def simulate_useradd(args):
    """模拟 useradd 命令"""
    if not args:
        return {
            'success': False,
            'error': 'useradd: 缺少用户名'
        }
    
    username = args[0]
    return {
        'success': True,
        'output': f'用户 "{username}" 创建成功'
    }

def simulate_ps():
    """模拟 ps 命令"""
    processes = """  PID TTY          TIME CMD
1234 pts/0    00:00:01 bash
5678 pts/0    00:00:00 coffee_machine
9012 pts/0    00:00:00 menu_server"""
    
    return {
        'success': True,
        'output': processes
    }

def simulate_kill(args):
    """模拟 kill 命令"""
    if not args:
        return {
            'success': False,
            'error': 'kill: 缺少进程ID'
        }
    
    return {
        'success': True,
        'output': f'进程 {args[0]} 已终止'
    }

def check_area_unlock(game_state):
    """检查并解锁新区域"""
    # 根据已完成的任务解锁区域
    if 1 in game_state['completed_tasks'] and not any(game_state['cafe_areas'].values()):
        # 第一个任务完成，解锁所有基础区域
        game_state['cafe_areas']['drinks'] = True
        game_state['cafe_areas']['records'] = True
        game_state['cafe_areas']['staff'] = True

def check_level_up(game_state):
    """检查等级提升"""
    if game_state['xp'] >= game_state['xp_to_next']:
        game_state['level'] += 1
        game_state['xp'] -= game_state['xp_to_next']
        game_state['xp_to_next'] = int(game_state['xp_to_next'] * 1.5)
        
        # 解锁新命令
        new_commands = {
            2: ['mkdir', 'touch'],
            3: ['cat'],
            4: ['find'],
            5: ['useradd'],
            6: ['ps', 'kill']
        }
        
        if game_state['level'] in new_commands:
            game_state['unlocked_commands'].extend(new_commands[game_state['level']])

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': '页面未找到'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': '服务器内部错误'}), 500

if __name__ == '__main__':
    # 确保模板和静态目录存在
    os.makedirs('templates', exist_ok=True)
    os.makedirs('static', exist_ok=True)
    os.makedirs('static/css', exist_ok=True)
    os.makedirs('static/js', exist_ok=True)
    
    print("🚀 《命令行咖啡馆》服务器启动中...")
    print("📡 服务器地址: http://localhost:5000")
    print("🎮 开始你的Linux命令学习之旅！")
    
    app.run(debug=True, host='0.0.0.0', port=5000)