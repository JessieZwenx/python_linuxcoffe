# 《命令行咖啡馆》- Linux命令学习游戏

一款结合2D模拟经营和Linux命令学习的创新教育游戏，通过在咖啡馆经营中学习命令行技能。

## 🎮 游戏简介

《命令行咖啡馆》是一款独特的教学游戏，将Linux命令行学习融入到咖啡馆经营的模拟环境中。玩家通过输入正确的Linux命令来管理咖啡馆的各种功能，在实践中掌握命令行技能。

### 核心特色

- 🎯 **任务驱动学习**: 通过完成咖啡馆经营任务来学习Linux命令
- 🏪 **可视化反馈**: 命令执行结果直接在咖啡馆场景中体现
- 🎨 **复古像素风格**: 温馨的咖啡馆主题界面设计
- 📈 **渐进式难度**: 从基础命令到高级功能，循序渐进
- 🏆 **成就系统**: 通过成就激励持续学习

## 🛠️ 技术架构

### 后端技术栈
- **Web框架**: Flask 2.3.3
- **会话管理**: Flask-Session
- **模板引擎**: Jinja2
- **Python版本**: 3.8+

### 前端技术栈
- **原生JavaScript**: 无框架依赖，代码简洁易读
- **CSS3**: 像素风格设计，响应式布局
- **HTML5**: 语义化标签，良好的可访问性

### 核心模块

```
game_modules/
├── command_parser.py    # 命令解析器
├── task_system.py      # 任务管理系统
├── game_manager.py     # 游戏状态管理器
└── visual_effects.py   # 视觉效果处理
```

## 🚀 快速开始

### 环境要求

- Python 3.8 或更高版本
- 现代浏览器（Chrome、Firefox、Safari、Edge）

### 安装步骤

1. **克隆项目**
   ```bash
   git clone <repository-url>
   cd command-cafe
   ```

2. **安装依赖**
   ```bash
   pip install -r requirements.txt
   ```

3. **启动游戏**
   ```bash
   python run.py
   ```

4. **访问游戏**
   打开浏览器访问: http://localhost:5000

## 📚 游戏玩法

### 基本操作

- **终端输入**: 在右侧终端模拟器中输入Linux命令
- **命令执行**: 按Enter键或点击执行按钮执行命令
- **自动补全**: 使用Tab键自动补全命令
- **历史浏览**: 使用↑↓方向键浏览命令历史

### 学习路径

#### 第一阶段：基础命令 (Level 1-2)
- `pwd` - 显示当前目录
- `ls` - 列出目录内容
- `cd` - 切换目录

#### 第二阶段：文件操作 (Level 3-4)
- `mkdir` - 创建目录
- `touch` - 创建文件
- `cat` - 查看文件内容

#### 第三阶段：高级功能 (Level 5+)
- `find` - 查找文件
- `useradd` - 创建用户
- `ps` - 查看进程
- `kill` - 终止进程

### 任务系统

每完成一个任务，玩家将：
- 获得金币奖励
- 解锁新的咖啡馆区域
- 获得经验值提升等级
- 解锁新的命令

#### 示例任务

1. **开业准备**
   - 创建咖啡馆目录结构
   - 使用 `mkdir -p Cafe/{Drinks,Records,Staff}`

2. **员工管理**
   - 雇佣咖啡师
   - 使用 `useradd barista_lee`

3. **菜单制作**
   - 创建菜单文件
   - 使用 `touch menu.txt` 和 `cat menu.txt`

## 🎨 界面设计

### 布局结构

```
+----------------------+-------------------+
|                      |                   |
|   咖啡馆可视化场景     |   终端模拟器       |
|   (左侧60%宽度)      |   (右侧40%宽度)    |
|                      |                   |
+----------------------+-------------------+
|       任务面板        |     帮助面板       |
|   (标签页切换)        |   (命令手册)       |
+----------------------+-------------------+
```

### 视觉特色

- **色彩系统**: 温暖的咖啡色调（#4A2E20, #855A40, #D6BCA9）
- **像素字体**: Press Start 2P，营造复古游戏氛围
- **动画效果**: 流畅的CSS动画和粒子效果
- **响应式设计**: 支持桌面和平板设备

## 📖 API文档

### RESTful端点

#### 游戏状态管理
- `GET /api/game/state` - 获取当前游戏状态
- `POST /api/command/execute` - 执行命令
- `POST /api/reset_game` - 重置游戏

#### 任务系统
- `GET /api/tasks/current` - 获取当前任务
- `GET /api/tasks/all` - 获取所有任务

#### 帮助系统
- `GET /api/commands/help/<command>` - 获取命令帮助
- `GET /api/commands/suggest` - 获取命令建议

#### 成就系统
- `GET /api/achievements/check` - 检查成就
- `GET /api/leaderboard` - 获取排行榜

### 请求/响应示例

#### 执行命令
```json
POST /api/command/execute
{
  "command": "mkdir -p Cafe/Drinks"
}

Response:
{
  "success": true,
  "output": "目录 \"Cafe/Drinks\" 创建成功",
  "task_completed": false,
  "game_state": { ... }
}
```

## 🔧 开发指南

### 项目结构

```
command-cafe/
├── app.py                 # Flask主应用
├── run.py                 # 启动脚本
├── requirements.txt       # 依赖列表
├── README.md             # 项目文档
├── game_modules/         # 游戏核心模块
│   ├── command_parser.py
│   ├── task_system.py
│   ├── game_manager.py
│   └── visual_effects.py
├── templates/            # Jinja2模板
│   └── index.html
├── static/              # 静态资源
│   ├── css/
│   │   └── main.css
│   └── js/
│       ├── game.js
│       ├── terminal.js
│       └── visualEffects.js
└── saves/               # 游戏存档目录
```

### 扩展开发

#### 添加新命令

1. 在 `command_parser.py` 中添加命令解析规则
2. 在 `app.py` 中添加命令执行逻辑
3. 在 `task_system.py` 中添加相关任务
4. 更新前端帮助文档

#### 添加新任务

在 `task_system.py` 的 `tasks` 字典中添加新任务：

```python
tasks[6] = {
    'id': 6,
    'title': '新任务标题',
    'description': '任务描述',
    'hint': '任务提示',
    'required_commands': ['command1', 'command2'],
    'success_conditions': [lambda cmd: check_condition(cmd)],
    'reward_money': 100,
    'reward_xp': 50,
    'unlock_message': '解锁消息',
    'difficulty': 'intermediate',
    'estimated_time': 5
}
```

#### 自定义视觉效果

在 `visual_effects.py` 中添加新的动画效果：

```javascript
showCustomEffect(element) {
    element.classList.add('custom-animation');
    setTimeout(() => {
        element.classList.remove('custom-animation');
    }, 2000);
}
```

## 🐛 故障排除

### 常见问题

**Q: 服务器启动失败**
A: 检查Python版本和依赖安装
```bash
python --version
pip install -r requirements.txt
```

**Q: 页面无法加载**
A: 检查浏览器兼容性和网络连接
- 推荐使用现代浏览器
- 确保端口5000未被占用

**Q: 命令执行无响应**
A: 检查网络连接和后端服务状态
- 查看控制台错误信息
- 确认Flask服务器正常运行

**Q: 游戏进度丢失**
A: 游戏状态存储在Session中
- 清除浏览器缓存会重置进度
- 考虑实现持久化存储

### 调试模式

启用Flask调试模式：
```python
app.run(debug=True, host='0.0.0.0', port=5000)
```

### 日志记录

游戏会在浏览器控制台输出详细日志信息，便于调试和跟踪。

## 🤝 贡献指南

欢迎提交Issue和Pull Request来改进游戏！

### 开发规范

- 遵循PEP 8代码风格
- 添加必要的注释和文档
- 测试新功能确保兼容性
- 保持代码简洁易懂

### 贡献方向

- 添加更多Linux命令支持
- 设计新的任务和挑战
- 改进视觉效果和动画
- 优化用户体验和性能
- 翻译多语言支持

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 🙏 致谢

- **设计灵感**: 经典像素游戏和终端界面
- **教育理念**: 游戏化学习的创新实践
- **技术栈**: Flask生态系统
- **字体**: Press Start 2P by Google Fonts

## 📞 联系方式

- 开发者: MiniMax Agent
- 项目地址: [GitHub Repository]
- 问题反馈: [Issues]

---

**祝你学习愉快！☕ 在命令行咖啡馆中享受Linux学习的乐趣！**