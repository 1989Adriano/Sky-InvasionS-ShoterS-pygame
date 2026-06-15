#!/usr/bin/python
# -*- coding: utf-8 -*-
import random
from typing import Union, List

import code.const as const
from code.background import Background
from code.enemy import Enemy, Enemy8
from code.player import Player
from .player_shot import PlayerShot
from .enemy_shot import EnemyShot


class EntityFactory:
    """Factory class to generate all game entities based on their names."""

    @staticmethod
    def get_entity(entity_name: str, position: tuple = (0, 0)) -> Union[Player, Enemy, Enemy8, PlayerShot, EnemyShot, List[Background], None]:
            """
            Creates and returns a specific game entity or a list of background entities.
            
            :param entity_name: The internal name of the entity.
            :param position: Tuple (x, y) for the initial position.
            """
            if entity_name.startswith('Level') and entity_name.endswith('_pt'):
                lvl_num = entity_name[5] # Extract level number
                list_bg = []
                for i in range(6):
                    bg = Background(name=f'stg{lvl_num}_p{i}', position=(0, 0))
                    list_bg.append(bg)
                    list_bg.append(Background(name=f'stg{lvl_num}_p{i}', position=(bg.rect.width, 0)))
                return list_bg

            match entity_name:
                case 'Player1':
                    return Player(name='Player1',position=(10 * const.WIN_SCALE, const.WIN_HEIGHT / 2 - (30 * const.WIN_SCALE)))
                case 'Player2':
                    return Player(name='Player2',position=(10 * const.WIN_SCALE, const.WIN_HEIGHT / 2 + (30 * const.WIN_SCALE)))
                case 'Enemy1' | 'Enemy2' | 'Enemy3' | 'Enemy4' | 'Enemy5' | 'Enemy6':
                    return Enemy(name=entity_name, position=(const.WIN_WIDTH + 10 * const.WIN_SCALE, random.randint(int(100 * const.WIN_SCALE), int(const.WIN_HEIGHT - 100 * const.WIN_SCALE))))
                case 'Enemy8':
                    return Enemy8(name='Enemy8', position=(const.WIN_WIDTH + 100 * const.WIN_SCALE, const.WIN_HEIGHT / 2))
                case 'Player1Shot':
                    return PlayerShot(name=entity_name, position=position)
                case 'Player2Shot':
                    try:
                        return PlayerShot(name='Player2Shot', position=position)
                    except Exception:                       
                        shot = PlayerShot(name='Player1Shot', position=position)
                        shot.name = 'Player2Shot'
                        return shot
                case 'Enemy1Shot' | 'Enemy2Shot' | 'Enemy3Shot' | 'Enemy4Shot' | 'Enemy5Shot' | 'Enemy6Shot' | 'Enemy7Shot' | 'Enemy8Shot':
                    return EnemyShot(name=entity_name, position=position)
                case _:
                    return None
                