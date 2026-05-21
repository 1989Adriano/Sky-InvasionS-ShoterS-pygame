#!/usr/bin/python
# -*- coding: utf-8 -*-
import random

from code.background import Background
from code.const import WIN_WIDTH, WIN_HEIGHT
from code.enemy import Enemy
from code.player import Player
from code.player_shot import PlayerShoot
from code.enemy_shot import EnemyShoot


class EntityFactory:
    @staticmethod
    def get_entity(entity_name: str, position=(0, 0)):
            match entity_name:
                case 'stage1_pt':
                    list_bg = []
                    for i in range(6):
                        list_bg.append(Background(name=f'stage1_pt{i}', position=(0, 0)))
                        list_bg.append(Background(name=f'stage1_pt{i}', position=(WIN_WIDTH, 0)))
                    return list_bg
                case 'Player1':
                    return Player(name='Player1',position=(10, WIN_HEIGHT / 2 -30))
                case 'Player2':
                    return Player(name='Player2',position=(10, WIN_HEIGHT / 2 +30))
                case 'Enemy1':
                    return Enemy(name='Enemy1', position=(WIN_WIDTH + 10, random.randint(40, WIN_HEIGHT - 40)))
                case 'Enemy2':
                    return Enemy(name='Enemy2', position=(WIN_WIDTH + 10, random.randint(40, WIN_HEIGHT - 40)))      
                case 'Player1Shoot' | 'Player2Shoot':
                    return PlayerShoot(name=entity_name, position=position)    
                case 'Enemy1Shoot' | 'Enemy2Shoot':
                    return EnemyShoot(name=entity_name, position=position)
                case _:
                    return None
                