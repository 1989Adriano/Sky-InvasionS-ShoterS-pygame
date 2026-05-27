#!/usr/bin/python
# -*- coding: utf-8 -*-
import random

from code.background import Background
from code.const import WIN_WIDTH, WIN_HEIGHT
from code.enemy import Enemy, Enemy3, Enemy4, Enemy5, Enemy8
from code.player import Player
from code.player_shot import PlayerShot
from code.enemy_shot import EnemyShot


class EntityFactory:
    @staticmethod
    def get_entity(entity_name: str, position=(0, 0)):
            match entity_name:
                # Stage 1 IMG number
                case 'Level1_pt':
                    list_bg = []
                    for i in range(6):
                        bg = Background(name=f'stage1_pt{i}', position=(0, 0))
                        list_bg.append(bg)
                        list_bg.append(Background(name=f'stage1_pt{i}', position=(bg.rect.width, 0)))
                    return list_bg
                
                # Stage 2 IMG number
                case 'Level2_pt':
                    list_bg = []
                    for i in range(6):
                        bg = Background(name=f'stage2_pt{i}', position=(0, 0))
                        list_bg.append(bg)
                        list_bg.append(Background(name=f'stage2_pt{i}', position=(bg.rect.width, 0)))
                    return list_bg
                
                # Stage 3 IMG number
                case 'Level3_pt':
                    list_bg = []
                    for i in range(6):
                        bg = Background(name=f'stage3_pt{i}', position=(0, 0))
                        list_bg.append(bg)
                        list_bg.append(Background(name=f'stage3_pt{i}', position=(bg.rect.width, 0)))
                    return list_bg

                # Stage 4 IMG number
                case 'Level4_pt':
                    list_bg = []
                    for i in range(6):
                        bg = Background(name=f'stage4_pt{i}', position=(0, 0))
                        list_bg.append(bg)
                        list_bg.append(Background(name=f'stage4_pt{i}', position=(bg.rect.width, 0)))
                    return list_bg
                
                # Stage 5 IMG number
                case 'Level5_pt':
                    list_bg = []
                    for i in range(6):
                        bg = Background(name=f'stage5_pt{i}', position=(0, 0))
                        list_bg.append(bg)
                        list_bg.append(Background(name=f'stage5_pt{i}', position=(bg.rect.width, 0)))
                    return list_bg

                # Stage 6 IMG number
                case 'Level6_pt':
                    list_bg = []
                    for i in range(6):
                        bg = Background(name=f'stage6_pt{i}', position=(0, 0))
                        list_bg.append(bg)
                        list_bg.append(Background(name=f'stage6_pt{i}', position=(bg.rect.width, 0)))
                    return list_bg

                # Stage 7 IMG number
                case 'Level7_pt':
                    list_bg = []
                    for i in range(6):
                        bg = Background(name=f'stage7_pt{i}', position=(0, 0))
                        list_bg.append(bg)
                        list_bg.append(Background(name=f'stage7_pt{i}', position=(bg.rect.width, 0)))
                    return list_bg

                case 'Player1':
                    return Player(name='Player1',position=(10, WIN_HEIGHT / 2 -30))
                case 'Player2':
                    return Player(name='Player2',position=(10, WIN_HEIGHT / 2 +30))
                case 'Enemy1' | 'Enemy2':
                    return Enemy(name=entity_name, position=(WIN_WIDTH + 10, random.randint(100, WIN_HEIGHT - 100)))
                case 'Enemy3':
                    return Enemy3(name='Enemy3', position=(WIN_WIDTH + 10, random.randint(100, WIN_HEIGHT - 100)))
                case 'Enemy4':
                    return Enemy4(name='Enemy4', position=(WIN_WIDTH + 10, random.randint(100, WIN_HEIGHT - 100)))
                case 'Enemy5':
                    return Enemy5(name='Enemy5', position=(WIN_WIDTH + 10, random.randint(100, WIN_HEIGHT - 100)))
                case 'Enemy8':
                    return Enemy8(name='Enemy8', position=(WIN_WIDTH + 100, WIN_HEIGHT / 2))
                case 'Player1Shot' | 'Player2Shot':
                    return PlayerShot(name=entity_name, position=position)    
                case 'Enemy1Shot' | 'Enemy2Shot' | 'Enemy3Shot' | 'Enemy4Shot' | 'Enemy5Shot' | 'Enemy7Shot' | 'Enemy8Shot':
                    return EnemyShot(name=entity_name, position=position)
                case _:
                    return None
                