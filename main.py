# -*- coding: utf-8 -*-
import pygame
import sys
import os

# 添加当前目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import Config
from game import Game
from asset_generator import AssetGenerator

def main():
    # 初始化Pygame
    pygame.init()
    
    # 设置中文字体
    Config.init_fonts()
    
    # 创建素材目录并生成素材
    if not os.path.exists(Config.ASSETS_DIR):
        os.makedirs(Config.ASSETS_DIR)
    AssetGenerator.generate_all_assets()
    
    # 创建游戏实例并运行
    game = Game()
    game.run()
    
    # 退出Pygame
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()