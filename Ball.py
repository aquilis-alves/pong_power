import pygame
import os
import random
from Config import Config as cg
from Sprites import Sprites as spt

class Ball:
    speed_XY=[1,-1]
    
    pygame.mixer.init()
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    wall_sound = pygame.mixer.Sound(os.path.join(BASE_DIR, "assets", "sounds", "impact_wall.wav"))
    

    def __init__(self, position, screen_size, radius, color="white"):
        self.position=pygame.Vector2(position)
        self.screen_size=screen_size
        self.radius=radius
        self.speed=[random.choice(Ball.speed_XY), random.choice(Ball.speed_XY)]
        self.color=color
        self.small=False
        self.quick=False
        self.big=False
        self.interval_animation=200
        self.last_time=pygame.time.get_ticks()
        self.form=pygame.Rect(self.position.x, self.position.y, self.radius, self.radius)
        self.actual_sprite=spt.ball1
        self.index=0
        self.sprites=[
            spt.big_speed_ball1,
            spt.big_speed_ball2,
            spt.big_speed_ball3,
            spt.small_speed_ball1,
            spt.small_speed_ball2,
            spt.small_speed_ball3,
            spt.big_ball1,
            spt.big_ball2,
            spt.big_ball3,
            spt.speed_ball1,
            spt.speed_ball2,
            spt.speed_ball3,
            spt.small_ball1,
            spt.small_ball2,
            spt.small_ball3,
            spt.big_ball1,
            spt.big_ball2,
            spt.big_ball3,
            spt.ball1,
            spt.ball2,
            spt.ball3
            ]
       
        
    def animation_ball(self, screen):

        actual_time=pygame.time.get_ticks()

        for _ in range(len(self.sprites)):

            if actual_time - self.last_time >= self.interval_animation:
                self.index=(self.index + 1)%3
                self.last_time=actual_time

            if not self.small and self.big and self.quick:
                self.actual_sprite=self.sprites[self.index+0]
            
            elif self.small and not self.big and self.quick:
                self.actual_sprite=self.sprites[self.index+3]
            
            elif self.small and self.big and not self.quick:
                self.actual_sprite=self.sprites[self.index+6]
            
            elif not self.small and not self.big and self.quick:
                self.actual_sprite=self.sprites[self.index+9]
            
            elif self.small and not self.big and not self.quick:
                self.actual_sprite=self.sprites[self.index+12]
                
            elif not self.small and self.big and not self.quick:
                self.actual_sprite=self.sprites[self.index+15]
            else:
                self.actual_sprite=self.sprites[self.index+18]
            
            
        screen.blit(self.actual_sprite, (self.position.x, self.position.y))


    def update(self, screen):
        superior = 50
        inferior = cg.ALTURA - self.radius

        if self.position.y > inferior:
            self.position.y = inferior
            self.speed[1] = -abs(self.speed[1])
            self.wall_sound.play()
            
        elif self.position.y < superior:
            self.position.y = superior
            self.speed[1] = abs(self.speed[1])
            self.wall_sound.play()

        self.position.x+=self.speed[0]
        self.position.y+=self.speed[1]

        self.form=pygame.Rect(self.position.x, self.position.y, self.radius, self.radius)

        self.animation_ball(screen)
                
            


        