/**
 * 终端模拟器模块
 * 处理终端输入输出、命令历史、自动补全等功能
 */

class Terminal {
    constructor() {
        this.input = document.getElementById('terminalInput');
        this.output = document.getElementById('terminalOutput');
        this.cursor = document.getElementById('terminalCursor');
        this.executeBtn = document.getElementById('executeBtn');
        
        this.commandHistory = [];
        this.historyIndex = -1;
        this.suggestions = [];
        this.currentSuggestion = 0;
        
        this.setupEventListeners();
        this.setupKeyboardShortcuts();
        this.startCursorBlink();
    }
    
    setupEventListeners() {
        // 输入框事件
        this.input.addEventListener('input', (e) => {
            this.handleInput(e.target.value);
        });
        
        this.input.addEventListener('keydown', (e) => {
            this.handleKeyDown(e);
        });
        
        this.input.addEventListener('focus', () => {
            this.showFocusIndicator();
        });
        
        this.input.addEventListener('blur', () => {
            this.hideFocusIndicator();
        });
        
        // 执行按钮事件
        this.executeBtn.addEventListener('click', () => {
            this.executeCurrentCommand();
        });
        
        // 终端输出点击事件
        this.output.addEventListener('click', () => {
            this.input.focus();
        });
    }
    
    setupKeyboardShortcuts() {
        document.addEventListener('keydown', (e) => {
            // Ctrl+C 清空输入
            if (e.ctrlKey && e.key === 'c') {
                e.preventDefault();
                this.clearInput();
                this.addToOutput('^C\n', 'warning');
            }
            
            // Ctrl+L 清屏
            if (e.ctrlKey && e.key === 'l') {
                e.preventDefault();
                this.clearScreen();
                this.addToOutput('guest@cafe:~$ ', 'prompt');
            }
            
            // Tab 自动补全
            if (e.key === 'Tab') {
                e.preventDefault();
                this.autoComplete();
            }
            
            // 方向键历史浏览
            if (e.key === 'ArrowUp' || e.key === 'ArrowDown') {
                if (document.activeElement === this.input) {
                    e.preventDefault();
                    this.navigateHistory(e.key === 'ArrowUp' ? -1 : 1);
                }
            }
        });
    }
    
    startCursorBlink() {
        setInterval(() => {
            if (this.cursor) {
                this.cursor.style.opacity = this.cursor.style.opacity === '0' ? '1' : '0';
            }
        }, 530); // 接近真实终端的光标闪烁频率
    }
    
    handleInput(value) {
        // 更新命令建议
        this.updateSuggestions(value);
        
        // 检查是否需要高亮语法
        this.highlightSyntax(value);
    }
    
    handleKeyDown(e) {
        switch (e.key) {
            case 'Enter':
                e.preventDefault();
                this.executeCurrentCommand();
                break;
                
            case 'Escape':
                e.preventDefault();
                this.clearInput();
                this.hideSuggestions();
                break;
                
            case 'Tab':
                e.preventDefault();
                this.autoComplete();
                break;
        }
    }
    
    executeCurrentCommand() {
        const command = this.input.value.trim();
        
        if (!command) {
            this.addToOutput('guest@cafe:~$ \n', 'prompt');
            return;
        }
        
        // 添加到历史记录
        this.addToHistory(command);
        
        // 显示执行的命令
        this.addToOutput(`guest@cafe:~$ ${command}\n`, 'prompt');
        
        // 清空输入框
        this.input.value = '';
        this.hideSuggestions();
        
        // 执行命令
        this.executeCommand(command);
    }
    
    async executeCommand(command) {
        // 显示执行中的光标
        this.showExecutingCursor();
        
        try {
            const result = await game.executeCommand(command);
            this.hideExecutingCursor();
            
            if (result && !result.success && result.error) {
                // 错误处理
                this.addToOutput(`bash: ${command}: ${result.error}\n`, 'error');
            }
        } catch (error) {
            this.hideExecutingCursor();
            this.addToOutput(`执行命令时发生错误: ${error.message}\n`, 'error');
        }
    }
    
    addToHistory(command) {
        // 避免重复命令
        if (this.commandHistory.length === 0 || 
            this.commandHistory[this.commandHistory.length - 1] !== command) {
            this.commandHistory.push(command);
        }
        this.historyIndex = -1;
    }
    
    navigateHistory(direction) {
        if (this.commandHistory.length === 0) return;
        
        this.historyIndex += direction;
        
        if (this.historyIndex < -1) {
            this.historyIndex = this.commandHistory.length - 1;
        } else if (this.historyIndex >= this.commandHistory.length) {
            this.historyIndex = -1;
            this.input.value = '';
            return;
        }
        
        if (this.historyIndex === -1) {
            this.input.value = '';
        } else {
            this.input.value = this.commandHistory[this.historyIndex];
        }
    }
    
    addToOutput(text, className = 'output') {
        const line = document.createElement('div');
        line.className = `terminal-line ${className}`;
        line.innerHTML = text;
        this.output.appendChild(line);
        this.scrollToBottom();
    }
    
    scrollToBottom() {
        this.output.scrollTop = this.output.scrollHeight;
    }
    
    clearInput() {
        this.input.value = '';
        this.hideSuggestions();
    }
    
    clearScreen() {
        this.output.innerHTML = '';
        this.addToOutput('guest@cafe:~$ ', 'prompt');
    }
    
    showFocusIndicator() {
        this.input.style.outline = '2px solid var(--prompt)';
        this.input.style.outlineOffset = '2px';
    }
    
    hideFocusIndicator() {
        this.input.style.outline = 'none';
    }
    
    showExecutingCursor() {
        this.addToOutput('正在执行...\n', 'output');
    }
    
    hideExecutingCursor() {
        // 移除最后的"正在执行..."行
        const lines = this.output.querySelectorAll('.terminal-line');
        if (lines.length > 0) {
            const lastLine = lines[lines.length - 1];
            if (lastLine.textContent === '正在执行...') {
                lastLine.remove();
            }
        }
    }
    
    // ===== 自动补全系统 =====
    updateSuggestions(input) {
        if (!input || input.includes(' ')) {
            this.hideSuggestions();
            return;
        }
        
        // 获取可用命令
        const availableCommands = game.gameState?.unlocked_commands || ['pwd', 'ls', 'cd'];
        this.suggestions = availableCommands.filter(cmd => 
            cmd.startsWith(input)
        ).slice(0, 5);
        
        if (this.suggestions.length > 0) {
            this.showSuggestions();
        } else {
            this.hideSuggestions();
        }
    }
    
    showSuggestions() {
        // 移除现有建议
        this.hideSuggestions();
        
        // 创建建议容器
        const suggestionsDiv = document.createElement('div');
        suggestionsDiv.id = 'command-suggestions';
        suggestionsDiv.className = 'terminal-suggestions';
        
        this.suggestions.forEach((suggestion, index) => {
            const item = document.createElement('div');
            item.className = `suggestion-item ${index === this.currentSuggestion ? 'active' : ''}`;
            item.textContent = suggestion;
            item.addEventListener('click', () => {
                this.selectSuggestion(suggestion);
            });
            suggestionsDiv.appendChild(item);
        });
        
        // 添加到终端输出
        this.output.appendChild(suggestionsDiv);
        this.scrollToBottom();
    }
    
    hideSuggestions() {
        const suggestions = document.getElementById('command-suggestions');
        if (suggestions) {
            suggestions.remove();
        }
        this.currentSuggestion = 0;
    }
    
    autoComplete() {
        if (this.suggestions.length === 0) return;
        
        if (this.suggestions.length === 1) {
            // 只有一个建议，直接补全
            this.selectSuggestion(this.suggestions[0]);
        } else {
            // 多个建议，循环切换
            this.currentSuggestion = (this.currentSuggestion + 1) % this.suggestions.length;
            this.updateSuggestionHighlight();
        }
    }
    
    selectSuggestion(suggestion) {
        this.input.value = suggestion;
        this.hideSuggestions();
        this.input.focus();
    }
    
    updateSuggestionHighlight() {
        const suggestions = document.querySelectorAll('.suggestion-item');
        suggestions.forEach((item, index) => {
            item.classList.toggle('active', index === this.currentSuggestion);
        });
    }
    
    // ===== 语法高亮 =====
    highlightSyntax(input) {
        // 这里可以实现简单的语法高亮
        // 例如高亮命令、参数、路径等
        if (!input) return;
        
        // 简单的命令高亮
        const commands = ['pwd', 'ls', 'cd', 'mkdir', 'touch', 'cat', 'find', 'useradd', 'ps', 'kill'];
        const parts = input.split(' ');
        
        if (parts.length > 0 && commands.includes(parts[0])) {
            // 可以在这里添加高亮逻辑
            this.input.style.color = 'var(--prompt)';
        } else {
            this.input.style.color = 'var(--prompt)';
        }
    }
    
    // ===== 特殊命令处理 =====
    handleSpecialCommands(command) {
        const specialCommands = {
            'help': () => this.showHelp(),
            'clear': () => this.clearScreen(),
            'history': () => this.showHistory(),
            'version': () => this.showVersion(),
            'credits': () => this.showCredits(),
            'reset': () => this.resetTerminal()
        };
        
        const cmd = command.split(' ')[0];
        if (specialCommands[cmd]) {
            specialCommands[cmd]();
            return true;
        }
        
        return false;
    }
    
    showHelp() {
        this.addToOutput('\n=== 命令行咖啡馆帮助 ===\n', 'info');
        this.addToOutput('可用命令:\n', 'output');
        this.addToOutput('  pwd    - 显示当前目录\n', 'output');
        this.addToOutput('  ls     - 列出目录内容\n', 'output');
        this.addToOutput('  cd     - 切换目录\n', 'output');
        this.addToOutput('  mkdir  - 创建目录\n', 'output');
        this.addToOutput('  touch  - 创建文件\n', 'output');
        this.addToOutput('  cat    - 查看文件内容\n', 'output');
        this.addToOutput('  find   - 查找文件\n', 'output');
        this.addToOutput('  useradd - 创建用户\n', 'output');
        this.addToOutput('  ps     - 查看进程\n', 'output');
        this.addToOutput('  kill   - 终止进程\n', 'output');
        this.addToOutput('\n特殊命令:\n', 'info');
        this.addToOutput('  help    - 显示此帮助\n', 'output');
        this.addToOutput('  clear   - 清屏\n', 'output');
        this.addToOutput('  history - 显示命令历史\n', 'output');
        this.addToOutput('  version - 显示版本信息\n', 'output');
        this.addToOutput('  credits - 显示制作信息\n', 'output');
        this.addToOutput('\n快捷键:\n', 'info');
        this.addToOutput('  Tab     - 自动补全\n', 'output');
        this.addToOutput('  ↑/↓     - 命令历史浏览\n', 'output');
        this.addToOutput('  Ctrl+C  - 清空输入\n', 'output');
        this.addToOutput('  Ctrl+L  - 清屏\n', 'output');
        this.addToOutput('\n', 'output');
    }
    
    showHistory() {
        this.addToOutput('\n=== 命令历史 ===\n', 'info');
        if (this.commandHistory.length === 0) {
            this.addToOutput('暂无命令历史\n', 'output');
        } else {
            this.commandHistory.forEach((cmd, index) => {
                this.addToOutput(`  ${index + 1}  ${cmd}\n`, 'output');
            });
        }
        this.addToOutput('\n', 'output');
    }
    
    showVersion() {
        this.addToOutput('\n命令行咖啡馆 v1.0.0\n', 'info');
        this.addToOutput('Linux命令学习游戏\n', 'output');
        this.addToOutput('构建时间: 2025-12-01\n', 'output');
        this.addToOutput('引擎: Flask + Vanilla JavaScript\n', 'output');
        this.addToOutput('\n', 'output');
    }
    
    showCredits() {
        this.addToOutput('\n=== 制作信息 ===\n', 'info');
        this.addToOutput('开发者: MiniMax Agent\n', 'output');
        this.addToOutput('设计理念: 通过游戏化学习Linux命令\n', 'output');
        this.addToOutput('目标用户: 编程初学者、Linux学习者\n', 'output');
        this.addToOutput('特色功能: 渐进式学习、可视化反馈、任务驱动\n', 'output');
        this.addToOutput('\n感谢使用命令行咖啡馆！\n', 'info');
        this.addToOutput('祝你学习愉快！☕\n', 'output');
        this.addToOutput('\n', 'output');
    }
    
    resetTerminal() {
        this.commandHistory = [];
        this.historyIndex = -1;
        this.suggestions = [];
        this.currentSuggestion = 0;
        this.clearScreen();
        this.addToOutput('终端已重置\n', 'success');
        this.addToOutput('guest@cafe:~$ ', 'prompt');
    }
    
    // ===== 获取方法 =====
    getCommandHistory() {
        return this.commandHistory;
    }
    
    getCurrentInput() {
        return this.input.value;
    }
    
    focus() {
        this.input.focus();
    }
}

// 创建全局终端实例
let terminal;

// 页面加载完成后初始化终端
document.addEventListener('DOMContentLoaded', () => {
    setTimeout(() => {
        terminal = new Terminal();
        
        // 设置默认提示
        setTimeout(() => {
            terminal.addToOutput('欢迎来到命令行咖啡馆！输入 "help" 查看可用命令。\n', 'info');
            terminal.addToOutput('guest@cafe:~$ ', 'prompt');
            terminal.focus();
        }, 1000);
    }, 100);
});

// 全局函数
function executeCommand() {
    if (terminal) {
        terminal.executeCurrentCommand();
    }
}

function clearTerminal() {
    if (terminal) {
        terminal.clearScreen();
    }
}