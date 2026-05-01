# -*- coding: utf-8 -*-
import pygame
import os
from config import Config

class AssetGenerator:
    """游戏素材生成器"""
    
    @staticmethod
    def generate_all_assets():
        """生成所有游戏素材"""
        # 确保素材目录存在
        if not os.path.exists(Config.ASSETS_DIR):
            os.makedirs(Config.ASSETS_DIR)
        
        # 生成各种素材
        AssetGenerator.generate_background()
        AssetGenerator.generate_snake_head()
        AssetGenerator.generate_snake_body()
        AssetGenerator.generate_food()
        AssetGenerator.generate_buttons()
        AssetGenerator.generate_game_over_overlay()
        AssetGenerator.generate_start_overlay()
    
    @staticmethod
    def generate_background():
        """生成背景图"""
        background = pygame.Surface((Config.SCREEN_WIDTH, Config.SCREEN_HEIGHT))
        background.fill(Config.BLACK)
        
        # 绘制网格线
        for x in range(0, Config.SCREEN_WIDTH, Config.GRID_SIZE):
            pygame.draw.line(background, (10, 10, 10), (x, 0), (x, Config.SCREEN_HEIGHT))
        for y in range(0, Config.SCREEN_HEIGHT, Config.GRID_SIZE):
            pygame.draw.line(background, (10, 10, 10), (0, y), (Config.SCREEN_WIDTH, y))
        
        # 保存背景图
        pygame.image.save(background, os.path.join(Config.ASSETS_DIR, 'background.png'))
    
    @staticmethod
    def generate_snake_head():
        """生成蛇头素材"""
        size = Config.GRID_SIZE
        head = pygame.Surface((size, size), pygame.SRCALPHA)
        
        # 绘制蛇头（圆形）
        center = (size // 2, size // 2)
        radius = size // 2 - 1
        
        # 主体颜色
        pygame.draw.circle(head, Config.SNAKE_HEAD_COLOR, center, radius)
        pygame.draw.circle(head, Config.GREEN, center, radius - 2)
        
        # 眼睛
        eye_radius = 3
        eye_offset = 5
        pygame.draw.circle(head, Config.WHITE, (center[0] - eye_offset, center[1] - eye_offset), eye_radius)
        pygame.draw.circle(head, Config.WHITE, (center[0] + eye_offset, center[1] - eye_offset), eye_radius)
        pygame.draw.circle(head, Config.BLACK, (center[0] - eye_offset, center[1] - eye_offset), 1)
        pygame.draw.circle(head, Config.BLACK, (center[0] + eye_offset, center[1] - eye_offset), 1)
        
        pygame.image.save(head, os.path.join(Config.ASSETS_DIR, 'snake_head.png'))
    
    @staticmethod
    def generate_snake_body():
        """生成蛇身素材"""
        size = Config.GRID_SIZE
        body = pygame.Surface((size, size), pygame.SRCALPHA)
        
        # 绘制蛇身（圆形，比蛇头稍小）
        center = (size // 2, size // 2)
        radius = size // 2 - 2
        
        pygame.draw.circle(body, Config.SNAKE_BODY_COLOR, center, radius)
        pygame.draw.circle(body, Config.GREEN, center, radius - 2)
        
        pygame.image.save(body, os.path.join(Config.ASSETS_DIR, 'snake_body.png'))
    
    @staticmethod
    def generate_food():
        """生成食物素材"""
        size = Config.GRID_SIZE
        food = pygame.Surface((size, size), pygame.SRCALPHA)
        
        # 绘制苹果形状的食物
        center = (size // 2, size // 2)
        radius = size // 2 - 2
        
        # 主体（红色圆形）
        pygame.draw.circle(food, Config.FOOD_COLOR, center, radius)
        pygame.draw.circle(food, (255, 100, 100), center, radius - 3)
        
        # 高光
        pygame.draw.circle(food, (255, 200, 200), (center[0] - 3, center[1] - 3), 2)
        
        # 茎
        stem_rect = pygame.Rect(center[0] - 1, center[1] - radius - 3, 2, 5)
        pygame.draw.rect(food, (100, 50, 0), stem_rect)
        
        # 叶子
        pygame.draw.ellipse(food, (0, 150, 0), 
                           (center[0] + 1, center[1] - radius - 5, 6, 4))
        
        pygame.image.save(food, os.path.join(Config.ASSETS_DIR, 'food.png'))
    
    @staticmethod
    def generate_buttons():
        """生成按钮素材"""
        # 定义按钮样式
        button_styles = [
            {'name': 'start_normal', 'text': '开始游戏', 'width': 200, 'height': 50, 
             'bg_color': Config.GREEN, 'text_color': Config.WHITE, 'hover': False},
            {'name': 'start_hover', 'text': '开始游戏', 'width': 200, 'height': 50, 
             'bg_color': (0, 255, 100), 'text_color': Config.WHITE, 'hover': True},
            {'name': 'endless_normal', 'text': '无尽模式', 'width': 200, 'height': 50, 
             'bg_color': Config.ORANGE, 'text_color': Config.WHITE, 'hover': False},
            {'name': 'endless_hover', 'text': '无尽模式', 'width': 200, 'height': 50, 
             'bg_color': (255, 200, 0), 'text_color': Config.WHITE, 'hover': True},
            {'name': 'restart_normal', 'text': '重新开始', 'width': 200, 'height': 50, 
             'bg_color': Config.BLUE, 'text_color': Config.WHITE, 'hover': False},
            {'name': 'restart_hover', 'text': '重新开始', 'width': 200, 'height': 50, 
             'bg_color': (100, 150, 255), 'text_color': Config.WHITE, 'hover': True},
            {'name': 'menu_normal', 'text': '返回菜单', 'width': 200, 'height': 50, 
             'bg_color': Config.GRAY, 'text_color': Config.WHITE, 'hover': False},
            {'name': 'menu_hover', 'text': '返回菜单', 'width': 200, 'height': 50, 
             'bg_color': Config.LIGHT_GRAY, 'text_color': Config.BLACK, 'hover': True},
            {'name': 'pause_normal', 'text': '暂停', 'width': 100, 'height': 40, 
             'bg_color': Config.YELLOW, 'text_color': Config.BLACK, 'hover': False},
            {'name': 'pause_hover', 'text': '暂停', 'width': 100, 'height': 40, 
             'bg_color': (255, 255, 150), 'text_color': Config.BLACK, 'hover': True},
            {'name': 'resume_normal', 'text': '继续', 'width': 200, 'height': 50, 
             'bg_color': Config.GREEN, 'text_color': Config.WHITE, 'hover': False},
            {'name': 'resume_hover', 'text': '继续', 'width': 200, 'height': 50, 
             'bg_color': (0, 255, 100), 'text_color': Config.WHITE, 'hover': True},
        ]
        
        for style in button_styles:
            AssetGenerator._create_button(
                style['name'],
                style['text'],
                style['width'],
                style['height'],
                style['bg_color'],
                style['text_color'],
                style['hover']
            )
    
    @staticmethod
    def _create_button(name, text, width, height, bg_color, text_color, hover):
        """创建单个按钮"""
        button = pygame.Surface((width, height), pygame.SRCALPHA)
        
        # 圆角矩形
        border_radius = 10
        pygame.draw.rect(button, bg_color, (0, 0, width, height), border_radius=border_radius)
        
        # 边框
        border_color = (min(bg_color[0] + 30, 255), 
                        min(bg_color[1] + 30, 255), 
                        min(bg_color[2] + 30, 255)) if hover else (max(bg_color[0] - 30, 0), 
                                                                       max(bg_color[1] - 30, 0), 
                                                                       max(bg_color[2] - 30, 0))
        pygame.draw.rect(button, border_color, (0, 0, width, height), 3, border_radius=border_radius)
        
        # 阴影效果（hover时无阴影）
        if not hover:
            shadow = pygame.Surface((width, height), pygame.SRCALPHA)
            shadow.fill((0, 0, 0, 30))
            shadow_rect = pygame.Rect(3, 3, width, height)
            button.blit(shadow, shadow_rect, special_flags=pygame.BLEND_ALPHA_SDL2)
        
        # 文字
        font = pygame.font.Font(None, 32)
        text_surface = font.render(text, True, text_color)
        text_rect = text_surface.get_rect(center=(width // 2, height // 2))
        button.blit(text_surface, text_rect)
        
        pygame.image.save(button, os.path.join(Config.ASSETS_DIR, f'{name}.png'))
    
    @staticmethod
    def generate_game_over_overlay():
        """生成游戏结束遮罩"""
        overlay = pygame.Surface((Config.SCREEN_WIDTH, Config.SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))  # 半透明黑色
        pygame.image.save(overlay, os.path.join(Config.ASSETS_DIR, 'game_over_overlay.png'))
    
    @staticmethod
    def generate_start_overlay():
        """生成开始界面遮罩"""
        overlay = pygame.Surface((Config.SCREEN_WIDTH, Config.SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((20, 20, 40, 255))  # 深蓝色背景
        pygame.image.save(overlay, os.path.join(Config.ASSETS_DIR, 'start_overlay.png'))