#!/usr/bin/env python3
"""
游戏管理器模块
管理游戏状态、经济系统、进度保存等核心功能
"""

import json
import os
from datetime import datetime, timedelta
import random

class GameManager:
    """游戏状态管理器"""
    
    def __init__(self):
        # 游戏配置文件
        self.config = {
            'max_level': 50,
            'base_xp_requirement': 100,
            'xp_multiplier': 1.5,
            'money_per_xp': 1,
            'daily_bonus_multiplier': 1.2,
            'achievement_rewards': {
                'first_command': {'money': 50, 'xp': 25},
                'command_master': {'money': 200, 'xp': 100},
                'task_completer': {'money': 300, 'xp': 150},
                'no_error_streak': {'money': 100, 'xp': 75}
            }
        }
        
        # 咖啡馆升级配置
        self.upgrades = {
            1: {'name': '基础咖啡馆', 'description': '可以制作简单咖啡', 'cost': 0},
            2: {'name': '升级咖啡机', 'description': '制作速度提升50%', 'cost': 500},
            3: {'name': '扩展座位', 'description': '容纳更多顾客', 'cost': 1000},
            4: {'name': '高级咖啡豆', 'description': '提升咖啡品质', 'cost': 2000},
            5: {'name': '专业咖啡师', 'description': '自动制作咖啡', 'cost': 5000}
        }
        
        # 顾客类型定义
        self.customer_types = {
            'newbie': {
                'name': '初学者',
                'probability': 0.4,
                'request_complexity': 'simple',
                'patience': 100,
                'reward_multiplier': 1.0
            },
            'regular': {
                'name': '常客',
                'probability': 0.35,
                'request_complexity': 'medium',
                'patience': 80,
                'reward_multiplier': 1.2
            },
            'expert': {
                'name': '技术专家',
                'probability': 0.2,
                'request_complexity': 'complex',
                'patience': 60,
                'reward_multiplier': 1.5
            },
            'boss': {
                'name': 'CEO',
                'probability': 0.05,
                'request_complexity': 'expert',
                'patience': 120,
                'reward_multiplier': 2.0
            }
        }
        
        # 每日任务配置
        self.daily_challenges = [
            {
                'title': '命令练习家',
                'description': '执行20条命令',
                'requirement': 'commands',
                'target': 20,
                'reward_money': 100,
                'reward_xp': 50
            },
            {
                'title': '任务完成者',
                'description': '完成2个任务',
                'requirement': 'tasks',
                'target': 2,
                'reward_money': 150,
                'reward_xp': 75
            },
            {
                'title': '零失误专家',
                'description': '连续执行10条正确命令',
                'requirement': 'streak',
                'target': 10,
                'reward_money': 200,
                'reward_xp': 100
            }
        ]
    
    def get_initial_game_state(self):
        """获取初始游戏状态"""
        return {
            'session_id': None,
            'money': 200,
            'level': 1,
            'xp': 0,
            'xp_to_next': self.config['base_xp_requirement'],
            'current_task': 1,
            'completed_tasks': [],
            'cafe_areas': {
                'drinks': False,
                'records': False,
                'staff': False
            },
            'unlocked_commands': ['pwd', 'ls', 'cd'],
            'cafe_upgrades': [1],  # 拥有的升级ID列表
            'command_history': [],
            'performance_stats': {
                'commands_executed': 0,
                'successful_commands': 0,
                'failed_commands': 0,
                'total_success_streak': 0,
                'current_success_streak': 0
            },
            'achievements': [],
            'daily_challenges': self._initialize_daily_challenges(),
            'last_save': datetime.now().isoformat(),
            'total_play_time': 0,
            'settings': {
                'sound_enabled': True,
                'animations_enabled': True,
                'auto_save': True
            }
        }
    
    def _initialize_daily_challenges(self):
        """初始化每日挑战"""
        today = datetime.now().date()
        return {
            'date': today.isoformat(),
            'challenges': self.daily_challenges.copy(),
            'progress': {challenge['title']: 0 for challenge in self.daily_challenges},
            'completed': []
        }
    
    def calculate_xp_requirement(self, level):
        """计算升级所需经验值"""
        if level <= 1:
            return self.config['base_xp_requirement']
        
        return int(self.config['base_xp_requirement'] * 
                  (self.config['xp_multiplier'] ** (level - 1)))
    
    def add_experience(self, game_state, amount):
        """添加经验值并检查升级"""
        game_state['xp'] += amount
        
        # 检查是否升级
        level_ups = 0
        while game_state['xp'] >= game_state['xp_to_next']:
            game_state['xp'] -= game_state['xp_to_next']
            game_state['level'] += 1
            game_state['xp_to_next'] = self.calculate_xp_requirement(game_state['level'])
            level_ups += 1
        
        return level_ups
    
    def add_money(self, game_state, amount):
        """添加金币"""
        game_state['money'] += amount
        return game_state['money']
    
    def spend_money(self, game_state, amount):
        """花费金币"""
        if game_state['money'] >= amount:
            game_state['money'] -= amount
            return True
        return False
    
    def check_level_up(self, game_state):
        """检查并处理升级"""
        level_ups = []
        
        while game_state['xp'] >= game_state['xp_to_next']:
            game_state['xp'] -= game_state['xp_to_next']
            old_level = game_state['level']
            game_state['level'] += 1
            game_state['xp_to_next'] = self.calculate_xp_requirement(game_state['level'])
            
            level_up_info = {
                'old_level': old_level,
                'new_level': game_state['level'],
                'unlocked_commands': self._get_commands_for_level(game_state['level']),
                'reward_money': 50 * game_state['level'],
                'reward_xp': 25 * game_state['level']
            }
            
            level_ups.append(level_up_info)
            
            # 添加升级奖励
            game_state['money'] += level_up_info['reward_money']
        
        return level_ups
    
    def _get_commands_for_level(self, level):
        """获取指定等级解锁的命令"""
        commands_by_level = {
            2: ['mkdir', 'touch'],
            3: ['cat'],
            4: ['find'],
            5: ['useradd'],
            6: ['ps', 'kill'],
            7: ['cp', 'mv'],
            8: ['rm'],
            9: ['chmod'],
            10: ['grep', 'wc']
        }
        
        new_commands = commands_by_level.get(level, [])
        return new_commands
    
    def unlock_commands(self, game_state, commands):
        """解锁新命令"""
        newly_unlocked = []
        for command in commands:
            if command not in game_state['unlocked_commands']:
                game_state['unlocked_commands'].append(command)
                newly_unlocked.append(command)
        
        return newly_unlocked
    
    def update_performance_stats(self, game_state, command_success):
        """更新性能统计"""
        stats = game_state['performance_stats']
        stats['commands_executed'] += 1
        
        if command_success:
            stats['successful_commands'] += 1
            stats['current_success_streak'] += 1
            stats['total_success_streak'] = max(
                stats['total_success_streak'], 
                stats['current_success_streak']
            )
        else:
            stats['failed_commands'] += 1
            stats['current_success_streak'] = 0
    
    def get_success_rate(self, game_state):
        """计算成功率"""
        stats = game_state['performance_stats']
        if stats['commands_executed'] == 0:
            return 0.0
        
        return (stats['successful_commands'] / stats['commands_executed']) * 100
    
    def generate_customer(self):
        """生成随机顾客"""
        rand = random.random()
        cumulative = 0
        
        for customer_type, config in self.customer_types.items():
            cumulative += config['probability']
            if rand <= cumulative:
                return {
                    'type': customer_type,
                    'name': config['name'],
                    'request': self._generate_customer_request(customer_type),
                    'patience': config['patience'],
                    'reward_multiplier': config['reward_multiplier']
                }
        
        # 默认返回初学者
        return self.generate_customer()
    
    def _generate_customer_request(self, customer_type):
        """生成顾客需求"""
        requests = {
            'newbie': [
                '我想要一杯拿铁',
                '给我看看菜单',
                '今天有什么特价吗？'
            ],
            'regular': [
                '我要一杯卡布奇诺，少糖',
                '查看今天的订单',
                '咖啡豆用完了，需要补充'
            ],
            'expert': [
                '执行系统诊断',
                '查看进程状态',
                '备份今日数据'
            ],
            'boss': [
                '进行月度业绩报告',
                '检查系统完整性',
                '升级所有设备'
            ]
        }
        
        customer_requests = requests.get(customer_type, requests['newbie'])
        return random.choice(customer_requests)
    
    def process_customer_request(self, game_state, customer_request):
        """处理顾客请求并返回所需命令"""
        request_mapping = {
            '我想要一杯拿铁': {
                'command': 'cat menu.txt',
                'description': '查看菜单以了解咖啡种类',
                'success_message': '顾客满意地点了拿铁！'
            },
            '给我看看菜单': {
                'command': 'cat menu.txt',
                'description': '显示咖啡馆菜单',
                'success_message': '菜单展示成功！'
            },
            '今天有什么特价吗？': {
                'command': 'ls',
                'description': '查看当前目录',
                'success_message': '显示今日特价信息！'
            },
            '我要一杯卡布奇诺，少糖': {
                'command': 'touch orders.txt',
                'description': '创建订单记录',
                'success_message': '卡布奇诺订单已记录！'
            },
            '查看今天的订单': {
                'command': 'cat orders.txt',
                'description': '查看订单文件',
                'success_message': '订单信息显示完成！'
            },
            '咖啡豆用完了，需要补充': {
                'command': 'mkdir supplies',
                'description': '创建补给品目录',
                'success_message': '补给品管理已建立！'
            },
            '执行系统诊断': {
                'command': 'ps',
                'description': '查看系统进程',
                'success_message': '系统诊断完成！'
            },
            '查看进程状态': {
                'command': 'ps aux',
                'description': '查看详细进程信息',
                'success_message': '进程状态正常！'
            },
            '备份今日数据': {
                'command': 'mkdir backup',
                'description': '创建备份目录',
                'success_message': '数据备份完成！'
            },
            '进行月度业绩报告': {
                'command': 'ls -la',
                'description': '生成详细报告',
                'success_message': '业绩报告生成完成！'
            },
            '检查系统完整性': {
                'command': 'find . -name "*.txt"',
                'description': '查找所有文本文件',
                'success_message': '系统完整性检查通过！'
            },
            '升级所有设备': {
                'command': 'mkdir upgrades',
                'description': '创建设备升级目录',
                'success_message': '设备升级计划已制定！'
            }
        }
        
        return request_mapping.get(customer_request, {
            'command': 'ls',
            'description': '默认查看操作',
            'success_message': '操作完成！'
        })
    
    def check_achievements(self, game_state):
        """检查成就解锁"""
        new_achievements = []
        
        # 成就检查逻辑
        achievements_to_check = [
            {
                'id': 'first_command',
                'condition': game_state['performance_stats']['successful_commands'] >= 1,
                'reward': self.config['achievement_rewards']['first_command']
            },
            {
                'id': 'command_master',
                'condition': game_state['performance_stats']['successful_commands'] >= 50,
                'reward': self.config['achievement_rewards']['command_master']
            },
            {
                'id': 'task_completer',
                'condition': len(game_state['completed_tasks']) >= 5,
                'reward': self.config['achievement_rewards']['task_completer']
            },
            {
                'id': 'no_error_streak',
                'condition': game_state['performance_stats']['current_success_streak'] >= 10,
                'reward': self.config['achievement_rewards']['no_error_streak']
            }
        ]
        
        for achievement in achievements_to_check:
            if achievement['condition'] and achievement['id'] not in game_state['achievements']:
                game_state['achievements'].append(achievement['id'])
                
                # 应用奖励
                game_state['money'] += achievement['reward']['money']
                self.add_experience(game_state, achievement['reward']['xp'])
                
                new_achievements.append({
                    'id': achievement['id'],
                    'reward': achievement['reward']
                })
        
        return new_achievements
    
    def update_daily_challenges(self, game_state, action_type, amount=1):
        """更新每日挑战进度"""
        challenges = game_state['daily_challenges']
        
        # 检查是否是新的一天
        today = datetime.now().date()
        last_challenge_date = datetime.fromisoformat(challenges['date']).date()
        
        if today > last_challenge_date:
            # 重置每日挑战
            game_state['daily_challenges'] = self._initialize_daily_challenges()
            challenges = game_state['daily_challenges']
        
        # 更新进度
        for challenge in challenges['challenges']:
            if challenge['requirement'] == action_type:
                challenge_title = challenge['title']
                if challenge_title not in challenges['progress']:
                    challenges['progress'][challenge_title] = 0
                
                challenges['progress'][challenge_title] += amount
                
                # 检查是否完成
                if (challenges['progress'][challenge_title] >= challenge['target'] and 
                    challenge_title not in challenges['completed']):
                    
                    challenges['completed'].append(challenge_title)
                    
                    # 给予奖励
                    game_state['money'] += challenge['reward_money']
                    self.add_experience(game_state, challenge['reward_xp'])
    
    def save_game_state(self, game_state, filename=None):
        """保存游戏状态"""
        if filename is None:
            filename = f"save_{game_state.get('session_id', 'default')}.json"
        
        save_data = {
            'save_time': datetime.now().isoformat(),
            'game_state': game_state,
            'version': '1.0'
        }
        
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(save_data, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"保存游戏状态失败: {e}")
            return False
    
    def load_game_state(self, filename):
        """加载游戏状态"""
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                save_data = json.load(f)
            
            return save_data.get('game_state', {})
        except Exception as e:
            print(f"加载游戏状态失败: {e}")
            return None
    
    def get_game_statistics(self, game_state):
        """获取游戏统计信息"""
        stats = game_state['performance_stats']
        
        return {
            'total_play_time': game_state.get('total_play_time', 0),
            'commands_executed': stats['commands_executed'],
            'success_rate': self.get_success_rate(game_state),
            'best_streak': stats['total_success_streak'],
            'current_streak': stats['current_success_streak'],
            'achievements_count': len(game_state['achievements']),
            'level': game_state['level'],
            'money': game_state['money'],
            'xp': game_state['xp'],
            'completed_tasks': len(game_state['completed_tasks']),
            'commands_unlocked': len(game_state['unlocked_commands'])
        }
    
    def reset_game_state(self):
        """重置游戏状态到初始状态"""
        return self.get_initial_game_state()
    
    def validate_game_state(self, game_state):
        """验证游戏状态数据完整性"""
        required_fields = [
            'money', 'level', 'xp', 'current_task', 'completed_tasks',
            'cafe_areas', 'unlocked_commands', 'command_history',
            'performance_stats', 'achievements'
        ]
        
        for field in required_fields:
            if field not in game_state:
                print(f"缺少必需字段: {field}")
                return False
        
        # 验证数值范围
        if game_state['money'] < 0 or game_state['xp'] < 0 or game_state['level'] < 1:
            print("数值范围错误")
            return False
        
        return True