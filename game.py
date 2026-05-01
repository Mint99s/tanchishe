# -*- coding: utf-8 -*-
import pygame
import os
from config import Config
from snake import Snake
from food import Food
from ui import StartMenu, PauseMenu, GameOverScreen, ScoreBoard

class GameState:
    """游戏状态枚举"""
    START_MENU = 'start_menu'
    PLAYING = 'playing'
    PAUSED = 'paused'
    GAME_OVER = 'game_over'

class Game:
    """游戏主类"""
    
    def __init__(self):
        """初始化游戏"""
        # 设置窗口标题
        pygame.display.set_caption('贪吃蛇 - 经典 & 无尽模式')
        
        # 创建游戏窗口
        self.screen = pygame.display.set_mode(
            (Config.SCREEN_WIDTH, Config.SCREEN_HEIGHT)
        )
        
        # 加载背景图
        self.background = pygame.image.load(
            os.path.join(Config.ASSETS_DIR, 'background.png')
        ).convert()
        
        # 初始化游戏状态
        self.state = GameState.START_MENU
        self.game_mode = 'classic'  # 'classic' 或 'endless'
        
        # 初始化游戏对象（稍后在start_game中创建）
        self.snake = None
        self.food = None
        self.score_board = None
        self.start_menu = None
        self.pause_menu = None
        self.game_over_screen = None
        
        # 游戏速度
        self.current_speed = Config.INITIAL_SPEED
        self.speed_counter = 0  # 用于控制速度变化
        
        # 时钟和事件
        self.clock = pygame.time.Clock()
        self.move_timer = 0
        
        # 创建UI菜单
        self._create_menus()
        
        # 分数板（全局使用）
        self.score_board = ScoreBoard()
    
    def _create_menus(self):
        """创建所有UI菜单"""
        # 开始菜单
        self.start_menu = StartMenu(
            classic_action=lambda: self._start_game('classic'),
            endless_action=lambda: self._start_game('endless')
        )
        
        # 暂停菜单
        self.pause_menu = PauseMenu(
            resume_action=self._resume_game,
            menu_action=self._return_to_menu
        )
        
        # 游戏结束界面
        self.game_over_screen = GameOverScreen(
            restart_action=self._restart_game,
            menu_action=self._return_to_menu
        )
    
    def _start_game(self, mode):
        """
        开始新游戏
        
        Args:
            mode: 游戏模式，'classic' 或 'endless'
        """
        self.game_mode = mode
        self.state = GameState.PLAYING
        
        # 创建新的游戏对象
        self.snake = Snake(game_mode=mode)
        self.food = Food()
        
        # 重置分数
        self.score_board.reset()
        
        # 重置速度
        self.current_speed = Config.INITIAL_SPEED
        self.speed_counter = 0
        
        # 生成第一个食物
        self.food.spawn(self.snake.get_body_positions())
    
    def _resume_game(self):
        """继续游戏"""
        self.state = GameState.PLAYING
    
    def _return_to_menu(self):
        """返回主菜单"""
        self.state = GameState.START_MENU
    
    def _restart_game(self):
        """重新开始游戏"""
        self._start_game(self.game_mode)
    
    def _toggle_pause(self):
        """切换暂停状态"""
        if self.state == GameState.PLAYING:
            self.state = GameState.PAUSED
        elif self.state == GameState.PAUSED:
            self.state = GameState.PLAYING
    
    def _handle_input(self):
        """处理输入事件"""
        # 获取鼠标状态
        mouse_pos = pygame.mouse.get_pos()
        mouse_clicked = False
        
        # 处理事件
        for event in pygame.event.get():
            # 退出事件
            if event.type == pygame.QUIT:
                pygame.event.post(pygame.event.Event(pygame.QUIT))
                return False
            
            # 鼠标点击事件
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # 左键
                    mouse_clicked = True
            
            # 键盘事件
            if event.type == pygame.KEYDOWN:
                # 暂停/继续
                if event.key == pygame.K_ESCAPE or event.key == pygame.K_p:
                    if self.state in (GameState.PLAYING, GameState.PAUSED):
                        self._toggle_pause()
                
                # 游戏中的移动控制
                if self.state == GameState.PLAYING and self.snake:
                    if event.key == pygame.K_UP or event.key == pygame.K_w:
                        self.snake.set_direction(0, -1)
                    elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
                        self.snake.set_direction(0, 1)
                    elif event.key == pygame.K_LEFT or event.key == pygame.K_a:
                        self.snake.set_direction(-1, 0)
                    elif event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                        self.snake.set_direction(1, 0)
        
        # 处理菜单交互
        if self.state == GameState.START_MENU:
            self.start_menu.handle_events(mouse_pos, mouse_clicked)
        elif self.state == GameState.PAUSED:
            self.pause_menu.handle_events(mouse_pos, mouse_clicked)
        elif self.state == GameState.GAME_OVER:
            self.game_over_screen.handle_events(mouse_pos, mouse_clicked)
        
        return True
    
    def _update(self, delta_time):
        """
        更新游戏逻辑
        
        Args:
            delta_time: 帧间隔时间（毫秒）
        """
        if self.state != GameState.PLAYING:
            return
        
        # 累计时间，控制移动速度
        self.move_timer += delta_time
        move_interval = 1000 // self.current_speed  # 每帧毫秒数
        
        # 达到移动间隔时移动蛇
        if self.move_timer >= move_interval:
            self.move_timer = 0
            
            # 移动蛇
            self.snake.move()
            
            # 检查是否吃到食物
            if self.food.check_collision(self.snake.get_head_position()):
                # 蛇生长
                self.snake.grow()
                
                # 增加分数
                self.score_board.add_score(Config.POINTS_PER_FOOD)
                
                # 生成新食物
                self.food.spawn(self.snake.get_body_positions())
                
                # 速度变化机制：每吃一定数量食物后加速
                self.speed_counter += 1
                if self.speed_counter >= Config.SPEED_INCREASE_INTERVAL and self.current_speed < Config.MAX_SPEED:
                    self.current_speed += Config.SPEED_INCREMENT
                    self.speed_counter = 0
            
            # 检查碰撞（经典模式）
            if self.snake.check_collision():
                self.state = GameState.GAME_OVER
    
    def _render(self):
        """渲染游戏画面"""
        # 绘制背景
        self.screen.blit(self.background, (0, 0))
        
        # 根据游戏状态渲染不同内容
        if self.state == GameState.START_MENU:
            self.start_menu.draw(self.screen)
        
        elif self.state in (GameState.PLAYING, GameState.PAUSED, GameState.GAME_OVER):
            # 绘制游戏元素
            if self.food:
                self.food.draw(self.screen)
            if self.snake:
                self.snake.draw(self.screen)
            
            # 绘制分数板
            if self.score_board:
                self.score_board.draw(self.screen, self.game_mode)
            
            # 绘制速度指示
            if self.state == GameState.PLAYING:
                speed_text = Config.font_small.render(
                    f'速度: {self.current_speed}', True, Config.YELLOW
                )
                self.screen.blit(
                    speed_text, 
                    (Config.SCREEN_WIDTH - speed_text.get_width() - 10, 50)
                )
            
            # 绘制暂停菜单
            if self.state == GameState.PAUSED:
                self.pause_menu.draw(self.screen)
            
            # 绘制游戏结束界面
            if self.state == GameState.GAME_OVER:
                self.game_over_screen.draw(
                    self.screen, 
                    self.score_board.score, 
                    self.score_board.high_score
                )
        
        # 更新显示
        pygame.display.flip()
    
    def run(self):
        """游戏主循环"""
        running = True
        
        while running:
            # 计算帧间隔时间
            delta_time = self.clock.tick(Config.FPS)
            
            # 处理输入
            running = self._handle_input()
            
            # 更新游戏逻辑
            self._update(delta_time)
            
            # 渲染画面
            self._render()
        
        # 清理
        pygame.quit()