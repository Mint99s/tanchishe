# -*- coding: utf-8 -*-
import pygame
import os
import math
from config import Config

class AssetGenerator:
    """游戏素材生成器"""
    
    # 类变量，用于存储字体路径
    _chinese_font_path = None
    
    @staticmethod
    def _get_chinese_font(size):
        """获取支持中文的字体"""
        if AssetGenerator._chinese_font_path is None:
            AssetGenerator._chinese_font_path = Config.get_font_path()
        
        if AssetGenerator._chinese_font_path and os.path.isfile(AssetGenerator._chinese_font_path):
            try:
                return pygame.font.Font(AssetGenerator._chinese_font_path, size)
            except:
                pass
        
        # 备用方案
        font_names = ['simhei', 'msyh', 'simsun', None]
        for name in font_names:
            try:
                font = pygame.font.SysFont(name, size)
                if font:
                    return font
            except:
                continue
        
        return pygame.font.Font(None, size)
    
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
        """生成美观的背景图"""
        background = pygame.Surface((Config.SCREEN_WIDTH, Config.SCREEN_HEIGHT))
        
        # 使用渐变色背景
        for y in range(Config.SCREEN_HEIGHT):
            # 垂直渐变：从深蓝到更深的蓝
            ratio = y / Config.SCREEN_HEIGHT
            r = int(15 + ratio * 10)
            g = int(15 + ratio * 10)
            b = int(35 + ratio * 20)
            pygame.draw.line(background, (r, g, b), (0, y), (Config.SCREEN_WIDTH, y))
        
        # 绘制美观的网格
        for x in range(0, Config.SCREEN_WIDTH, Config.GRID_SIZE):
            # 每隔一条线颜色稍亮
            if (x // Config.GRID_SIZE) % 5 == 0:
                color = (40, 40, 70)
            else:
                color = (30, 30, 55)
            pygame.draw.line(background, color, (x, 0), (x, Config.SCREEN_HEIGHT))
        
        for y in range(0, Config.SCREEN_HEIGHT, Config.GRID_SIZE):
            if (y // Config.GRID_SIZE) % 5 == 0:
                color = (40, 40, 70)
            else:
                color = (30, 30, 55)
            pygame.draw.line(background, color, (0, y), (Config.SCREEN_WIDTH, y))
        
        # 添加装饰性边角光晕
        AssetGenerator._add_corner_glow(background, 0, 0, (0, 100, 150))
        AssetGenerator._add_corner_glow(background, Config.SCREEN_WIDTH, 0, (150, 50, 100))
        AssetGenerator._add_corner_glow(background, 0, Config.SCREEN_HEIGHT, (100, 100, 50))
        AssetGenerator._add_corner_glow(background, Config.SCREEN_WIDTH, Config.SCREEN_HEIGHT, (50, 150, 100))
        
        # 保存背景图
        pygame.image.save(background, os.path.join(Config.ASSETS_DIR, 'background.png'))
    
    @staticmethod
    def _add_corner_glow(surface, x, y, color, radius=150):
        """添加角落光晕效果"""
        glow_surface = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
        for i in range(radius, 0, -1):
            alpha = int(30 * (1 - i / radius))
            glow_color = (*color[:3], alpha)
            pygame.draw.circle(glow_surface, glow_color, (radius, radius), i)
        
        # 计算位置
        blit_x = x - radius if x != 0 else -radius
        blit_y = y - radius if y != 0 else -radius
        surface.blit(glow_surface, (blit_x, blit_y), special_flags=pygame.BLEND_ALPHA_SDL2)
    
    @staticmethod
    def generate_snake_head():
        """生成更美观的蛇头素材"""
        size = Config.GRID_SIZE
        head = pygame.Surface((size, size), pygame.SRCALPHA)
        
        center = (size // 2, size // 2)
        radius = size // 2 - 1
        
        # 外发光效果
        for i in range(3, 0, -1):
            alpha = 80 if i == 3 else (50 if i == 2 else 20)
            glow_color = (0, 255, 150, alpha)
            pygame.draw.circle(head, glow_color, center, radius + i)
        
        # 主体（渐变效果）
        pygame.draw.circle(head, Config.SNAKE_HEAD, center, radius)
        pygame.draw.circle(head, (0, 255, 130), center, radius - 3)
        
        # 内发光
        pygame.draw.circle(head, (100, 255, 180, 100), 
                          (center[0] - 2, center[1] - 2), radius // 2)
        
        # 眼睛（更可爱的设计）
        eye_radius = 3
        eye_offset_x = 5
        eye_offset_y = 4
        
        # 左眼白
        pygame.draw.ellipse(head, Config.WHITE, 
                           (center[0] - eye_offset_x - 2, center[1] - eye_offset_y - 2, 5, 5))
        # 左眼珠
        pygame.draw.circle(head, Config.BLACK, 
                          (center[0] - eye_offset_x, center[1] - eye_offset_y), 2)
        # 左眼高光
        pygame.draw.circle(head, Config.WHITE, 
                          (center[0] - eye_offset_x - 1, center[1] - eye_offset_y - 1), 1)
        
        # 右眼白
        pygame.draw.ellipse(head, Config.WHITE, 
                           (center[0] + eye_offset_x - 2, center[1] - eye_offset_y - 2, 5, 5))
        # 右眼珠
        pygame.draw.circle(head, Config.BLACK, 
                          (center[0] + eye_offset_x, center[1] - eye_offset_y), 2)
        # 右眼高光
        pygame.draw.circle(head, Config.WHITE, 
                          (center[0] + eye_offset_x - 1, center[1] - eye_offset_y - 1), 1)
        
        # 嘴巴（微笑）
        pygame.draw.arc(head, (0, 100, 50), 
                       (center[0] - 4, center[1] + 1, 8, 5), 
                       math.pi, 0, 1)
        
        pygame.image.save(head, os.path.join(Config.ASSETS_DIR, 'snake_head.png'))
    
    @staticmethod
    def generate_snake_body():
        """生成更美观的蛇身素材"""
        size = Config.GRID_SIZE
        body = pygame.Surface((size, size), pygame.SRCALPHA)
        
        center = (size // 2, size // 2)
        radius = size // 2 - 2
        
        # 外发光
        for i in range(2, 0, -1):
            alpha = 60 if i == 2 else 30
            glow_color = (0, 200, 100, alpha)
            pygame.draw.circle(body, glow_color, center, radius + i)
        
        # 主体
        pygame.draw.circle(body, Config.SNAKE_BODY, center, radius)
        pygame.draw.circle(body, (0, 220, 110), center, radius - 2)
        
        # 高光
        pygame.draw.circle(body, (100, 255, 150, 80), 
                          (center[0] - 2, center[1] - 2), radius // 3)
        
        pygame.image.save(body, os.path.join(Config.ASSETS_DIR, 'snake_body.png'))
    
    @staticmethod
    def generate_food():
        """生成更美观的食物素材"""
        size = Config.GRID_SIZE
        food = pygame.Surface((size, size), pygame.SRCALPHA)
        
        center = (size // 2, size // 2)
        radius = size // 2 - 2
        
        # 外发光效果（脉动效果）
        for i in range(4, 0, -1):
            alpha = 100 if i == 4 else (70 if i == 3 else (40 if i == 2 else 20))
            glow_color = (255, 100, 100, alpha)
            pygame.draw.circle(food, glow_color, center, radius + i)
        
        # 主体（圆形渐变）
        pygame.draw.circle(food, Config.FOOD_RED, center, radius)
        pygame.draw.circle(food, (255, 80, 80), center, radius - 2)
        
        # 左侧高光（让苹果看起来更立体）
        highlight_surface = pygame.Surface((size, size), pygame.SRCALPHA)
        pygame.draw.ellipse(highlight_surface, (255, 200, 200, 150),
                           (center[0] - radius + 2, center[1] - radius + 2, 
                            radius // 2 + 1, radius // 2 + 1))
        food.blit(highlight_surface, (0, 0))
        
        # 小高光点
        pygame.draw.circle(food, (255, 255, 255, 200), 
                          (center[0] - 3, center[1] - 3), 2)
        
        # 茎
        stem_color = (100, 50, 0)
        # 茎的主体
        pygame.draw.rect(food, stem_color, 
                        (center[0] - 1, center[1] - radius - 1, 2, 5))
        # 茎的顶部圆润
        pygame.draw.circle(food, stem_color, 
                          (center[0], center[1] - radius - 1), 2)
        
        # 叶子（更自然的形状）
        leaf_surface = pygame.Surface((size, size), pygame.SRCALPHA)
        # 主叶
        pygame.draw.ellipse(leaf_surface, (0, 180, 0),
                           (center[0] + 1, center[1] - radius - 4, 7, 4))
        # 叶边高光
        pygame.draw.ellipse(leaf_surface, (50, 220, 50, 100),
                           (center[0] + 2, center[1] - radius - 3, 3, 2))
        food.blit(leaf_surface, (0, 0))
        
        pygame.image.save(food, os.path.join(Config.ASSETS_DIR, 'food.png'))
    
    @staticmethod
    def generate_buttons():
        """生成按钮素材"""
        # 定义按钮样式（使用新的配色方案）
        button_styles = [
            {'name': 'start_normal', 'text': '开始游戏', 'width': 220, 'height': 60, 
             'bg_color': Config.BTN_GREEN, 'text_color': Config.WHITE, 'hover': False},
            {'name': 'start_hover', 'text': '开始游戏', 'width': 220, 'height': 60, 
             'bg_color': Config.BTN_GREEN_HOVER, 'text_color': Config.WHITE, 'hover': True},
            {'name': 'endless_normal', 'text': '无尽模式', 'width': 220, 'height': 60, 
             'bg_color': Config.BTN_ORANGE, 'text_color': Config.WHITE, 'hover': False},
            {'name': 'endless_hover', 'text': '无尽模式', 'width': 220, 'height': 60, 
             'bg_color': Config.BTN_ORANGE_HOVER, 'text_color': Config.WHITE, 'hover': True},
            {'name': 'restart_normal', 'text': '重新开始', 'width': 220, 'height': 60, 
             'bg_color': Config.BTN_BLUE, 'text_color': Config.WHITE, 'hover': False},
            {'name': 'restart_hover', 'text': '重新开始', 'width': 220, 'height': 60, 
             'bg_color': Config.BTN_BLUE_HOVER, 'text_color': Config.WHITE, 'hover': True},
            {'name': 'menu_normal', 'text': '返回菜单', 'width': 220, 'height': 60, 
             'bg_color': Config.BTN_GRAY, 'text_color': Config.WHITE, 'hover': False},
            {'name': 'menu_hover', 'text': '返回菜单', 'width': 220, 'height': 60, 
             'bg_color': Config.BTN_GRAY_HOVER, 'text_color': Config.WHITE, 'hover': True},
            {'name': 'pause_normal', 'text': '暂停', 'width': 120, 'height': 45, 
             'bg_color': Config.BTN_GRAY, 'text_color': Config.WHITE, 'hover': False},
            {'name': 'pause_hover', 'text': '暂停', 'width': 120, 'height': 45, 
             'bg_color': Config.BTN_GRAY_HOVER, 'text_color': Config.WHITE, 'hover': True},
            {'name': 'resume_normal', 'text': '继续游戏', 'width': 220, 'height': 60, 
             'bg_color': Config.BTN_GREEN, 'text_color': Config.WHITE, 'hover': False},
            {'name': 'resume_hover', 'text': '继续游戏', 'width': 220, 'height': 60, 
             'bg_color': Config.BTN_GREEN_HOVER, 'text_color': Config.WHITE, 'hover': True},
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
        """创建单个美化的按钮"""
        button = pygame.Surface((width, height), pygame.SRCALPHA)
        
        border_radius = 15
        
        # 如果是hover状态，添加外发光效果
        if hover:
            # 外发光
            for i in range(4, 0, -1):
                alpha = 60 - i * 10
                glow_color = (*bg_color[:3], alpha)
                pygame.draw.rect(button, glow_color, 
                                (i, i, width - 2*i, height - 2*i), 
                                border_radius=border_radius)
        
        # 主体背景（渐变效果）
        # 创建渐变表面
        gradient = pygame.Surface((width, height), pygame.SRCALPHA)
        for y in range(height):
            # 垂直渐变
            ratio = y / height
            if hover:
                # hover时更亮
                base_r = min(bg_color[0] + 30, 255)
                base_g = min(bg_color[1] + 30, 255)
                base_b = min(bg_color[2] + 30, 255)
                # 从上到下渐变：顶部稍暗，底部稍亮
                r = int(base_r * (0.92 + ratio * 0.12))
                g = int(base_g * (0.92 + ratio * 0.12))
                b = int(base_b * (0.92 + ratio * 0.12))
            else:
                # 正常状态从上到下渐变
                r = int(bg_color[0] * (0.92 + ratio * 0.12))
                g = int(bg_color[1] * (0.92 + ratio * 0.12))
                b = int(bg_color[2] * (0.92 + ratio * 0.12))
            
            # 确保颜色值在有效范围内
            r = max(0, min(255, r))
            g = max(0, min(255, g))
            b = max(0, min(255, b))
            
            pygame.draw.line(gradient, (r, g, b), (0, y), (width, y))
        
        # 应用圆角遮罩
        mask = pygame.Surface((width, height), pygame.SRCALPHA)
        pygame.draw.rect(mask, (255, 255, 255, 255), (0, 0, width, height), border_radius=border_radius)
        gradient.blit(mask, (0, 0), special_flags=pygame.BLEND_RGBA_MIN)
        button.blit(gradient, (0, 0))
        
        # 边框
        if hover:
            border_color = (min(bg_color[0] + 60, 255), 
                           min(bg_color[1] + 60, 255), 
                           min(bg_color[2] + 60, 255))
        else:
            border_color = (max(bg_color[0] - 40, 0), 
                           max(bg_color[1] - 40, 0), 
                           max(bg_color[2] - 40, 0))
        pygame.draw.rect(button, border_color, (0, 0, width, height), 3, border_radius=border_radius)
        
        # 顶部高光线
        highlight_surface = pygame.Surface((width - 10, 1), pygame.SRCALPHA)
        highlight_surface.fill((255, 255, 255, 80))
        button.blit(highlight_surface, (5, 5))
        
        # 阴影效果（仅非hover状态）
        if not hover:
            shadow = pygame.Surface((width, height), pygame.SRCALPHA)
            for i in range(4, 0, -1):
                alpha = 40 - i * 8
                shadow_color = (0, 0, 0, alpha)
                offset = 5 - i
                pygame.draw.rect(shadow, shadow_color,
                                (offset, offset, width - offset*2, height - offset*2),
                                border_radius=border_radius)
            button.blit(shadow, (2, 2))
        
        # 文字（使用中文字体！）
        font_size = 32 if width > 150 else 24
        font = AssetGenerator._get_chinese_font(font_size)
        
        # 文字阴影
        text_shadow = font.render(text, True, (0, 0, 0, 100))
        shadow_rect = text_shadow.get_rect(center=(width // 2 + 2, height // 2 + 2))
        button.blit(text_shadow, shadow_rect)
        
        # 文字主体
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