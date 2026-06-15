#!/usr/bin/python
# -*- coding: utf-8 -*-
import unittest
import pygame
import os
import code.const as const
from code.entityFactory import EntityFactory
from code.db_proxy import DBProxy
from code.entity_mediator import EntityMediator
from code.player import Player
from code.enemy import Enemy

class TestSkyInvasions(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        """Initialize Pygame once for all tests."""
        pygame.init()
        # Use a dummy video driver to run tests without a window
        os.environ['SDL_VIDEODRIVER'] = 'dummy'
        pygame.display.set_mode((1, 1))

    def test_constants_scale(self):
        """Check if resolution constants are correctly calculated."""
        self.assertEqual(const.WIN_WIDTH, int(1400 * const.WIN_SCALE))
        self.assertEqual(const.WIN_HEIGHT, int(700 * const.WIN_SCALE))

    def test_entity_factory_creation(self):
        """Verify if the factory returns the correct object types."""
        player = EntityFactory.get_entity('Player1')
        self.assertIsInstance(player, Player)
        
        enemy = EntityFactory.get_entity('Enemy1')
        self.assertIsInstance(enemy, Enemy)
        
        background_list = EntityFactory.get_entity('Level1_pt')
        self.assertIsInstance(background_list, list)
        self.assertTrue(len(background_list) > 0)

    def test_player_health_initialization(self):
        """Ensure players start with the health defined in const.py."""
        player = EntityFactory.get_entity('Player1')
        self.assertEqual(player.health, const.ENTITY_HEALTH['Player1'])

    def test_collision_logic(self):
        """Test if a collision correctly reduces health using the Mediator."""
        player = EntityFactory.get_entity('Player1', (100, 100))
        enemy_shot = EntityFactory.get_entity('Enemy1Shot', (100, 100))
        
        # Align positions manually because EntityFactory ignores the position parameter 
        # for Player and Enemy types, using hardcoded defaults instead.
        player.rect.topleft = (100, 100)
        enemy_shot.rect.topleft = (100, 100)

        initial_health = player.health
        damage_value = const.ENTITY_DAMAGE['Enemy1Shot']
        
        # Create a list as required by the mediator
        entities = [player, enemy_shot]
        
        # Run collision check
        EntityMediator.verify_collision(entities)
        
        # Check if health was reduced
        self.assertEqual(player.health, initial_health - damage_value)

    def test_database_operations(self):
        """Test saving and retrieving scores from the SQLite database."""
        test_db = 'test_scores.db'
        test_data = {'name': 'TST', 'score': 9999, 'date': '01/01/2024'}
        
        # Ensure clean state
        if os.path.exists(test_db):
            os.remove(test_db)
            
        try:
            with DBProxy(test_db) as db:
                db.save(test_data)
                top10 = db.retrieve_top10()
                
                self.assertTrue(len(top10) > 0)
                # Tuple structure: (id, name, score, date)
                self.assertEqual(top10[0][1], 'TST')
                self.assertEqual(top10[0][2], 9999)
        finally:
            # Cleanup
            if os.path.exists(test_db):
                os.remove(test_db)

    def test_enemy_movement_clamping(self):
        """Verify if enemies stay within vertical bounds."""
        enemy = EntityFactory.get_entity('Enemy3', (100, 0)) # Spawning at the very top
        
        # Force position to the top to ensure the clamping logic is tested
        enemy.rect.top = 0
        enemy.position_y = float(enemy.rect.centery)
        enemy.direction_y = -1 # Moving further up
        
        # Run movement logic
        enemy.move()
        
        # Enemy3 has clamping at top (60 * WIN_SCALE)
        self.assertGreaterEqual(enemy.rect.top, 60 * const.WIN_SCALE)

    def test_player_score_accumulation(self):
        """Test if score is correctly awarded after enemy health reaches zero."""
        player = EntityFactory.get_entity('Player1')
        enemy = EntityFactory.get_entity('Enemy1')
        
        # Simulate Player1 dealing damage
        enemy.last_dmg = 'Player1Shot'
        enemy.health = 0
        
        entities = [player, enemy]
        EntityMediator.verify_health(entities)
        
        self.assertEqual(player.score, const.ENTITY_SCORE['Enemy1'])
        self.assertNotIn(enemy, entities)

if __name__ == '__main__':
    unittest.main()