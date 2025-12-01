/**
 * 视觉效果模块
 * 处理动画、特效、粒子系统等视觉反馈
 */

class VisualEffects {
    constructor() {
        this.effects = new Map();
        this.particleSystems = new Map();
        this.activeAnimations = new Set();
        
        this.setupStyles();
    }
    
    setupStyles() {
        // 添加动态样式
        const style = document.createElement('style');
        style.textContent = `
            /* 终端效果 */
            .terminal-container.success-effect {
                animation: successGlow 1s ease-out;
            }
            
            .terminal-container.error-effect {
                animation: errorShake 0.5s ease-in-out;
            }
            
            /* 动画关键帧 */
            @keyframes successGlow {
                0% { box-shadow: 0 0 0 rgba(120, 168, 126, 0); }
                50% { box-shadow: 0 0 20px rgba(120, 168, 126, 0.8); }
                100% { box-shadow: 0 0 0 rgba(120, 168, 126, 0); }
            }
            
            @keyframes errorShake {
                0%, 100% { transform: translateX(0); }
                25% { transform: translateX(-5px); }
                75% { transform: translateX(5px); }
            }
            
            /* 任务完成效果 */
            .task-completion-effect {
                animation: taskComplete 3s ease-out;
            }
            
            @keyframes taskComplete {
                0% { transform: scale(1); filter: brightness(1); }
                25% { transform: scale(1.02); filter: brightness(1.1); }
                50% { transform: scale(1.01); filter: brightness(1.05); }
                100% { transform: scale(1); filter: brightness(1); }
            }
            
            /* 咖啡馆区域解锁效果 */
            .cafe-area.unlock-animation {
                animation: areaUnlock 2s ease-out;
            }
            
            @keyframes areaUnlock {
                0% { 
                    transform: scale(0.8) rotate(-5deg);
                    opacity: 0.5;
                    filter: grayscale(100%);
                }
                50% { 
                    transform: scale(1.1) rotate(2deg);
                    opacity: 1;
                    filter: grayscale(0%);
                }
                100% { 
                    transform: scale(1) rotate(0deg);
                    opacity: 1;
                    filter: grayscale(0%);
                }
            }
            
            /* 粒子系统样式 */
            .particle-container {
                position: absolute;
                top: 0;
                left: 0;
                width: 100%;
                height: 100%;
                pointer-events: none;
                overflow: hidden;
                z-index: 100;
            }
            
            .particle {
                position: absolute;
                pointer-events: none;
                font-size: 14px;
                animation: particleFloat 2s ease-out forwards;
            }
            
            @keyframes particleFloat {
                0% {
                    opacity: 1;
                    transform: translateY(0) scale(1) rotate(0deg);
                }
                100% {
                    opacity: 0;
                    transform: translateY(-100px) scale(0.5) rotate(360deg);
                }
            }
            
            /* 金币效果 */
            .coin-particle {
                color: #FFD700;
                text-shadow: 0 0 5px rgba(255, 215, 0, 0.8);
                animation: coinFloat 3s ease-out forwards;
            }
            
            @keyframes coinFloat {
                0% {
                    opacity: 1;
                    transform: translateY(0) scale(1);
                }
                50% {
                    transform: translateY(-50px) scale(1.2);
                }
                100% {
                    opacity: 0;
                    transform: translateY(-100px) scale(0.8);
                }
            }
            
            /* 经验值效果 */
            .xp-particle {
                color: #4A90E2;
                text-shadow: 0 0 5px rgba(74, 144, 226, 0.8);
                animation: xpFloat 2.5s ease-out forwards;
            }
            
            @keyframes xpFloat {
                0% {
                    opacity: 1;
                    transform: translateY(0) scale(1);
                }
                70% {
                    opacity: 1;
                    transform: translateY(-80px) scale(1.1);
                }
                100% {
                    opacity: 0;
                    transform: translateY(-120px) scale(0.9);
                }
            }
            
            /* 咖啡蒸汽效果 */
            .steam-particle {
                color: #D2B48C;
                opacity: 0.7;
                animation: steamRise 4s ease-out forwards;
            }
            
            @keyframes steamRise {
                0% {
                    opacity: 0.7;
                    transform: translateY(0) scale(0.8);
                }
                50% {
                    opacity: 0.5;
                    transform: translateY(-30px) scale(1);
                }
                100% {
                    opacity: 0;
                    transform: translateY(-60px) scale(1.2);
                }
            }
            
            /* 搜索光束效果 */
            .search-beam {
                position: absolute;
                height: 2px;
                background: linear-gradient(90deg, transparent, #00BFFF, transparent);
                animation: searchSweep 2s ease-in-out;
            }
            
            @keyframes searchSweep {
                0% { width: 0; left: 0; }
                50% { width: 100%; left: 0; }
                100% { width: 0; left: 100%; }
            }
            
            /* 命令建议样式 */
            .terminal-suggestions {
                background-color: var(--neutral-900);
                border: 2px solid var(--primary-500);
                border-top: none;
                max-height: 120px;
                overflow-y: auto;
                position: absolute;
                bottom: 100%;
                left: 64px;
                right: 16px;
                z-index: 1000;
            }
            
            .suggestion-item {
                padding: 8px 12px;
                cursor: pointer;
                font-family: var(--font-pixel);
                font-size: 12px;
                color: var(--output);
                border-bottom: 1px solid var(--neutral-700);
            }
            
            .suggestion-item:hover,
            .suggestion-item.active {
                background-color: var(--primary-500);
                color: var(--neutral-100);
            }
            
            .suggestion-item:last-child {
                border-bottom: none;
            }
            
            /* 加载动画 */
            .loading-spinner {
                display: inline-block;
                width: 20px;
                height: 20px;
                border: 2px solid var(--neutral-700);
                border-radius: 50%;
                border-top-color: var(--success);
                animation: spin 1s ease-in-out infinite;
            }
            
            @keyframes spin {
                to { transform: rotate(360deg); }
            }
            
            /* 成功脉冲效果 */
            .success-pulse {
                animation: successPulse 0.6s ease-out;
            }
            
            @keyframes successPulse {
                0% { transform: scale(1); }
                50% { transform: scale(1.05); }
                100% { transform: scale(1); }
            }
            
            /* 错误闪烁效果 */
            .error-flash {
                animation: errorFlash 0.3s ease-out;
            }
            
            @keyframes errorFlash {
                0% { background-color: transparent; }
                50% { background-color: rgba(199, 84, 80, 0.3); }
                100% { background-color: transparent; }
            }
            
            /* 升级光芒效果 */
            .level-up-glow {
                animation: levelUpGlow 2s ease-out;
            }
            
            @keyframes levelUpGlow {
                0% { 
                    box-shadow: 0 0 0 rgba(255, 215, 0, 0);
                    transform: scale(1);
                }
                50% { 
                    box-shadow: 0 0 30px rgba(255, 215, 0, 0.8);
                    transform: scale(1.02);
                }
                100% { 
                    box-shadow: 0 0 0 rgba(255, 215, 0, 0);
                    transform: scale(1);
                }
            }
        `;
        document.head.appendChild(style);
    }
    
    // ===== 基础特效方法 =====
    showSuccessEffect(element) {
        element.classList.add('success-pulse');
        setTimeout(() => {
            element.classList.remove('success-pulse');
        }, 600);
    }
    
    showErrorEffect(element) {
        element.classList.add('error-flash');
        setTimeout(() => {
            element.classList.remove('error-flash');
        }, 300);
    }
    
    showLevelUpEffect(element) {
        element.classList.add('level-up-glow');
        setTimeout(() => {
            element.classList.remove('level-up-glow');
        }, 2000);
    }
    
    // ===== 粒子系统 =====
    createParticleSystem(type, container, options = {}) {
        const defaultOptions = {
            count: 10,
            duration: 2000,
            spread: 100,
            velocity: { min: 50, max: 150 }
        };
        
        const config = { ...defaultOptions, ...options };
        
        switch (type) {
            case 'success':
                this.createSuccessParticles(container, config);
                break;
            case 'coin':
                this.createCoinParticles(container, config);
                break;
            case 'xp':
                this.createXPParticles(container, config);
                break;
            case 'steam':
                this.createSteamParticles(container, config);
                break;
            case 'search':
                this.createSearchBeam(container, config);
                break;
        }
    }
    
    createSuccessParticles(container, options) {
        const symbols = ['✨', '⭐', '💫', '🌟'];
        
        for (let i = 0; i < options.count; i++) {
            setTimeout(() => {
                this.createParticle(container, symbols[Math.floor(Math.random() * symbols.length)], {
                    ...options,
                    className: 'particle success-particle'
                });
            }, i * 100);
        }
    }
    
    createCoinParticles(container, options) {
        for (let i = 0; i < options.count; i++) {
            setTimeout(() => {
                this.createParticle(container, '🪙', {
                    ...options,
                    className: 'particle coin-particle'
                });
            }, i * 150);
        }
    }
    
    createXPParticles(container, options) {
        const xpSymbols = ['XP', '⭐', '💎'];
        
        for (let i = 0; i < options.count; i++) {
            setTimeout(() => {
                this.createParticle(container, xpSymbols[Math.floor(Math.random() * xpSymbols.length)], {
                    ...options,
                    className: 'particle xp-particle'
                });
            }, i * 200);
        }
    }
    
    createSteamParticles(container, options) {
        for (let i = 0; i < options.count; i++) {
            setTimeout(() => {
                this.createParticle(container, '☁️', {
                    ...options,
                    className: 'particle steam-particle',
                    duration: 4000,
                    velocity: { min: 20, max: 40 }
                });
            }, i * 300);
        }
    }
    
    createSearchBeam(container, options) {
        const beam = document.createElement('div');
        beam.className = 'search-beam';
        beam.style.top = Math.random() * container.clientHeight + 'px';
        
        container.appendChild(beam);
        
        setTimeout(() => {
            beam.remove();
        }, options.duration);
    }
    
    createParticle(container, symbol, options) {
        const particle = document.createElement('div');
        particle.className = options.className || 'particle';
        particle.textContent = symbol;
        
        // 随机位置
        const x = Math.random() * container.clientWidth;
        const y = container.clientHeight;
        
        particle.style.left = x + 'px';
        particle.style.top = y + 'px';
        
        container.appendChild(particle);
        
        // 动画结束自动移除
        setTimeout(() => {
            if (particle.parentNode) {
                particle.remove();
            }
        }, options.duration);
        
        return particle;
    }
    
    // ===== 咖啡馆区域效果 =====
    showAreaUnlockEffect(areaElement) {
        areaElement.classList.add('unlock-animation');
        
        // 创建粒子效果
        this.createParticleSystem('success', areaElement, {
            count: 15,
            duration: 2000
        });
        
        setTimeout(() => {
            areaElement.classList.remove('unlock-animation');
        }, 2000);
    }
    
    // ===== 命令执行效果 =====
    showCommandEffect(commandType, container) {
        const effectConfigs = {
            'mkdir': () => this.createParticleSystem('success', container, { count: 10 }),
            'touch': () => this.createParticleSystem('xp', container, { count: 5 }),
            'cat': () => this.createParticleSystem('steam', container, { count: 8 }),
            'find': () => this.createParticleSystem('search', container, { count: 3 }),
            'useradd': () => this.createParticleSystem('success', container, { count: 12 }),
            'ps': () => this.createParticleSystem('xp', container, { count: 6 }),
            'kill': () => this.createParticleSystem('success', container, { count: 8 })
        };
        
        if (effectConfigs[commandType]) {
            effectConfigs[commandType]();
        }
    }
    
    // ===== 任务完成效果 =====
    showTaskCompletionEffect() {
        const gameContainer = document.querySelector('.game-container');
        gameContainer.classList.add('task-completion-effect');
        
        // 创建金币雨效果
        setTimeout(() => {
            this.createCoinRain();
        }, 500);
        
        setTimeout(() => {
            gameContainer.classList.remove('task-completion-effect');
        }, 3000);
    }
    
    createCoinRain() {
        const gameContainer = document.querySelector('.game-container');
        const coinCount = 20;
        
        for (let i = 0; i < coinCount; i++) {
            setTimeout(() => {
                const coin = document.createElement('div');
                coin.textContent = '🪙';
                coin.style.position = 'absolute';
                coin.style.left = Math.random() * 100 + '%';
                coin.style.top = '-50px';
                coin.style.fontSize = '20px';
                coin.style.zIndex = '1000';
                coin.style.pointerEvents = 'none';
                coin.style.animation = 'coinFloat 3s ease-out forwards';
                
                gameContainer.appendChild(coin);
                
                setTimeout(() => {
                    coin.remove();
                }, 3000);
            }, i * 200);
        }
    }
    
    // ===== 成就解锁效果 =====
    showAchievementEffect() {
        // 创建庆祝粒子
        const gameContainer = document.querySelector('.game-container');
        this.createParticleSystem('success', gameContainer, {
            count: 25,
            duration: 4000
        });
        
        // 添加闪烁效果
        const achievements = document.querySelectorAll('.achievement-item.unlocked');
        achievements.forEach((achievement, index) => {
            setTimeout(() => {
                this.showSuccessEffect(achievement);
            }, index * 200);
        });
    }
    
    // ===== 等级提升效果 =====
    showLevelUpEffect() {
        const levelDisplay = document.getElementById('levelDisplay');
        if (levelDisplay) {
            this.showLevelUpEffect(levelDisplay);
            
            // 创建XP粒子
            const statsContainer = document.querySelector('.level-display');
            if (statsContainer) {
                this.createParticleSystem('xp', statsContainer, {
                    count: 15,
                    duration: 2500
                });
            }
        }
    }
    
    // ===== 加载动画 =====
    showLoadingAnimation(container, message = '加载中...') {
        const loadingDiv = document.createElement('div');
        loadingDiv.className = 'loading-animation';
        loadingDiv.innerHTML = `
            <div class="loading-spinner"></div>
            <p>${message}</p>
        `;
        
        container.appendChild(loadingDiv);
        
        return {
            remove: () => {
                loadingDiv.remove();
            },
            update: (newMessage) => {
                loadingDiv.querySelector('p').textContent = newMessage;
            }
        };
    }
    
    // ===== 进度条动画 =====
    animateProgressBar(element, targetPercentage, duration = 1000) {
        const startPercentage = 0;
        const startTime = performance.now();
        
        const animate = (currentTime) => {
            const elapsed = currentTime - startTime;
            const progress = Math.min(elapsed / duration, 1);
            
            // 使用缓动函数
            const easedProgress = this.easeOutQuart(progress);
            const currentPercentage = startPercentage + (targetPercentage - startPercentage) * easedProgress;
            
            element.style.width = currentPercentage + '%';
            
            if (progress < 1) {
                requestAnimationFrame(animate);
            }
        };
        
        requestAnimationFrame(animate);
    }
    
    // ===== 缓动函数 =====
    easeOutQuart(t) {
        return 1 - (--t) * t * t * t;
    }
    
    easeInOutCubic(t) {
        return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
    }
    
    // ===== 数字滚动动画 =====
    animateNumber(element, startValue, endValue, duration = 1000) {
        const startTime = performance.now();
        
        const animate = (currentTime) => {
            const elapsed = currentTime - startTime;
            const progress = Math.min(elapsed / duration, 1);
            
            // 使用缓动函数
            const easedProgress = this.easeOutQuart(progress);
            const currentValue = startValue + (endValue - startValue) * easedProgress;
            
            element.textContent = Math.floor(currentValue);
            
            if (progress < 1) {
                requestAnimationFrame(animate);
            } else {
                element.textContent = endValue;
            }
        };
        
        requestAnimationFrame(animate);
    }
    
    // ===== 文本打字机效果 =====
    typeWriter(element, text, speed = 50) {
        let index = 0;
        element.textContent = '';
        
        const timer = setInterval(() => {
            if (index < text.length) {
                element.textContent += text.charAt(index);
                index++;
            } else {
                clearInterval(timer);
            }
        }, speed);
        
        return timer;
    }
    
    // ===== 渐变色彩动画 =====
    animateGradient(element, colorStops, duration = 2000) {
        const startTime = performance.now();
        
        const animate = (currentTime) => {
            const elapsed = currentTime - startTime;
            const progress = Math.min(elapsed / duration, 1);
            
            const easedProgress = this.easeInOutCubic(progress);
            
            // 计算当前颜色
            const color = this.interpolateColors(colorStops, easedProgress);
            element.style.background = `linear-gradient(45deg, ${color})`;
            
            if (progress < 1) {
                requestAnimationFrame(animate);
            }
        };
        
        requestAnimationFrame(animate);
    }
    
    interpolateColors(colorStops, progress) {
        if (colorStops.length !== 2) return colorStops[0];
        
        // 简化的颜色插值（实际应用中需要更复杂的颜色处理）
        return `${colorStops[0]} 0%, ${colorStops[1]} 100%`;
    }
    
    // ===== 毛玻璃效果 =====
    createFrostedGlassEffect(element, blurAmount = '10px') {
        element.style.backdropFilter = `blur(${blurAmount})`;
        element.style.webkitBackdropFilter = `blur(${blurAmount})`;
        element.style.backgroundColor = 'rgba(255, 255, 255, 0.1)';
    }
    
    // ===== 响应式动画适配 =====
    adaptAnimationForDevice(animation, deviceType) {
        const isMobile = deviceType === 'mobile';
        const isTablet = deviceType === 'tablet';
        
        if (isMobile) {
            // 减少移动设备上的动画效果
            animation.duration *= 0.7;
            animation.intensity *= 0.5;
        } else if (isTablet) {
            // 平板设备适度减少
            animation.duration *= 0.85;
            animation.intensity *= 0.75;
        }
        
        return animation;
    }
    
    // ===== 性能优化 =====
    pauseAnimations() {
        document.body.style.animationPlayState = 'paused';
        const animatedElements = document.querySelectorAll('[style*="animation"]');
        animatedElements.forEach(el => {
            el.style.animationPlayState = 'paused';
        });
    }
    
    resumeAnimations() {
        document.body.style.animationPlayState = 'running';
        const animatedElements = document.querySelectorAll('[style*="animation"]');
        animatedElements.forEach(el => {
            el.style.animationPlayState = 'running';
        });
    }
    
    // ===== 清理方法 =====
    cleanup() {
        // 停止所有动画
        this.pauseAnimations();
        
        // 清理粒子系统
        this.particleSystems.forEach(system => {
            system.destroy();
        });
        this.particleSystems.clear();
        
        // 清理活动动画
        this.activeAnimations.clear();
    }
}

// 创建全局视觉效果实例
let visualEffects;

// 页面加载完成后初始化
document.addEventListener('DOMContentLoaded', () => {
    visualEffects = new VisualEffects();
    
    // 监听页面可见性变化，暂停/恢复动画
    document.addEventListener('visibilitychange', () => {
        if (document.hidden) {
            visualEffects.pauseAnimations();
        } else {
            visualEffects.resumeAnimations();
        }
    });
});

// 页面卸载时清理
window.addEventListener('beforeunload', () => {
    if (visualEffects) {
        visualEffects.cleanup();
    }
});

// 全局函数
function showTaskCompletionEffect() {
    if (visualEffects) {
        visualEffects.showTaskCompletionEffect();
    }
}

function showAchievementEffect() {
    if (visualEffects) {
        visualEffects.showAchievementEffect();
    }
}

function showLevelUpEffect() {
    if (visualEffects) {
        visualEffects.showLevelUpEffect();
    }
}

function createParticleSystem(type, container, options) {
    if (visualEffects) {
        visualEffects.createParticleSystem(type, container, options);
    }
}