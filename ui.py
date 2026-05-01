# -*- coding: utf-8 -*-
import pygame
import os
from config import Config

class Button:
    """按钮类"""
    
    def __init__(self, x, y, name, action=None):
        """
        初始化按钮
        
        Args:
            x: 按钮中心X坐标
            y: 按钮中心Y坐标
            name: 按钮名称（用于加载素材）
            action: 按钮点击时执行的函数
        """
        self.x = x
        self.y = y
        self.name = name
        self.action = action
        
        # 加载按钮素材
        self.normal_image = pygame.image.load(
            os.path.join(Config.ASSETS_DIR, f'{name}_normal.png')
        ).convert_alpha()
        self.hover_image = pygame.image.load(
            os.path.join(Config.ASSETS_DIR, f'{name}_hover.png')
        ).convert_alpha()
        
        # 获取按钮尺寸
        self.width = self.normal_image.get_width()
        self.height = self.normal_image.get_height()
        
        # 计算按钮矩形区域（中心对齐）
        self.rect = pygame.Rect(
            x - self.width // 2,
            y - self.height // 2,
            self.width,
            self.height
        )
        
        # 悬停状态
        self.is_hovered = False
    
    def check_hover(self, mouse_pos):
        """
        检查鼠标是否悬停在按钮上
        
        Args:
            mouse_pos: 鼠标位置 (x, y)
        
        Returns:
            bool: 是否悬停
        """
        self.is_hovered = self.rect.collidepoint(mouse_pos)
        return self.is_hovered
    
    def check_click(self, mouse_pos, mouse_clicked):
        """
        检查按钮是否被点击
        
        Args:
            mouse_pos: 鼠标位置 (x, y)
            mouse_clicked: 鼠标是否点击
        
        Returns:
            bool: 是否执行了点击动作
        """
        if mouse_clicked and self.rect.collidepoint(mouse_pos):
            if self.action:
                self.action()
            return True
        return False
    
    def draw(self, screen):
        """
        绘制按钮
        
        Args:
            screen: Pygame屏幕对象
        """
        if self.is_hovered:
            screen.blit(self.hover_image, self.rect)
        else:
            screen.blit(self.normal_image, self.rect)


class ScoreBoard:
    """分数板类"""
    
    def __init__(self):
        """初始化分数板"""
        self.score = 0
        self.high_score = self._load_high_score()
    
    def _load_high_score(self):
        """加载最高分"""
        try:
            with open('high_score.txt', 'r', encoding='utf-8') as f:
                return int(f.read())
        except:
            return 0
    
    def _save_high_score(self):
        """保存最高分"""
        try:
            with open('high_score.txt', 'w', encoding='utf-8') as f:
                f.write(str(self.high_score))
        except:
            pass
    
    def add_score(self, points):
        """
        增加分数
        
        Args:
            points: 要增加的分数
        """
        self.score += points
        if self.score > self.high_score:
            self.high_score = self.score
            self._save_high_score()
    
    def reset(self):
        """重置当前分数"""
        self.score = 0
    
    def draw(self, screen, game_mode='classic'):
        """
        绘制分数板
        
        Args:
            screen: Pygame屏幕对象
            game_mode: 游戏模式，用于显示模式信息
        """
        # 绘制当前分数
        score_text = Config.font_medium.render(f'分数: {self.score}', True, Config.WHITE)
        screen.blit(score_text, (10, 10))
        
        # 绘制最高分
        high_score_text = Config.font_small.render(f'最高分: {self.high_score}', True, Config.GRAY)
        screen.blit(high_score_text, (10, 50))
        
        # 绘制游戏模式
        mode_text = '无尽模式' if game_mode == 'endless' else '经典模式'
        mode_color = Config.ORANGE if game_mode == 'endless' else Config.GREEN
        mode_display = Config.font_small.render(f'模式: {mode_text}', True, mode_color)
        screen.blit(mode_display, (Config.SCREEN_WIDTH - mode_display.get_width() - 10, 10))


class PauseMenu:
    """暂停菜单类"""
    
    def __init__(self, resume_action, menu_action):
        """
        初始化暂停菜单
        
        Args:
            resume_action: 继续游戏的函数
            menu_action: 返回主菜单的函数
        """
        # 创建按钮
        center_x = Config.SCREEN_WIDTH // 2
        center_y = Config.SCREEN_HEIGHT // 2
        
        self.resume_button = Button(center_x, center_y - 60, 'resume', resume_action)
        self.menu_button = Button(center_x, center_y + 60, 'menu', menu_action)
        
        self.buttons = [self.resume_button, self.menu_button]
    
    def handle_events(self, mouse_pos, mouse_clicked):
        """
        处理暂停菜单的事件
        
        Args:
            mouse_pos: 鼠标位置
            mouse_clicked: 鼠标是否点击
        """
        for button in self.buttons:
            button.check_hover(mouse_pos)
            button.check_click(mouse_pos, mouse_clicked)
    
    def draw(self, screen):
        """
        绘制暂停菜单
        
        Args:
            screen: Pygame屏幕对象
        """
        # 绘制半透明遮罩
        overlay = pygame.Surface((Config.SCREEN_WIDTH, Config.SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        screen.blit(overlay, (0, 0))
        
        # 绘制暂停标题
        pause_text = Config.font_title.render('游戏暂停', True, Config.YELLOW)
        text_rect = pause_text.get_rect(center=(Config.SCREEN_WIDTH // 2, 150))
        screen.blit(pause_text, text_rect)
        
        # 绘制提示文字
        hint_text = Config.font_small.render('按 ESC 或 P 键继续游戏', True, Config.GRAY)
        hint_rect = hint_text.get_rect(center=(Config.SCREEN_WIDTH // 2, 220))
        screen.blit(hint_text, hint_rect)
        
        # 绘制按钮
        for button in self.buttons:
            button.draw(screen)


class StartMenu:
    """开始菜单类"""
    
    def __init__(self, classic_action, endless_action):
        """
        初始化开始菜单
        
        Args:
            classic_action: 经典模式函数
            endless_action: 无尽模式函数
        """
        # 创建按钮
        center_x = Config.SCREEN_WIDTH // 2
        center_y = Config.SCREEN_HEIGHT // 2
        
        self.classic_button = Button(center_x, center_y - 40, 'start', classic_action)
        self.endless_button = Button(center_x, center_y + 40, 'endless', endless_action)
        
        self.buttons = [self.classic_button, self.endless_button]
    
    def handle_events(self, mouse_pos, mouse_clicked):
        """
        处理开始菜单的事件
        
        Args:
            mouse_pos: 鼠标位置
            mouse_clicked: 鼠标是否点击
        """
        for button in self.buttons:
            button.check_hover(mouse_pos)
            button.check_click(mouse_pos, mouse_clicked)
    
    def draw(self, screen):
        """
        绘制开始菜单
        
        Args:
            screen: Pygame屏幕对象
        """
        # 绘制背景
        overlay = pygame.image.load(
            os.path.join(Config.ASSETS_DIR, 'start_overlay.png')
        ).convert()
        screen.blit(overlay, (0, 0))
        
        # 绘制游戏标题
        title_text = Config.font_title.render('贪吃蛇', True, Config.GREEN)
        title_rect = title_text.get_rect(center=(Config.SCREEN_WIDTH // 2, 120))
        screen.blit(title_text, title_rect)
        
        # 绘制副标题
        subtitle_text = Config.font_medium.render('经典 & 无尽模式', True, Config.YELLOW)
        subtitle_rect = subtitle_text.get_rect(center=(Config.SCREEN_WIDTH // 2, 200))
        screen.blit(subtitle_text, subtitle_rect)
        
        # 绘制操作说明
        instructions = [
            '操作说明:',
            '方向键 / WASD - 移动',
            'ESC / P - 暂停游戏',
            '',
            '经典模式: 撞墙或自噬则游戏结束',
            '无尽模式: 穿墙不死亡，分数无限累计'
        ]
        
        y_offset = 320
        for i, instruction in enumerate(instructions):
            color = Config.WHITE if i == 0 else Config.GRAY
            text = Config.font_small.render(instruction, True, color)
            text_rect = text.get_rect(center=(Config.SCREEN_WIDTH // 2, y_offset + i * 30))
            screen.blit(text, text_rect)
        
        # 绘制按钮
        for button in self.buttons:
            button.draw(screen)


class GameOverScreen:
    """游戏结束界面类"""
    
    def __init__(self, restart_action, menu_action):
        """
        初始化游戏结束界面
        
        Args:
            restart_action: 重新开始的函数
            menu_action: 返回主菜单的函数
        """
        # 创建按钮
        center_x = Config.SCREEN_WIDTH // 2
        center_y = Config.SCREEN_HEIGHT // 2
        
        self.restart_button = Button(center_x, center_y + 20, 'restart', restart_action)
        self.menu_button = Button(center_x, center_y + 100, 'menu', menu_action)
        
        self.buttons = [self.restart_button, self.menu_button]
    
    def handle_events(self, mouse_pos, mouse_clicked):
        """
        处理游戏结束界面的事件
        
        Args:
            mouse_pos: 鼠标位置
            mouse_clicked: 鼠标是否点击
        """
        for button in self.buttons:
            button.check_hover(mouse_pos)
            button.check_click(mouse_pos, mouse_clicked)
    
    def draw(self, screen, score, high_score):
        """
        绘制游戏结束界面
        
        Args:
            screen: Pygame屏幕对象
            score: 当前分数
            high_score: 最高分
        """
        # 绘制半透明遮罩
        overlay = pygame.image.load(
            os.path.join(Config.ASSETS_DIR, 'game_over_overlay.png')
        ).convert_alpha()
        screen.blit(overlay, (0, 0))
        
        # 绘制游戏结束标题
        game_over_text = Config.font_title.render('游戏结束', True, Config.RED)
        text_rect = game_over_text.get_rect(center=(Config.SCREEN_WIDTH // 2, 150))
        screen.blit(game_over_text, text_rect)
        
        # 绘制分数
        score_text = Config.font_large.render(f'最终分数: {score}', True, Config.WHITE)
        score_rect = score_text.get_rect(center=(Config.SCREEN_WIDTH // 2, 250))
        screen.blit(score_text, score_rect)
        
        # 绘制最高分（如果破纪录）
        if score >= high_score and score > 0:
            high_score_text = Config.font_medium.render('恭喜！新纪录！', True, Config.YELLOW)
        else:
            high_score_text = Config.font_medium.render(f'最高分: {high_score}', True, Config.GRAY)
        
        high_score_rect = high_score_text.get_rect(center=(Config.SCREEN_WIDTH // 2, 310))
        screen.blit(high_score_text, high_score_rect)
        
        # 绘制按钮
        for button in self.buttons:
            button.draw(screen)