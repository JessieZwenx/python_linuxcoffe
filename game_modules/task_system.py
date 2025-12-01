#!/usr/bin/env python3
"""
任务系统模块
管理游戏中的教学任务和进度追踪
"""

import json
import re
from datetime import datetime

class TaskSystem:
    """任务管理系统"""
    
    def __init__(self):
        # 游戏任务定义
        self.tasks = {
            1: {
                'id': 1,
                'title': '开业准备',
                'description': '创建咖啡馆的目录结构。需要在Cafe目录下创建Drinks、Records、Staff三个子目录。',
                'hint': '使用mkdir命令，-p参数可以创建多级目录。花括号语法 {a,b,c} 可以一次性创建多个目录。',
                'required_commands': [
                    'mkdir -p Cafe/Drinks',
                    'mkdir -p Cafe/Records', 
                    'mkdir -p Cafe/Staff',
                    'mkdir -p Cafe/{Drinks,Records,Staff}'
                ],
                'success_conditions': [
                    lambda cmd: self._check_mkdir_cafe(cmd)
                ],
                'reward_money': 100,
                'reward_xp': 50,
                'unlock_message': '咖啡馆基础结构已建立！现在可以开始经营了。',
                'difficulty': 'beginner',
                'estimated_time': 5  # 预估完成时间（分钟）
            },
            2: {
                'id': 2,
                'title': '员工管理',
                'description': '雇佣第一位咖啡师员工。创建一个名为barista_lee的用户账号。',
                'hint': '使用useradd命令创建新用户。格式：useradd 用户名',
                'required_commands': [
                    'useradd barista_lee'
                ],
                'success_conditions': [
                    lambda cmd: self._check_useradd_barista(cmd)
                ],
                'reward_money': 150,
                'reward_xp': 75,
                'unlock_message': 'barista_lee已加入团队！现在咖啡制作更加高效。',
                'difficulty': 'beginner',
                'estimated_time': 3
            },
            3: {
                'id': 3,
                'title': '制作菜单',
                'description': '创建咖啡馆的菜单文件menu.txt，并添加一些咖啡种类和价格。',
                'hint': '使用touch命令创建文件，然后使用cat命令查看和编辑内容。',
                'required_commands': [
                    'touch menu.txt',
                    'cat menu.txt'
                ],
                'success_conditions': [
                    lambda cmd: self._check_touch_file(cmd, 'menu.txt'),
                    lambda cmd: self._check_cat_file(cmd, 'menu.txt')
                ],
                'reward_money': 120,
                'reward_xp': 60,
                'unlock_message': '菜单已创建！顾客可以根据菜单点餐了。',
                'difficulty': 'beginner',
                'estimated_time': 4
            },
            4: {
                'id': 4,
                'title': '查看目录',
                'description': '查看刚才创建的目录结构，确认所有文件和目录都已正确创建。',
                'hint': '使用ls命令列出目录内容。可以使用ls -la查看详细信息。',
                'required_commands': [
                    'ls Cafe',
                    'ls -la Cafe'
                ],
                'success_conditions': [
                    lambda cmd: self._check_ls_cafe(cmd)
                ],
                'reward_money': 80,
                'reward_xp': 40,
                'unlock_message': '目录结构查看完成！所有文件都已就位。',
                'difficulty': 'beginner',
                'estimated_time': 2
            },
            5: {
                'id': 5,
                'title': '紧急修复',
                'description': '咖啡机进程卡死了！需要找到并终止这个进程。',
                'hint': '首先使用ps命令查看进程，然后用kill命令终止指定的进程ID。',
                'required_commands': [
                    'ps',
                    'kill 5678'
                ],
                'success_conditions': [
                    lambda cmd: self._check_ps_command(cmd),
                    lambda cmd: self._check_kill_process(cmd)
                ],
                'reward_money': 200,
                'reward_xp': 100,
                'unlock_message': '咖啡机已恢复正常！顾客们又能喝到美味的咖啡了。',
                'difficulty': 'intermediate',
                'estimated_time': 6,
                'story_context': '咖啡机进程异常，系统需要重启进程管理。'
            }
        }
        
        # 成就系统
        self.achievements = {
            'first_command': {
                'id': 'first_command',
                'title': '初次尝试',
                'description': '成功执行第一条命令',
                'condition': lambda game_state: game_state.get('performance_stats', {}).get('successful_commands', 0) >= 1
            },
            'command_master': {
                'id': 'command_master',
                'title': '命令大师',
                'description': '成功执行50条命令',
                'condition': lambda game_state: game_state.get('performance_stats', {}).get('successful_commands', 0) >= 50
            },
            'task_completer': {
                'id': 'task_completer',
                'title': '任务完成者',
                'description': '完成5个任务',
                'condition': lambda game_state: len(game_state.get('completed_tasks', [])) >= 5
            },
            'no_error_streak': {
                'id': 'no_error_streak',
                'title': '零失误',
                'description': '连续执行10条命令无错误',
                'condition': lambda game_state: self._check_error_streak(game_state)
            }
        }
    
    def get_current_task(self, task_id):
        """获取当前任务"""
        return self.tasks.get(task_id, {
            'id': task_id,
            'title': '恭喜完成！',
            'description': '你已完成所有教学任务。',
            'hint': '现在可以自由探索Linux命令了！',
            'completed': True
        })
    
    def get_all_tasks(self):
        """获取所有任务"""
        return list(self.tasks.values())
    
    def check_task_completion(self, command, current_task_id):
        """检查任务是否完成"""
        if current_task_id not in self.tasks:
            return False
        
        task = self.tasks[current_task_id]
        
        # 检查是否满足成功条件
        for condition in task['success_conditions']:
            if not condition(command):
                return False
        
        return True
    
    def get_task_reward(self, task_id):
        """获取任务奖励"""
        if task_id in self.tasks:
            return self.tasks[task_id]['reward_money']
        return 0
    
    def get_command_suggestions(self, current_task_id):
        """获取当前任务的命令建议"""
        if current_task_id not in self.tasks:
            return []
        
        task = self.tasks[current_task_id]
        suggestions = []
        
        for cmd in task['required_commands']:
            cmd_parts = cmd.split()
            suggestions.append({
                'command': cmd,
                'description': self._get_command_description(cmd_parts[0])
            })
        
        return suggestions
    
    def _get_command_description(self, command):
        """获取命令简短描述"""
        descriptions = {
            'mkdir': '创建目录',
            'useradd': '创建用户',
            'touch': '创建文件',
            'cat': '查看文件',
            'ls': '列出目录',
            'ps': '查看进程',
            'kill': '终止进程'
        }
        return descriptions.get(command, '未知命令')
    
    def check_achievements(self, game_state):
        """检查并返回可解锁的成就"""
        unlocked_achievements = []
        
        for achievement_id, achievement in self.achievements.items():
            # 检查是否已经解锁过
            if achievement_id in game_state.get('unlocked_achievements', []):
                continue
            
            # 检查解锁条件
            try:
                if achievement['condition'](game_state):
                    unlocked_achievements.append(achievement)
                    # 添加到已解锁列表
                    if 'unlocked_achievements' not in game_state:
                        game_state['unlocked_achievements'] = []
                    game_state['unlocked_achievements'].append(achievement_id)
            except Exception:
                pass  # 忽略检查错误
        
        return unlocked_achievements
    
    # 任务成功条件检查方法
    def _check_mkdir_cafe(self, command):
        """检查mkdir命令是否创建了正确的咖啡馆目录"""
        if not command.startswith('mkdir'):
            return False
        
        # 检查是否包含Cafe目录和至少一个子目录
        command_lower = command.lower()
        cafe_patterns = [
            'cafe/drinks',
            'cafe/records', 
            'cafe/staff',
            'cafe/{drinks,records,staff}'
        ]
        
        return any(pattern in command_lower for pattern in cafe_patterns)
    
    def _check_useradd_barista(self, command):
        """检查是否创建了barista_lee用户"""
        return command.strip().startswith('useradd barista_lee')
    
    def _check_touch_file(self, command, filename):
        """检查是否创建了指定文件"""
        return command.strip() == f'touch {filename}'
    
    def _check_cat_file(self, command, filename):
        """检查是否查看了指定文件"""
        return command.strip() == f'cat {filename}'
    
    def _check_ls_cafe(self, command):
        """检查是否列出了Cafe目录"""
        command_lower = command.lower().strip()
        return command_lower.startswith('ls') and 'cafe' in command_lower
    
    def _check_ps_command(self, command):
        """检查是否使用了ps命令"""
        return command.strip().startswith('ps')
    
    def _check_kill_process(self, command):
        """检查是否使用了kill命令"""
        return command.strip().startswith('kill')
    
    def _check_error_streak(self, game_state):
        """检查是否达到零失误连击"""
        command_history = game_state.get('command_history', [])
        
        # 检查最近10条命令是否都没有错误
        recent_commands = command_history[-10:] if len(command_history) >= 10 else command_history
        
        return all(cmd.get('success', True) for cmd in recent_commands)
    
    def get_task_progress(self, game_state, task_id):
        """获取任务进度"""
        if task_id not in self.tasks:
            return {'completed': True, 'progress': 100}
        
        task = self.tasks[task_id]
        completed_conditions = 0
        total_conditions = len(task['success_conditions'])
        
        # 简化进度检查（实际应用中需要更复杂的逻辑）
        completed_conditions = min(1, len([cmd for cmd in game_state.get('command_history', [])[-5:]]))
        
        progress = (completed_conditions / total_conditions) * 100
        
        return {
            'completed': completed_conditions == total_conditions,
            'progress': progress,
            'completed_conditions': completed_conditions,
            'total_conditions': total_conditions
        }
    
    def get_next_task_hints(self, current_task_id):
        """获取下一任务的提示"""
        next_task_id = current_task_id + 1
        
        if next_task_id in self.tasks:
            next_task = self.tasks[next_task_id]
            return {
                'task_title': next_task['title'],
                'task_description': next_task['description'],
                'hints': [
                    f"提示: {next_task['hint']}",
                    f"预计完成时间: {next_task['estimated_time']} 分钟",
                    f"难度等级: {next_task['difficulty']}"
                ]
            }
        
        return None
    
    def get_daily_challenge(self):
        """获取每日挑战（随机任务）"""
        import random
        
        # 随机选择一个任务作为每日挑战
        task_ids = list(self.tasks.keys())
        challenge_id = random.choice(task_ids)
        challenge_task = self.tasks[challenge_id].copy()
        
        # 添加每日挑战的特殊标记
        challenge_task['is_daily_challenge'] = True
        challenge_task['bonus_reward'] = 50  # 额外奖励
        
        return challenge_task
    
    def export_progress(self, game_state):
        """导出学习进度"""
        progress_data = {
            'export_time': datetime.now().isoformat(),
            'level': game_state.get('level', 1),
            'xp': game_state.get('xp', 0),
            'completed_tasks': game_state.get('completed_tasks', []),
            'performance_stats': game_state.get('performance_stats', {}),
            'command_history': game_state.get('command_history', []),
            'achievements': game_state.get('unlocked_achievements', [])
        }
        
        return json.dumps(progress_data, ensure_ascii=False, indent=2)
    
    def get_learning_statistics(self, game_state):
        """获取学习统计信息"""
        command_history = game_state.get('command_history', [])
        performance_stats = game_state.get('performance_stats', {})
        
        if not command_history:
            return {
                'total_commands': 0,
                'success_rate': 0,
                'favorite_command': None,
                'learning_time': 0,
                'most_used_category': None
            }
        
        # 计算成功率
        successful_commands = performance_stats.get('successful_commands', 0)
        total_commands = performance_stats.get('commands_executed', 0)
        success_rate = (successful_commands / total_commands * 100) if total_commands > 0 else 0
        
        # 统计最常用命令
        command_count = {}
        for cmd in command_history:
            command_name = cmd['command'].split()[0] if cmd['command'] else ''
            if command_name:
                command_count[command_name] = command_count.get(command_name, 0) + 1
        
        favorite_command = max(command_count.items(), key=lambda x: x[1])[0] if command_count else None
        
        # 估算学习时间（基于命令数量）
        estimated_learning_time = len(command_history) * 2  # 每条命令约2分钟
        
        return {
            'total_commands': total_commands,
            'success_rate': round(success_rate, 1),
            'favorite_command': favorite_command,
            'learning_time': estimated_learning_time,
            'most_used_category': self._categorize_command(favorite_command) if favorite_command else None,
            'commands_by_category': self._get_commands_by_category(command_history)
        }
    
    def _categorize_command(self, command):
        """对命令进行分类"""
        categories = {
            'basic': ['pwd', 'ls', 'cd', 'echo'],
            'file_operations': ['mkdir', 'touch', 'cat', 'cp', 'mv', 'rm'],
            'user_management': ['useradd', 'usermod', 'userdel'],
            'process': ['ps', 'kill', 'top']
        }
        
        for category, commands in categories.items():
            if command in commands:
                return category
        return 'other'
    
    def _get_commands_by_category(self, command_history):
        """按类别统计命令使用情况"""
        categories = {
            'basic': ['pwd', 'ls', 'cd', 'echo'],
            'file_operations': ['mkdir', 'touch', 'cat', 'cp', 'mv', 'rm'],
            'user_management': ['useradd', 'usermod', 'userdel'],
            'process': ['ps', 'kill', 'top']
        }
        
        stats = {category: 0 for category in categories.keys()}
        stats['other'] = 0
        
        for cmd in command_history:
            command_name = cmd['command'].split()[0] if cmd['command'] else ''
            
            categorized = False
            for category, commands in categories.items():
                if command_name in commands:
                    stats[category] += 1
                    categorized = True
                    break
            
            if not categorized:
                stats['other'] += 1
        
        return stats