# -*- coding: utf-8 -*-
import pygame
import os

class Config:
    # 游戏窗口配置
    SCREEN_WIDTH = 800
    SCREEN_HEIGHT = 600
    FPS = 60
    
    # 网格配置
    GRID_SIZE = 20
    GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
    GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE
    
    # 颜色配置
    WHITE = (255, 255, 255)
    BLACK = (0, 0, 0)
    RED = (255, 0, 0)
    GREEN = (0, 255, 0)
    BLUE = (0, 0, 255)
    YELLOW = (255, 255, 0)
    ORANGE = (255, 165, 0)
    PURPLE = (128, 0, 128)
    GRAY = (128, 128, 128)
    DARK_GRAY = (64, 64, 64)
    LIGHT_GRAY = (192, 192, 192)
    
    # 蛇的颜色
    SNAKE_HEAD_COLOR = (0, 200, 0)
    SNAKE_BODY_COLOR = (0, 150, 0)
    
    # 食物颜色
    FOOD_COLOR = (255, 50, 50)
    FOOD_OUTLINE = (200, 0, 0)
    
    # 游戏速度配置
    INITIAL_SPEED = 10
    SPEED_INCREMENT = 1
    MAX_SPEED = 30
    
    # 分数配置
    POINTS_PER_FOOD = 10
    
    # 字体大小
    FONT_SMALL = 24
    FONT_MEDIUM = 36
    FONT_LARGE = 48
    FONT_TITLE = 72
    
    # 素材目录
    ASSETS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets')
    
    # 字体对象（将在初始化时设置）
    font_small = None
    font_medium = None
    font_large = None
    font_title = None
    
    @classmethod
    def init_fonts(cls):
        """初始化字体"""
        # 尝试使用系统中文字体
        font_names = ['simhei', 'msyh', 'simsun', 'arial', None]
        
        for font_name in font_names:
            try:
                cls.font_small = pygame.font.SysFont(font_name, cls.FONT_SMALL)
                cls.font_medium = pygame.font.SysFont(font_name, cls.FONT_MEDIUM)
                cls.font_large = pygame.font.SysFont(font_name, cls.FONT_LARGE)
                cls.font_title = pygame.font.SysFont(font_name, cls.FONT_TITLE)
                # 测试字体是否能渲染中文
                test_text = cls.font_small.render("测试", True, cls.WHITE)
                break
            except:
                continue
        
        # 如果所有字体都失败，使用默认字体
        if cls.font_small is None:
            cls.font_small = pygame.font.Font(None, cls.FONT_SMALL)
            cls.font_medium = pygame.font.Font(None, cls.FONT_MEDIUM)
            cls.font_large = pygame.font.Font(None, cls.FONT_LARGE)
            cls.font_title = pygame.font.Font(None, cls.FONT_TITLE)