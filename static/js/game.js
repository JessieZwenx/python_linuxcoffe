/**
 * 《命令行咖啡馆》主游戏逻辑
 * 处理游戏状态、任务系统、API交互等核心功能
 */

class Game {
    constructor() {
        this.gameState = null;
        this.currentTask = null;
        this.isLoading = true;
        this.commandHistory = [];
        this.currentStreak = 0;
        
        this.init();
    }
    
    async init() {
        try {
            await this.loadGameState();
            await this.loadCurrentTask();
            this.setupEventListeners();
            this.startGameLoop();
            this.updateUI();
            this.isLoading = false;
            
            console.log('🎮 游戏初始化完成');
        } catch (error) {
            console.error('游戏初始化失败:', error);
            this.showNotification('游戏加载失败，请刷新页面重试', 'error');
        }
    }
    
    // ===== 游戏状态管理 =====
    async loadGameState() {
        try {
            const response = await fetch('/api/game/state');
            if (!response.ok) throw new Error('Failed to fetch game state');
            
            this.gameState = await response.json();
            console.log('📊 游戏状态已加载:', this.gameState);
        } catch (error) {
            console.error('加载游戏状态失败:', error);
            // 使用默认状态
            this.gameState = this.getDefaultGameState();
        }
    }
    
    async loadCurrentTask() {
        try {
            const response = await fetch('/api/tasks/current');
            if (!response.ok) throw new Error('Failed to fetch current task');
            
            this.currentTask = await response.json();
            this.updateTaskUI();
            console.log('📋 当前任务已加载:', this.currentTask);
        } catch (error) {
            console.error('加载当前任务失败:', error);
        }
    }
    
    getDefaultGameState() {
        return {
            money: 200,
            level: 1,
            xp: 0,
            xp_to_next: 100,
            current_task: 1,
            completed_tasks: [],
            cafe_areas: {
                drinks: false,
                records: false,
                staff: false
            },
            unlocked_commands: ['pwd', 'ls', 'cd'],
            command_history: [],
            performance_stats: {
                commands_executed: 0,
                successful_commands: 0,
                failed_commands: 0,
                total_success_streak: 0,
                current_success_streak: 0
            }
        };
    }
    
    // ===== 终端命令执行 =====
    async executeCommand(command) {
        if (!command.trim()) return;
        
        this.addToCommandHistory(command);
        this.displayCommandInTerminal(command);
        
        try {
            const response = await fetch('/api/command/execute', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ command: command.trim() })
            });
            
            const result = await response.json();
            
            if (result.success) {
                this.handleSuccessfulCommand(command, result);
            } else {
                this.handleFailedCommand(command, result);
            }
            
            this.gameState = result.game_state;
            this.updateUI();
            
            // 处理任务完成
            if (result.task_completed) {
                this.handleTaskCompletion(result);
            }
            
            return result;
            
        } catch (error) {
            console.error('命令执行失败:', error);
            this.displayTerminalOutput(`错误: 命令执行失败\n`, 'error');
            return { success: false, error: '网络连接失败' };
        }
    }
    
    handleSuccessfulCommand(command, result) {
        this.currentStreak++;
        
        // 显示成功输出
        if (result.output) {
            this.displayTerminalOutput(result.output + '\n');
        } else {
            this.displayTerminalOutput('命令执行成功\n');
        }
        
        // 添加成功动画效果
        this.addVisualEffect('success');
        
        // 更新统计
        this.updateStatistics('success');
        
        // 显示成功消息
        const successMessages = [
            '☕ 咖啡机运转正常！',
            '👨‍🍳 咖啡师技能提升！',
            '📊 营业额稳步增长！',
            '😊 顾客满意度上升！',
            '🏪 咖啡馆运营良好！'
        ];
        
        this.showNotification(
            successMessages[Math.floor(Math.random() * successMessages.length)],
            'success'
        );
    }
    
    handleFailedCommand(command, result) {
        this.currentStreak = 0;
        
        // 显示错误输出
        if (result.error) {
            this.displayTerminalOutput(`错误: ${result.error}\n`, 'error');
        } else {
            this.displayTerminalOutput(`错误: 命令执行失败\n`, 'error');
        }
        
        // 添加错误动画效果
        this.addVisualEffect('error');
        
        // 更新统计
        this.updateStatistics('error');
        
        // 显示错误消息
        const errorMessages = [
            '☕ 咖啡机卡住了！',
            '👨‍🍳 员工技能待提升！',
            '📊 运营出现问题！',
            '😟 顾客有些不满！',
            '🏪 需要改善服务！'
        ];
        
        this.showNotification(
            errorMessages[Math.floor(Math.random() * errorMessages.length)],
            'error'
        );
    }
    
    handleTaskCompletion(result) {
        const rewardText = `+${result.new_task_reward} 金币`;
        
        this.showNotification(
            `🎉 任务完成！获得奖励 ${rewardText}`,
            'success',
            5000
        );
        
        // 显示任务完成动画
        this.addTaskCompletionEffect();
        
        // 重新加载当前任务
        setTimeout(() => {
            this.loadCurrentTask();
        }, 2000);
    }
    
    // ===== UI 更新方法 =====
    updateUI() {
        if (!this.gameState) return;
        
        this.updateStatsDisplay();
        this.updateCafeAreas();
        this.updateTerminalPrompt();
        this.updateCommandSuggestions();
    }
    
    updateStatsDisplay() {
        const { money, level, xp, xp_to_next } = this.gameState;
        
        document.getElementById('moneyDisplay').textContent = money;
        document.getElementById('levelDisplay').textContent = `Lvl ${level}`;
        document.getElementById('xpText').textContent = `${xp}/${xp_to_next}`;
        
        const xpPercentage = (xp / xp_to_next) * 100;
        document.getElementById('xpFill').style.width = `${xpPercentage}%`;
    }
    
    updateCafeAreas() {
        const areas = this.gameState.cafe_areas;
        
        Object.keys(areas).forEach(areaName => {
            const area = document.getElementById(`${areaName}Area`);
            const status = document.getElementById(`${areaName}Status`);
            
            if (areas[areaName]) {
                area.classList.remove('locked');
                area.classList.add('unlocked');
                status.textContent = '✅ 已解锁';
                status.style.backgroundColor = 'var(--success)';
            } else {
                area.classList.remove('unlocked');
                area.classList.add('locked');
                status.textContent = '🔒 已锁定';
                status.style.backgroundColor = 'var(--error)';
            }
        });
    }
    
    updateTerminalPrompt() {
        const prompt = document.querySelector('.prompt');
        if (prompt) {
            prompt.textContent = `guest@cafe:~$`;
        }
    }
    
    updateTaskUI() {
        if (!this.currentTask) return;
        
        const taskCard = document.getElementById('currentTaskCard');
        if (!taskCard) return;
        
        if (this.currentTask.completed) {
            taskCard.innerHTML = `
                <div class="task-completed">
                    <h4>🎉 恭喜完成！</h4>
                    <p>你已完成所有教学任务。</p>
                    <button class="pixel-btn" onclick="game.exploreFreeMode()">自由探索</button>
                </div>
            `;
        } else {
            taskCard.innerHTML = `
                <div class="task-title">${this.currentTask.title}</div>
                <div class="task-description">${this.currentTask.description}</div>
                <div class="task-hint">💡 提示: ${this.currentTask.hint}</div>
                <div class="task-progress">
                    <div class="task-progress-fill" id="taskProgress" style="width: 0%"></div>
                </div>
            `;
            taskCard.classList.add('active');
        }
    }
    
    updateCommandSuggestions() {
        fetch('/api/commands/suggest')
            .then(response => response.json())
            .then(suggestions => {
                // 可以在这里更新命令建议UI
                console.log('命令建议:', suggestions);
            })
            .catch(error => console.error('获取命令建议失败:', error));
    }
    
    // ===== 终端显示方法 =====
    displayCommandInTerminal(command) {
        const terminalOutput = document.getElementById('terminalOutput');
        const line = document.createElement('div');
        line.className = 'terminal-line';
        line.innerHTML = `
            <span class="prompt">guest@cafe:~$</span>
            <span class="output">${command}</span>
        `;
        terminalOutput.appendChild(line);
        this.scrollTerminalToBottom();
    }
    
    displayTerminalOutput(output, type = 'output') {
        const terminalOutput = document.getElementById('terminalOutput');
        const line = document.createElement('div');
        line.className = `terminal-line ${type}`;
        line.innerHTML = `<span class="${type}">${output}</span>`;
        terminalOutput.appendChild(line);
        this.scrollTerminalToBottom();
    }
    
    scrollTerminalToBottom() {
        const terminalOutput = document.getElementById('terminalOutput');
        terminalOutput.scrollTop = terminalOutput.scrollHeight;
    }
    
    clearTerminal() {
        const terminalOutput = document.getElementById('terminalOutput');
        terminalOutput.innerHTML = `
            <div class="terminal-line">
                <span class="prompt">guest@cafe:~$</span>
                <span class="cursor" id="terminalCursor">|</span>
            </div>
        `;
    }
    
    // ===== 命令历史管理 =====
    addToCommandHistory(command) {
        this.commandHistory.push({
            command: command,
            timestamp: new Date().toISOString(),
            index: this.commandHistory.length
        });
        
        // 限制历史记录长度
        if (this.commandHistory.length > 50) {
            this.commandHistory = this.commandHistory.slice(-50);
        }
    }
    
    getCommandHistory() {
        return this.commandHistory;
    }
    
    // ===== 视觉效果 =====
    addVisualEffect(type) {
        const terminal = document.querySelector('.terminal-container');
        terminal.classList.add(`${type}-effect`);
        
        setTimeout(() => {
            terminal.classList.remove(`${type}-effect`);
        }, 1000);
    }
    
    addTaskCompletionEffect() {
        // 添加任务完成特效
        const gameContainer = document.querySelector('.game-container');
        gameContainer.classList.add('task-completion-effect');
        
        setTimeout(() => {
            gameContainer.classList.remove('task-completion-effect');
        }, 3000);
    }
    
    // ===== 通知系统 =====
    showNotification(message, type = 'info', duration = 3000) {
        const notification = document.getElementById('notification');
        const icon = document.getElementById('notificationIcon');
        const title = document.getElementById('notificationTitle');
        const messageElement = document.getElementById('notificationMessage');
        
        // 设置图标
        const icons = {
            success: '✅',
            error: '❌',
            warning: '⚠️',
            info: 'ℹ️'
        };
        icon.textContent = icons[type] || icons.info;
        
        // 设置类型和样式
        notification.className = `notification ${type}`;
        
        // 设置内容
        title.textContent = this.getNotificationTitle(type);
        messageElement.textContent = message;
        
        // 显示通知
        notification.style.display = 'block';
        
        // 自动隐藏
        setTimeout(() => {
            this.hideNotification();
        }, duration);
    }
    
    hideNotification() {
        const notification = document.getElementById('notification');
        notification.style.display = 'none';
    }
    
    getNotificationTitle(type) {
        const titles = {
            success: '成功',
            error: '错误',
            warning: '警告',
            info: '提示'
        };
        return titles[type] || '通知';
    }
    
    // ===== 成就系统 =====
    async checkAchievements() {
        try {
            const response = await fetch('/api/achievements/check');
            const achievements = await response.json();
            
            achievements.forEach(achievement => {
                this.showAchievementModal(achievement);
            });
        } catch (error) {
            console.error('检查成就失败:', error);
        }
    }
    
    showAchievementModal(achievement) {
        const modal = document.getElementById('achievementModal');
        const text = document.getElementById('achievementText');
        const reward = document.getElementById('achievementReward');
        
        text.textContent = achievement.title;
        reward.textContent = `+${achievement.reward.money} 金币, +${achievement.reward.xp} 经验值`;
        
        modal.style.display = 'flex';
    }
    
    // ===== 统计更新 =====
    updateStatistics(type) {
        if (!this.gameState.performance_stats) return;
        
        const stats = this.gameState.performance_stats;
        
        if (type === 'success') {
            stats.successful_commands++;
            stats.current_success_streak = this.currentStreak;
            stats.total_success_streak = Math.max(stats.total_success_streak, this.currentStreak);
        } else {
            stats.failed_commands++;
            stats.current_success_streak = 0;
        }
        
        // 更新统计显示
        this.updateStatisticsDisplay();
    }
    
    updateStatisticsDisplay() {
        const stats = this.gameState.performance_stats;
        const totalCommands = stats.commands_executed;
        const successRate = totalCommands > 0 ? 
            Math.round((stats.successful_commands / totalCommands) * 100) : 0;
        
        document.getElementById('successRate').textContent = `${successRate}%`;
        document.getElementById('bestStreak').textContent = stats.total_success_streak;
        document.getElementById('currentStreak').textContent = stats.current_success_streak;
        document.getElementById('totalCommands').textContent = totalCommands;
    }
    
    // ===== 事件监听器 =====
    setupEventListeners() {
        // 终端输入监听
        const terminalInput = document.getElementById('terminalInput');
        if (terminalInput) {
            terminalInput.addEventListener('keypress', (e) => {
                if (e.key === 'Enter') {
                    this.executeCommandFromInput();
                }
            });
            
            // 命令历史导航
            terminalInput.addEventListener('keydown', (e) => {
                if (e.key === 'ArrowUp') {
                    e.preventDefault();
                    this.navigateCommandHistory(-1);
                } else if (e.key === 'ArrowDown') {
                    e.preventDefault();
                    this.navigateCommandHistory(1);
                }
            });
        }
        
        // 标签页切换
        const tabButtons = document.querySelectorAll('.tab-btn');
        tabButtons.forEach(button => {
            button.addEventListener('click', (e) => {
                this.switchTab(e.target.dataset.tab);
            });
        });
        
        // 咖啡馆区域点击
        const cafeAreas = document.querySelectorAll('.cafe-area');
        cafeAreas.forEach(area => {
            area.addEventListener('click', (e) => {
                this.handleAreaClick(e.currentTarget.dataset.area);
            });
        });
        
        // 顾客点击
        const customerQueue = document.getElementById('customerQueue');
        if (customerQueue) {
            customerQueue.addEventListener('click', (e) => {
                if (e.target.classList.contains('customer')) {
                    this.handleCustomerClick(e.target.dataset.customer);
                }
            });
        }
    }
    
    executeCommandFromInput() {
        const terminalInput = document.getElementById('terminalInput');
        const command = terminalInput.value;
        
        if (command.trim()) {
            this.executeCommand(command);
            terminalInput.value = '';
        }
    }
    
    navigateCommandHistory(direction) {
        if (this.commandHistory.length === 0) return;
        
        const terminalInput = document.getElementById('terminalInput');
        const currentIndex = terminalInput.dataset.historyIndex ? 
            parseInt(terminalInput.dataset.historyIndex) : -1;
        
        let newIndex = currentIndex + direction;
        
        if (newIndex < -1) newIndex = this.commandHistory.length - 1;
        if (newIndex >= this.commandHistory.length) newIndex = -1;
        
        terminalInput.dataset.historyIndex = newIndex;
        
        if (newIndex === -1) {
            terminalInput.value = '';
        } else {
            terminalInput.value = this.commandHistory[newIndex].command;
        }
    }
    
    switchTab(tabName) {
        // 更新标签按钮状态
        document.querySelectorAll('.tab-btn').forEach(btn => {
            btn.classList.remove('active');
        });
        document.querySelector(`[data-tab="${tabName}"]`).classList.add('active');
        
        // 更新面板内容
        document.querySelectorAll('.panel-content').forEach(panel => {
            panel.classList.remove('active');
        });
        document.getElementById(`${tabName}Panel`).classList.add('active');
    }
    
    handleAreaClick(areaName) {
        const area = document.getElementById(`${areaName}Area`);
        if (area.classList.contains('locked')) {
            this.showNotification('该区域尚未解锁，完成相应任务即可解锁！', 'warning');
            return;
        }
        
        // 显示区域详情
        this.showAreaDetails(areaName);
    }
    
    showAreaDetails(areaName) {
        const areaDetails = {
            drinks: {
                title: '饮品区',
                description: '制作各种咖啡饮品',
                status: '营业中',
                capacity: '同时制作3杯'
            },
            records: {
                title: '记录区',
                description: '管理订单和客户记录',
                status: '正常运行',
                capacity: '存储1000条记录'
            },
            staff: {
                title: '员工区',
                description: '管理咖啡师和服务员',
                status: '人员充足',
                capacity: '雇佣5名员工'
            }
        };
        
        const details = areaDetails[areaName];
        if (details) {
            this.showNotification(
                `${details.title}: ${details.description} (${details.status})`,
                'info',
                4000
            );
        }
    }
    
    handleCustomerClick(customerId) {
        this.showNotification('顾客请求服务中...', 'info');
        // 这里可以添加顾客服务逻辑
    }
    
    // ===== 游戏循环 =====
    startGameLoop() {
        // 定期更新UI
        setInterval(() => {
            if (!this.isLoading) {
                this.updateStatisticsDisplay();
            }
        }, 1000);
        
        // 定期生成新顾客
        setInterval(() => {
            this.generateRandomCustomer();
        }, 30000); // 30秒
        
        // 定期检查成就
        setInterval(() => {
            this.checkAchievements();
        }, 10000); // 10秒
    }
    
    generateRandomCustomer() {
        // 这里可以实现随机顾客生成逻辑
        console.log('🧑‍🤝‍🧑 新顾客到达咖啡馆');
    }
    
    // ===== 特殊功能 =====
    exploreFreeMode() {
        this.showNotification('进入自由探索模式！', 'info');
        // 这里可以实现自由模式逻辑
    }
    
    async resetGame() {
        if (!confirm('确定要重置游戏吗？这将清除所有进度。')) {
            return;
        }
        
        try {
            const response = await fetch('/api/reset_game', { method: 'POST' });
            if (response.ok) {
                await this.loadGameState();
                await this.loadCurrentTask();
                this.commandHistory = [];
                this.currentStreak = 0;
                this.clearTerminal();
                this.updateUI();
                this.showNotification('游戏已重置', 'info');
            }
        } catch (error) {
            console.error('重置游戏失败:', error);
            this.showNotification('重置游戏失败', 'error');
        }
    }
}

// 全局游戏实例
let game;

// 页面加载完成后初始化游戏
document.addEventListener('DOMContentLoaded', () => {
    game = new Game();
});

// 全局函数
function showCommandHelp(command) {
    fetch(`/api/commands/help/${command}`)
        .then(response => response.json())
        .then(data => {
            const helpSection = document.getElementById('commandHelp');
            const title = document.getElementById('helpCommandTitle');
            const content = document.getElementById('helpCommandContent');
            
            title.textContent = `${command} 命令帮助`;
            content.textContent = data.help;
            helpSection.style.display = 'block';
        })
        .catch(error => console.error('获取命令帮助失败:', error));
}

function showSettings() {
    game.showNotification('设置功能开发中...', 'info');
}

function resetGame() {
    game.resetGame();
}

function closeAchievementModal() {
    document.getElementById('achievementModal').style.display = 'none';
}

function closeConfirmModal() {
    document.getElementById('confirmModal').style.display = 'none';
}

function hideNotification() {
    game.hideNotification();
}