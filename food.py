# -*- coding: utf-8 -*-
import pygame
import random
import os
from config import Config

class Food:
    """食物类"""
    
    def __init__(self):
        """初始化食物"""
        # 加载食物素材
        self.image = pygame.image.load(os.path.join(Config.ASSETS_DIR, 'food.png')).convert_alpha()
        
        # 初始位置
        self.position = (0, 0)
    
    def spawn(self, snake_positions):
        """
        生成新的食物位置，确保不会出现在蛇身上
        
        Args:
            snake_positions: 蛇的所有身体位置列表
        """
        while True:
            # 随机生成位置
            x = random.randint(0, Config.GRID_WIDTH - 1)
            y = random.randint(0, Config.GRID_HEIGHT - 1)
            
            # 检查是否与蛇身重叠
            if (x, y) not in snake_positions:
                self.position = (x, y)
                break
    
    def get_position(self):
        """获取食物位置"""
        return self.position
    
    def check_collision(self, snake_head):
        """
        检查蛇头是否碰到食物
        
        Args:
            snake_head: 蛇头位置 (x, y)
        
        Returns:
            bool: 是否碰撞
        """
        return snake_head == self.position
    
    def draw(self, screen):
        """
        绘制食物
        
        Args:
            screen: Pygame屏幕对象
        """
        x, y = self.position
        rect = pygame.Rect(
            x * Config.GRID_SIZE,
            y * Config.GRID_SIZE,
            Config.GRID_SIZE,
            Config.GRID_SIZE
        )
        screen.blit(self.image, rect)