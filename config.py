# -*- coding: utf-8 -*-
import pygame
import os
import sys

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
    
    # 新的配色方案（更美观）
    BG_DARK = (15, 15, 35)
    BG_GRID = (25, 25, 55)
    SNAKE_HEAD = (0, 230, 120)
    SNAKE_BODY = (0, 180, 90)
    SNAKE_GLOW = (100, 255, 150)
    FOOD_RED = (255, 60, 60)
    FOOD_GLOW = (255, 120, 120)
    BTN_GREEN = (0, 200, 100)
    BTN_GREEN_HOVER = (0, 255, 120)
    BTN_ORANGE = (255, 140, 0)
    BTN_ORANGE_HOVER = (255, 180, 50)
    BTN_BLUE = (0, 150, 255)
    BTN_BLUE_HOVER = (50, 180, 255)
    BTN_GRAY = (100, 100, 120)
    BTN_GRAY_HOVER = (140, 140, 160)
    
    # 蛇的颜色
    SNAKE_HEAD_COLOR = (0, 200, 0)
    SNAKE_BODY_COLOR = (0, 150, 0)
    
    # 食物颜色
    FOOD_COLOR = (255, 50, 50)
    FOOD_OUTLINE = (200, 0, 0)
    
    # 游戏速度配置（降低速度）
    INITIAL_SPEED = 5
    SPEED_INCREMENT = 1
    MAX_SPEED = 12
    SPEED_INCREASE_INTERVAL = 8  # 每吃多少个食物加速一次
    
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
    def find_chinese_font(cls):
        """查找系统中的中文字体"""
        # Windows 系统常见中文字体名称
        windows_fonts = [
            'simhei',       # 黑体
            'msyh',         # 微软雅黑
            'simsun',       # 宋体
            'simkai',       # 楷体
            'simli',        # 隶书
            'STXingkai',    # 华文行楷
            'STSong',       # 华文宋体
            'microsoftyahei', # 微软雅黑（完整名称）
        ]
        
        # 尝试查找字体文件
        font_paths = [
            'C:\\Windows\\Fonts\\simhei.ttf',
            'C:\\Windows\\Fonts\\msyh.ttc',
            'C:\\Windows\\Fonts\\simsun.ttc',
            'C:\\Windows\\Fonts\\simkai.ttf',
            'C:\\Windows\\Fonts\\STXINGKA.TTF',
        ]
        
        # 首先尝试直接使用字体文件
        for font_path in font_paths:
            if os.path.exists(font_path):
                try:
                    # 测试字体是否能正常加载
                    test_font = pygame.font.Font(font_path, 24)
                    test_surface = test_font.render("测试中文", True, cls.WHITE)
                    return font_path
                except:
                    continue
        
        # 然后尝试使用字体名称
        for font_name in windows_fonts:
            try:
                # 使用 match_font 查找字体路径
                font_path = pygame.font.match_font(font_name)
                if font_path:
                    test_font = pygame.font.Font(font_path, 24)
                    test_surface = test_font.render("测试中文", True, cls.WHITE)
                    return font_path
            except:
                continue
        
        # 最后尝试 SysFont
        for font_name in windows_fonts:
            try:
                test_font = pygame.font.SysFont(font_name, 24)
                if test_font:
                    # 检查字体是否真的支持中文（通过比较渲染结果）
                    test1 = test_font.render("测试", True, cls.WHITE)
                    test2 = test_font.render("AB", True, cls.WHITE)
                    # 如果两个渲染结果宽度相同，可能不支持中文
                    if test1.get_width() != test2.get_width():
                        return font_name
            except:
                continue
        
        return None
    
    @classmethod
    def init_fonts(cls):
        """初始化字体"""
        # 查找中文字体
        font_source = cls.find_chinese_font()
        
        if font_source:
            try:
                if os.path.isfile(font_source):
                    # 使用字体文件路径
                    cls.font_small = pygame.font.Font(font_source, cls.FONT_SMALL)
                    cls.font_medium = pygame.font.Font(font_source, cls.FONT_MEDIUM)
                    cls.font_large = pygame.font.Font(font_source, cls.FONT_LARGE)
                    cls.font_title = pygame.font.Font(font_source, cls.FONT_TITLE)
                else:
                    # 使用字体名称
                    cls.font_small = pygame.font.SysFont(font_source, cls.FONT_SMALL)
                    cls.font_medium = pygame.font.SysFont(font_source, cls.FONT_MEDIUM)
                    cls.font_large = pygame.font.SysFont(font_source, cls.FONT_LARGE)
                    cls.font_title = pygame.font.SysFont(font_source, cls.FONT_TITLE)
                print(f"成功加载中文字体: {font_source}")
            except Exception as e:
                print(f"加载字体失败: {e}")
                font_source = None
        
        # 如果没有找到中文字体，使用默认字体（英文）
        if not font_source:
            print("警告: 未找到中文字体，将使用默认字体")
            cls.font_small = pygame.font.Font(None, cls.FONT_SMALL)
            cls.font_medium = pygame.font.Font(None, cls.FONT_MEDIUM)
            cls.font_large = pygame.font.Font(None, cls.FONT_LARGE)
            cls.font_title = pygame.font.Font(None, cls.FONT_TITLE)
    
    @classmethod
    def get_font_path(cls):
        """获取中文字体路径，用于素材生成"""
        return cls.find_chinese_font()