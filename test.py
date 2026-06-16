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

    def test_multiplayer_factory(self):
        """Verify if both players can be created for Co-op/Versus modes."""
        p1 = EntityFactory.get_entity('Player1')
        p2 = EntityFactory.get_entity('Player2')
        self.assertIsInstance(p1, Player)
        self.assertIsInstance(p2, Player)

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

    def test_player_movement_clamping(self):
        """Ensure player cannot move outside window boundaries."""
        player = EntityFactory.get_entity('Player1')
        # Try to move beyond top boundary
        player.rect.top = -100
        player.move() # Assuming move handles clamping
        self.assertGreaterEqual(player.rect.top, 0)
        
        # Try to move beyond bottom boundary
        player.rect.bottom = const.WIN_HEIGHT + 100
        player.move()
        self.assertLessEqual(player.rect.bottom, const.WIN_HEIGHT)

    def test_shot_creation(self):
        """Verify if player shooting logic returns a projectile."""
        player = EntityFactory.get_entity('Player1')
        shot = player.shot() # Corrected method name from shoot() to shot()
        if shot:
            self.assertIn('Shot', shot.name)

    def test_mediator_cleanup_offscreen(self):
        """Verify if EntityMediator removes entities that left the screen area."""
        # Create an entity far outside the game window
        enemy = EntityFactory.get_entity('Enemy1')
        enemy.rect.right = -1 # Ensure it triggers the ent.rect.right < 0 condition
        
        entities = [enemy]
        # 1. Mark for removal by checking boundaries
        EntityMediator.verify_collision(entities)
        # 2. Actually remove from list by checking health
        EntityMediator.verify_health(entities)
        
        self.assertNotIn(enemy, entities)

if __name__ == '__main__':
    unittest.main()