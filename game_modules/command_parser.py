#!/usr/bin/env python3
"""
命令解析器模块
解析用户输入的Linux命令并验证语法
"""

import re
import json

class CommandParser:
    """Linux命令解析器"""
    
    def __init__(self):
        # 支持的命令列表
        self.supported_commands = {
            'basic': ['pwd', 'ls', 'cd', 'echo'],
            'file_operations': ['mkdir', 'touch', 'cat', 'cp', 'mv', 'rm', 'rmdir'],
            'search': ['find', 'grep'],
            'permissions': ['chmod', 'chown'],
            'user_management': ['useradd', 'usermod', 'userdel', 'passwd'],
            'process': ['ps', 'kill', 'top', 'jobs'],
            'system': ['df', 'du', 'free', 'whoami'],
            'text_processing': ['head', 'tail', 'wc', 'sort', 'uniq']
        }
        
        # 命令语法规则
        self.command_patterns = {
            'pwd': r'^pwd\s*$',
            'ls': r'^ls(\s+[-a-zA-Z0-9_/]+)?\s*$',
            'cd': r'^cd(\s+[-a-zA-Z0-9_/~]+)?\s*$',
            'mkdir': r'^mkdir(\s+[-p]+)?\s+([-a-zA-Z0-9_/{}]+)\s*$',
            'touch': r'^touch\s+([-a-zA-Z0-9_/.]+)\s*$',
            'cat': r'^cat\s+([-a-zA-Z0-9_/.]+)\s*$',
            'find': r'^find(\s+[-a-zA-Z0-9_/]+)?(\s+[-a-zA-Z0-9_]+)?(\s+[-a-zA-Z0-9_/]+)?\s*$',
            'useradd': r'^useradd\s+([-a-zA-Z0-9_]+)\s*$',
            'ps': r'^ps(\s+[-a-zA-Z]+)?\s*$',
            'kill': r'^kill(\s+[-]?[0-9]+)\s*$',
            'chmod': r'^chmod\s+([0-9]+|[-+][rwx]+)\s+([-a-zA-Z0-9_/.]+)\s*$'
        }
        
        # 命令帮助文档
        self.command_help = {
            'pwd': 'pwd - 显示当前工作目录\n用法: pwd',
            'ls': 'ls - 列出目录内容\n用法: ls [目录] [选项]\n示例: ls, ls -la, ls /home',
            'cd': 'cd - 切换工作目录\n用法: cd [目录]\n示例: cd /home, cd ~, cd ..',
            'mkdir': 'mkdir - 创建目录\n用法: mkdir [选项] 目录名\n选项: -p 创建多级目录\n示例: mkdir cafe, mkdir -p cafe/drinks',
            'touch': 'touch - 创建文件或更新文件时间\n用法: touch 文件名\n示例: touch menu.txt',
            'cat': 'cat - 显示文件内容\n用法: cat 文件名\n示例: cat menu.txt',
            'find': 'find - 查找文件\n用法: find [路径] [选项] [表达式]\n示例: find /home -name "*.txt"',
            'useradd': 'useradd - 创建新用户\n用法: useradd 用户名\n示例: useradd barista_lee',
            'ps': 'ps - 显示进程状态\n用法: ps [选项]\n示例: ps, ps aux',
            'kill': 'kill - 终止进程\n用法: kill [信号] 进程ID\n示例: kill 1234, kill -9 5678',
            'chmod': 'chmod - 修改文件权限\n用法: chmod 权限 文件名\n示例: chmod 755 script.sh'
        }
    
    def parse(self, command_line):
        """
        解析命令行输入
        
        Args:
            command_line (str): 用户输入的命令行
            
        Returns:
            dict: 解析结果，包含命令类型、参数等
        """
        command_line = command_line.strip()
        
        # 基本验证
        if not command_line:
            return {
                'type': 'empty',
                'args': [],
                'original': command_line
            }
        
        # 提取命令和参数
        parts = command_line.split()
        if not parts:
            return {
                'type': 'unknown',
                'args': [],
                'original': command_line
            }
        
        command = parts[0]
        args = parts[1:]
        
        # 检查命令是否支持
        if command not in self.get_all_commands():
            return {
                'type': 'unknown',
                'args': args,
                'original': command_line,
                'error': f'命令 "{command}" 不被支持'
            }
        
        # 验证语法
        validation_result = self._validate_syntax(command, command_line)
        if not validation_result['valid']:
            return {
                'type': 'invalid',
                'args': args,
                'original': command_line,
                'error': validation_result['error']
            }
        
        return {
            'type': command,
            'args': args,
            'original': command_line,
            'parsed_args': validation_result.get('parsed_args', [])
        }
    
    def _validate_syntax(self, command, command_line):
        """验证命令语法"""
        if command not in self.command_patterns:
            return {'valid': False, 'error': f'命令 "{command}" 的语法检查未实现'}
        
        pattern = self.command_patterns[command]
        match = re.match(pattern, command_line, re.IGNORECASE)
        
        if not match:
            # 特殊处理某些命令的宽松匹配
            if command == 'ls' and re.match(r'^ls(\s+.*)?$', command_line):
                return {'valid': True}
            elif command == 'cd' and re.match(r'^cd(\s+.*)?$', command_line):
                return {'valid': True}
            else:
                return {
                    'valid': False, 
                    'error': f'命令 "{command}" 语法错误'
                }
        
        # 提取捕获的组
        groups = match.groups()
        parsed_args = []
        
        # 解析参数
        if command == 'mkdir':
            parsed_args = self._parse_mkdir_args(groups)
        elif command == 'ls':
            parsed_args = self._parse_ls_args(groups)
        elif command == 'cd':
            parsed_args = self._parse_cd_args(groups)
        elif command == 'find':
            parsed_args = self._parse_find_args(groups)
        elif command == 'chmod':
            parsed_args = self._parse_chmod_args(groups)
        else:
            parsed_args = [arg for arg in groups if arg]
        
        return {
            'valid': True,
            'parsed_args': parsed_args
        }
    
    def _parse_mkdir_args(self, groups):
        """解析mkdir命令参数"""
        args = []
        if groups[0] and '-p' in groups[0]:
            args.append('-p')
        if groups[1]:
            # 解析花括号语法 {a,b}
            directory = groups[1]
            if '{' in directory and '}' in directory:
                # 简化处理：返回原始目录名
                args.append(directory)
            else:
                args.append(directory)
        return args
    
    def _parse_ls_args(self, groups):
        """解析ls命令参数"""
        args = []
        if groups[0]:
            args.append(groups[0])
        return args
    
    def _parse_cd_args(self, groups):
        """解析cd命令参数"""
        args = []
        if groups[0]:
            args.append(groups[0])
        return args
    
    def _parse_find_args(self, groups):
        """解析find命令参数"""
        args = []
        for group in groups:
            if group:
                args.append(group)
        return args
    
    def _parse_chmod_args(self, groups):
        """解析chmod命令参数"""
        args = []
        if groups[0]:
            args.append(groups[0])
        if groups[1]:
            args.append(groups[1])
        return args
    
    def get_all_commands(self):
        """获取所有支持的命令"""
        all_commands = []
        for category in self.supported_commands.values():
            all_commands.extend(category)
        return all_commands
    
    def get_commands_by_category(self):
        """按类别获取命令"""
        return self.supported_commands
    
    def get_help(self, command_name):
        """获取命令帮助"""
        return self.command_help.get(command_name, f'命令 "{command_name}" 的帮助信息未找到')
    
    def suggest_commands(self, partial_input):
        """根据部分输入建议命令"""
        all_commands = self.get_all_commands()
        suggestions = []
        
        for command in all_commands:
            if command.startswith(partial_input.lower()):
                suggestions.append(command)
        
        return suggestions[:5]  # 最多返回5个建议
    
    def get_command_examples(self, command_name):
        """获取命令使用示例"""
        examples = {
            'pwd': ['pwd'],
            'ls': ['ls', 'ls -la', 'ls /home'],
            'cd': ['cd /home', 'cd ~', 'cd ..'],
            'mkdir': ['mkdir cafe', 'mkdir -p cafe/{drinks,records,staff}'],
            'touch': ['touch menu.txt'],
            'cat': ['cat menu.txt'],
            'find': ['find /home -name "*.txt"'],
            'useradd': ['useradd barista_lee'],
            'ps': ['ps', 'ps aux'],
            'kill': ['kill 1234', 'kill -9 5678']
        }
        
        return examples.get(command_name, [])
    
    def validate_and_suggest(self, invalid_command):
        """验证命令并提供建议"""
        # 检查是否是拼写错误
        all_commands = self.get_all_commands()
        suggestions = []
        
        for command in all_commands:
            # 计算编辑距离
            distance = self._levenshtein_distance(invalid_command, command)
            if distance <= 2:  # 编辑距离小于等于2
                suggestions.append(command)
        
        return suggestions[:3]
    
    def _levenshtein_distance(self, s1, s2):
        """计算编辑距离"""
        if len(s1) < len(s2):
            return self._levenshtein_distance(s2, s1)
        
        if len(s2) == 0:
            return len(s1)
        
        previous_row = list(range(len(s2) + 1))
        for i, c1 in enumerate(s1):
            current_row = [i + 1]
            for j, c2 in enumerate(s2):
                insertions = previous_row[j + 1] + 1
                deletions = current_row[j] + 1
                substitutions = previous_row[j] + (c1 != c2)
                current_row.append(min(insertions, deletions, substitutions))
            previous_row = current_row
        
        return previous_row[-1]