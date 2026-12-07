import os
import pygame
from Config import Config as cg

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class sounds:
    pygame.mixer.init()
    
    hit_sound = pygame.mixer.Sound(os.path.join(BASE_DIR, "assets", "sounds", "hit_1.wav"))
    point_sound = pygame.mixer.Sound(os.path.join(BASE_DIR, "assets", "sounds", "point_1.wav"))
    lock_sound = pygame.mixer.Sound(os.path.join(BASE_DIR, "assets", "sounds", "lock_player.wav"))
    ball_explosion_sound = pygame.mixer.Sound(os.path.join(BASE_DIR, "assets", "sounds", "ball_explosion.wav"))
    small_sound = pygame.mixer.Sound(os.path.join(BASE_DIR, "assets", "sounds", "small.wav"))
    save_sound = pygame.mixer.Sound(os.path.join(BASE_DIR, "assets", "sounds", "save.wav"))
    c23 = pygame.mixer.Sound(os.path.join(BASE_DIR, "assets", "sounds", "23.wav"))
    c1 = pygame.mixer.Sound(os.path.join(BASE_DIR, "assets", "sounds", "1.wav"))
    bigball = pygame.mixer.Sound(os.path.join(BASE_DIR, "assets", "sounds", "bigball.wav"))
    random_direction_sound = pygame.mixer.Sound(os.path.join(BASE_DIR, "assets", "sounds", "random_direction.wav"))
    stop_ball_sound = pygame.mixer.Sound(os.path.join(BASE_DIR, "assets", "sounds", "stop_ball.wav"))
    gold_knife_sound = pygame.mixer.Sound(os.path.join(BASE_DIR, "assets", "sounds", "gold_knife.wav"))
    wall_sound = pygame.mixer.Sound(os.path.join(BASE_DIR, "assets", "sounds", "impact_wall.wav"))
    atention = pygame.mixer.Sound(os.path.join(BASE_DIR, "assets", "sounds", "atention.wav"))
    menu_music_bg = pygame.mixer.Sound(os.path.join(BASE_DIR, "assets", "sounds", "bg_menu_loop.mp3"))
    
    @classmethod
    def apply_volume(cls):
        for nome, valor in vars(cls).items():
            if isinstance(valor, pygame.mixer.Sound) and nome != "menu_music_bg":
                valor.set_volume(cg.EFFECTS_VOLUME)
        
        
        