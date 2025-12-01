#!/usr/bin/env python3
"""
视觉效果模块
处理命令执行的可视化反馈和动画效果
"""

import random
import time
from datetime import datetime

class VisualEffects:
    """视觉效果管理器"""
    
    def __init__(self):
        # 命令类型与视觉效果映射
        self.command_effects = {
            'pwd': {
                'animation': 'path_highlight',
                'duration': 1000,
                'particles': ['path_marker'],
                'sound': 'directory_change',
                'color': '#BDE562',
                'message': '📍 当前目录已高亮显示'
            },
            'ls': {
                'animation': 'file_reveal',
                'duration': 1500,
                'particles': ['file_icons', 'folder_icons'],
                'sound': 'directory_scan',
                'color': '#E8D5C1',
                'message': '📁 目录内容已显示'
            },
            'cd': {
                'animation': 'transition',
                'duration': 800,
                'particles': ['transition_trail'],
                'sound': 'directory_change',
                'color': '#BDE562',
                'message': '🚪 目录切换完成'
            },
            'mkdir': {
                'animation': 'creation',
                'duration': 2000,
                'particles': ['building_blocks', 'sparkles'],
                'sound': 'creation',
                'color': '#78A87E',
                'message': '🏗️ 新目录已创建！'
            },
            'touch': {
                'animation': 'file_create',
                'duration': 1000,
                'particles': ['paper_fall'],
                'sound': 'file_create',
                'color': '#E4A65B',
                'message': '📄 文件已创建'
            },
            'cat': {
                'animation': 'text_reveal',
                'duration': 1500,
                'particles': ['text_sparkles'],
                'sound': 'text_read',
                'color': '#E8D5C1',
                'message': '📖 文件内容已读取'
            },
            'find': {
                'animation': 'search_sweep',
                'duration': 2000,
                'particles': ['search_beam', 'result_markers'],
                'sound': 'search',
                'color': '#BDE562',
                'message': '🔍 搜索完成'
            },
            'useradd': {
                'animation': 'character_spawn',
                'duration': 2500,
                'particles': ['character_aura', 'welcome_banner'],
                'sound': 'character_join',
                'color': '#78A87E',
                'message': '👤 新用户已加入！'
            },
            'ps': {
                'animation': 'process_list',
                'duration': 1200,
                'particles': ['process_indicators'],
                'sound': 'system_scan',
                'color': '#E8D5C1',
                'message': '⚙️ 进程列表已显示'
            },
            'kill': {
                'animation': 'process_terminate',
                'duration': 1500,
                'particles': ['process_explosion', 'smoke'],
                'sound': 'process_terminate',
                'color': '#C75450',
                'message': '💥 进程已终止'
            }
        }
        
        # 成功/失败反馈效果
        self.feedback_effects = {
            'success': {
                'color': '#78A87E',
                'particles': ['success_sparkles', 'coin_fall'],
                'animation': 'success_bounce',
                'duration': 2000
            },
            'error': {
                'color': '#C75450',
                'particles': ['error_shake', 'warning_sign'],
                'animation': 'error_shake',
                'duration': 1500
            },
            'warning': {
                'color': '#E4A65B',
                'particles': ['warning_blink', 'caution_sign'],
                'animation': 'warning_pulse',
                'duration': 1200
            }
        }
        
        # 任务完成效果
        self.task_completion_effects = {
            'coin_explosion': {
                'particles': ['golden_coins', 'star_burst'],
                'animation': 'celebration',
                'duration': 3000
            },
            'level_up': {
                'particles': ['level_up_sparkles', 'progress_glow'],
                'animation': 'level_up_glow',
                'duration': 4000
            },
            'achievement_unlock': {
                'particles': ['achievement_badge', 'confetti'],
                'animation': 'achievement_pop',
                'duration': 5000
            }
        }
        
        # 咖啡馆区域解锁效果
        self.area_unlock_effects = {
            'drinks': {
                'animation': 'coffee_machine_activate',
                'particles': ['coffee_steam', 'bean_fall'],
                'sound': 'coffee_machine_start',
                'duration': 3000
            },
            'records': {
                'animation': 'desk_organize',
                'particles': ['paper_fly', 'organization_sparkles'],
                'sound': 'organization_complete',
                'duration': 2500
            },
            'staff': {
                'animation': 'character_assemble',
                'particles': ['character_spawn', 'welcome_banner'],
                'sound': 'team_gather',
                'duration': 3500
            }
        }
    
    def get_command_effect(self, command_type):
        """获取命令的视觉效果配置"""
        return self.command_effects.get(command_type, {
            'animation': 'default',
            'duration': 1000,
            'particles': [],
            'sound': 'default',
            'color': '#BDE562',
            'message': '✨ 命令已执行'
        })
    
    def get_feedback_effect(self, feedback_type):
        """获取反馈效果配置"""
        return self.feedback_effects.get(feedback_type, self.feedback_effects['success'])
    
    def get_task_completion_effects(self):
        """获取任务完成效果"""
        return self.task_completion_effects
    
    def get_area_unlock_effect(self, area_type):
        """获取区域解锁效果"""
        return self.area_unlock_effects.get(area_type, {
            'animation': 'default_unlock',
            'particles': ['unlock_sparkles'],
            'sound': 'unlock',
            'duration': 2000
        })
    
    def generate_random_message(self, command_type, success=True):
        """生成随机的反馈消息"""
        messages = {
            'success': {
                'pwd': [
                    '📍 当前路径已确认',
                    '🗺️ 导航位置显示正确',
                    '🎯 目标目录锁定'
                ],
                'ls': [
                    '📁 目录内容一览无余',
                    '🔍 文件列表扫描完成',
                    '📋 内容清单已生成'
                ],
                'cd': [
                    '🚪 门户已切换',
                    '🧭 导航路径更新',
                    '🎬 场景转换完成'
                ],
                'mkdir': [
                    '🏗️ 空间已开辟',
                    '📦 容器构建完成',
                    '🌟 新区域诞生'
                ],
                'touch': [
                    '📄 文件已生成',
                    '📝 文档创建成功',
                    '✨ 空文件就位'
                ],
                'cat': [
                    '📖 内容已显现',
                    '🔍 信息读取完成',
                    '📚 文档内容展示'
                ],
                'find': [
                    '🔍 搜索任务完成',
                    '🎯 目标定位成功',
                    '📡 扫描结果已出'
                ],
                'useradd': [
                    '👤 新成员加入',
                    '🎉 团队壮大',
                    '⭐ 欢迎新朋友'
                ],
                'ps': [
                    '⚙️ 进程状态已查',
                    '🔧 系统运行正常',
                    '📊 活动列表显示'
                ],
                'kill': [
                    '💥 问题已解决',
                    '🧹 清理完成',
                    '⚡ 果断处置'
                ]
            },
            'error': {
                'default': [
                    '❌ 操作遇到问题',
                    '⚠️ 执行失败',
                    '🔧 需要重新尝试'
                ],
                'permission': [
                    '🔒 权限不足',
                    '🚫 访问被拒绝',
                    '⚡ 需要更高权限'
                ],
                'not_found': [
                    '🔍 未找到目标',
                    '❓ 文件不存在',
                    '🚫 路径错误'
                ]
            }
        }
        
        if success:
            command_messages = messages['success'].get(command_type, [])
            if command_messages:
                return random.choice(command_messages)
            return random.choice(messages['success']['default'])
        else:
            return random.choice(messages['error']['default'])
    
    def generate_cafe_feedback(self, command_result):
        """生成咖啡馆主题的反馈"""
        cafe_responses = {
            'success': [
                '☕ 咖啡机运转正常！',
                '👨‍🍳 咖啡师技能提升！',
                '📊 营业额稳步增长！',
                '😊 顾客满意度上升！',
                '🏪 咖啡馆运营良好！'
            ],
            'error': [
                '☕ 咖啡机卡住了！',
                '👨‍🍳 员工技能待提升！',
                '📊 运营出现问题！',
                '😟 顾客有些不满！',
                '🏪 需要改善服务！'
            ]
        }
        
        return random.choice(cafe_responses.get(command_result, cafe_responses['success']))
    
    def get_animation_config(self, effect_type):
        """获取动画配置"""
        animation_configs = {
            'success_bounce': {
                'duration': 600,
                'easing': 'ease-out',
                'keyframes': [
                    {'transform': 'scale(1)', 'opacity': 1},
                    {'transform': 'scale(1.2)', 'opacity': 0.8},
                    {'transform': 'scale(1)', 'opacity': 1}
                ]
            },
            'error_shake': {
                'duration': 500,
                'easing': 'ease-in-out',
                'keyframes': [
                    {'transform': 'translateX(0)'},
                    {'transform': 'translateX(-5px)'},
                    {'transform': 'translateX(5px)'},
                    {'transform': 'translateX(-3px)'},
                    {'transform': 'translateX(3px)'},
                    {'transform': 'translateX(0)'}
                ]
            },
            'creation': {
                'duration': 2000,
                'easing': 'ease-out',
                'keyframes': [
                    {'transform': 'scale(0)', 'opacity': 0},
                    {'transform': 'scale(1.1)', 'opacity': 0.8},
                    {'transform': 'scale(1)', 'opacity': 1}
                ]
            },
            'level_up_glow': {
                'duration': 4000,
                'easing': 'ease-in-out',
                'keyframes': [
                    {'box-shadow': '0 0 0px rgba(255,215,0,0)'},
                    {'box-shadow': '0 0 20px rgba(255,215,0,0.8)'},
                    {'box-shadow': '0 0 0px rgba(255,215,0,0)'}
                ]
            }
        }
        
        return animation_configs.get(effect_type, animation_configs.get('success_bounce'))
    
    def create_particle_system(self, particle_type, count=10):
        """创建粒子系统配置"""
        particle_systems = {
            'success_sparkles': {
                'count': count,
                'color': '#FFD700',
                'size': [2, 6],
                'velocity': [20, 60],
                'gravity': 0.1,
                'lifetime': 2000
            },
            'coin_fall': {
                'count': count,
                'color': '#FFA500',
                'size': [4, 8],
                'velocity': [10, 30],
                'gravity': 0.3,
                'lifetime': 3000
            },
            'coffee_steam': {
                'count': count,
                'color': '#D2B48C',
                'size': [8, 16],
                'velocity': [5, 15],
                'gravity': -0.05,
                'lifetime': 4000
            },
            'search_beam': {
                'count': count,
                'color': '#00BFFF',
                'size': [2, 4],
                'velocity': [50, 100],
                'gravity': 0,
                'lifetime': 1000
            },
            'error_shake': {
                'count': count,
                'color': '#FF4500',
                'size': [3, 8],
                'velocity': [30, 80],
                'gravity': 0.2,
                'lifetime': 1500
            }
        }
        
        return particle_systems.get(particle_type, particle_systems['success_sparkles'])
    
    def get_sound_effect_config(self, sound_type):
        """获取音效配置"""
        sound_configs = {
            'success': {
                'volume': 0.6,
                'frequency': 800,
                'duration': 200,
                'waveform': 'sine'
            },
            'error': {
                'volume': 0.4,
                'frequency': 200,
                'duration': 300,
                'waveform': 'square'
            },
            'creation': {
                'volume': 0.5,
                'frequency': 600,
                'duration': 400,
                'waveform': 'sawtooth'
            },
            'directory_change': {
                'volume': 0.3,
                'frequency': 400,
                'duration': 150,
                'waveform': 'triangle'
            }
        }
        
        return sound_configs.get(sound_type, sound_configs['success'])
    
    def generate_terminal_output(self, command, command_type, success=True):
        """生成终端输出样式"""
        if not success:
            return {
                'output': f'command not found: {command}',
                'style': 'error',
                'prefix': 'guest@cafe:~$'
            }
        
        # 根据命令类型生成模拟输出
        outputs = {
            'pwd': '/home/guest/cafe',
            'ls': 'Cafe/\nDrinks/  Records/  Staff/\nmenu.txt',
            'mkdir': f'目录 "{command.split()[-1]}" 已创建',
            'touch': f'文件 "{command.split()[-1]}" 已创建',
            'cat': '咖啡馆菜单已显示...',
            'find': '搜索完成，找到 5 个文件',
            'useradd': f'用户 "{command.split()[-1]}" 创建成功',
            'ps': 'PID    COMMAND\n1234   coffee_machine\n5678   menu_server',
            'kill': f'进程 {command.split()[-1]} 已终止'
        }
        
        base_output = outputs.get(command_type, '命令执行成功')
        
        return {
            'output': base_output,
            'style': 'success',
            'prefix': 'guest@cafe:~$'
        }
    
    def create_notification_config(self, message_type, title, message):
        """创建通知配置"""
        notification_configs = {
            'success': {
                'icon': '✅',
                'color': '#78A87E',
                'duration': 3000,
                'sound': 'success'
            },
            'error': {
                'icon': '❌',
                'color': '#C75450',
                'duration': 4000,
                'sound': 'error'
            },
            'warning': {
                'icon': '⚠️',
                'color': '#E4A65B',
                'duration': 3500,
                'sound': 'warning'
            },
            'info': {
                'icon': 'ℹ️',
                'color': '#4A90E2',
                'duration': 2500,
                'sound': 'info'
            }
        }
        
        config = notification_configs.get(message_type, notification_configs['info'])
        config.update({
            'title': title,
            'message': message,
            'timestamp': datetime.now().isoformat()
        })
        
        return config
    
    def generate_hint_message(self, current_task, failed_command=None):
        """生成智能提示消息"""
        if failed_command:
            return {
                'type': 'error_hint',
                'message': f'命令 "{failed_command}" 执行失败。尝试使用正确的语法或查看帮助文档。',
                'suggestions': [
                    '检查命令拼写',
                    '查看帮助: man 命令名',
                    '尝试简化命令'
                ]
            }
        
        task_hints = {
            1: {
                'message': '尝试使用 mkdir -p Cafe/{Drinks,Records,Staff} 来一次性创建所有目录',
                'hints': [
                    '使用花括号语法可以创建多个目录',
                    '-p 参数允许创建多级目录',
                    '确保目录名拼写正确'
                ]
            },
            2: {
                'message': '使用 useradd 命令创建新用户',
                'hints': [
                    '格式: useradd 用户名',
                    '用户名不能包含空格',
                    '可以尝试 barista_lee 作为用户名'
                ]
            },
            3: {
                'message': '先创建文件，再查看内容',
                'hints': [
                    '使用 touch 创建文件',
                    '使用 cat 查看文件内容',
                    '文件名应该有意义，如 menu.txt'
                ]
            }
        }
        
        return task_hints.get(current_task, {
            'message': '继续学习Linux命令，掌握更多技能！',
            'hints': ['多练习，多尝试', '查看帮助文档', '不怕犯错误']
        })