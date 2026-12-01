import pygame
import os
import random
from Config import Config as cg
from Sprites import Sprites as spt

class Ball:
    speed_XY=[2,-2]
    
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
        self.form=pygame.Rect(self.position.x, self.position.y, self.radius, self.radius)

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

    
        if not self.small and self.big and self.quick:
            screen.blit(spt.big_speed_ball1, (self.position.x, self.position.y))
            screen.blit(spt.big_speed_ball2, (self.position.x, self.position.y))
        elif self.small and not self.big and self.quick:
            screen.blit(spt.small_speed_ball1, (self.position.x, self.position.y))
            screen.blit(spt.small_speed_ball2, (self.position.x, self.position.y))
        elif self.small and self.big and not self.quick:
            screen.blit(spt.big_ball1, (self.position.x, self.position.y))
            screen.blit(spt.big_ball2, (self.position.x, self.position.y))
        elif not self.small and not self.big and self.quick:
            screen.blit(spt.speed_ball1, (self.position.x, self.position.y))
            screen.blit(spt.speed_ball2, (self.position.x, self.position.y))
        elif self.small and not self.big and not self.quick:
            screen.blit(spt.small_ball1, (self.position.x, self.position.y))
            screen.blit(spt.small_ball2, (self.position.x, self.position.y))
        elif not self.small and self.big and not self.quick:
            screen.blit(spt.big_ball1, (self.position.x, self.position.y))
            screen.blit(spt.big_ball2, (self.position.x, self.position.y))
        else:
            screen.blit(spt.ball1, (self.position.x, self.position.y))
            screen.blit(spt.ball2, (self.position.x, self.position.y))






        #pygame.draw.ellipse(screen, self.color, self.form)
        