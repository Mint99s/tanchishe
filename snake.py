# -*- coding: utf-8 -*-
import pygame
import os
from config import Config

class Snake:
    """贪吃蛇类"""
    
    def __init__(self, game_mode='classic'):
        """
        初始化蛇
        
        Args:
            game_mode: 游戏模式，'classic' 为经典模式，'endless' 为无尽模式
        """
        self.game_mode = game_mode
        
        # 加载蛇的素材
        self.head_image = pygame.image.load(os.path.join(Config.ASSETS_DIR, 'snake_head.png')).convert_alpha()
        self.body_image = pygame.image.load(os.path.join(Config.ASSETS_DIR, 'snake_body.png')).convert_alpha()
        
        # 初始化蛇的位置和方向
        self.reset()
    
    def reset(self):
        """重置蛇到初始状态"""
        # 蛇的身体由多个坐标点组成，第一个是头
        center_x = Config.GRID_WIDTH // 2
        center_y = Config.GRID_HEIGHT // 2
        
        self.body = [
            (center_x, center_y),
            (center_x - 1, center_y),
            (center_x - 2, center_y)
        ]
        
        # 初始方向向右
        self.direction = (1, 0)
        self.next_direction = (1, 0)
        
        # 生长标记
        self.grow_pending = False
    
    def set_direction(self, dx, dy):
        """
        设置蛇的移动方向
        
        Args:
            dx: x方向增量，-1, 0, 1
            dy: y方向增量，-1, 0, 1
        """
        # 不能直接反向移动
        if (dx * -1, dy * -1) != self.direction:
            self.next_direction = (dx, dy)
    
    def move(self):
        """移动蛇"""
        # 更新方向
        self.direction = self.next_direction
        
        # 计算新的头部位置
        head_x, head_y = self.body[0]
        new_head_x = head_x + self.direction[0]
        new_head_y = head_y + self.direction[1]
        
        # 处理边界（无尽模式下穿墙）
        if self.game_mode == 'endless':
            if new_head_x < 0:
                new_head_x = Config.GRID_WIDTH - 1
            elif new_head_x >= Config.GRID_WIDTH:
                new_head_x = 0
            if new_head_y < 0:
                new_head_y = Config.GRID_HEIGHT - 1
            elif new_head_y >= Config.GRID_HEIGHT:
                new_head_y = 0
        
        # 添加新头部
        new_head = (new_head_x, new_head_y)
        self.body.insert(0, new_head)
        
        # 如果不需要生长，则移除尾部
        if not self.grow_pending:
            self.body.pop()
        else:
            self.grow_pending = False
    
    def grow(self):
        """标记蛇需要生长"""
        self.grow_pending = True
    
    def check_collision(self):
        """
        检查碰撞
        
        Returns:
            bool: 经典模式下发生致命碰撞返回True，否则返回False；无尽模式始终返回False
        """
        head_x, head_y = self.body[0]
        
        # 经典模式：检查墙壁碰撞
        if self.game_mode == 'classic':
            if (head_x < 0 or head_x >= Config.GRID_WIDTH or
                head_y < 0 or head_y >= Config.GRID_HEIGHT):
                return True
        
        # 检查自噬
        # 无尽模式下，撞到自己时会从尾部截断，不会死亡
        if (head_x, head_y) in self.body[1:]:
            if self.game_mode == 'classic':
                return True
            else:
                # 无尽模式：找到撞到的位置，截断蛇身
                collision_index = self.body.index((head_x, head_y), 1)
                self.body = self.body[:collision_index]
        
        return False
    
    def get_head_position(self):
        """获取蛇头位置"""
        return self.body[0]
    
    def get_body_positions(self):
        """获取蛇身所有位置（包括头）"""
        return self.body
    
    def draw(self, screen):
        """
        绘制蛇
        
        Args:
            screen: Pygame屏幕对象
        """
        # 绘制蛇身
        for i, (x, y) in enumerate(self.body):
            rect = pygame.Rect(
                x * Config.GRID_SIZE,
                y * Config.GRID_SIZE,
                Config.GRID_SIZE,
                Config.GRID_SIZE
            )
            
            if i == 0:
                # 绘制蛇头
                # 旋转蛇头以匹配方向
                rotated_head = self._rotate_head()
                screen.blit(rotated_head, rect)
            else:
                # 绘制蛇身
                screen.blit(self.body_image, rect)
    
    def _rotate_head(self):
        """根据方向旋转蛇头图像"""
        # 计算旋转角度
        if self.direction == (1, 0):  # 向右
            angle = 0
        elif self.direction == (0, 1):  # 向下
            angle = 90
        elif self.direction == (-1, 0):  # 向左
            angle = 180
        elif self.direction == (0, -1):  # 向上
            angle = 270
        else:
            angle = 0
        
        # 旋转图像
        rotated = pygame.transform.rotate(self.head_image, angle)
        return rotated