import pygame
import os
import random
from Config import Config as cg

class Ball:
    speed_XY=[2,-2]
    
    pygame.mixer.init()
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    hit2_sound = pygame.mixer.Sound(os.path.join(BASE_DIR, "assets", "sounds", "hit_2.wav"))

    def __init__(self, position, screen_size, radius, color="white"):
        self.position=pygame.Vector2(position)
        self.screen_size=screen_size
        self.radius=radius
        self.speed=[random.choice(Ball.speed_XY), random.choice(Ball.speed_XY)]
        self.color=color
        self.form=pygame.Rect(self.position.x, self.position.y, self.radius, self.radius)

    def update(self, screen):
        superior = 50
        inferior = cg.ALTURA - self.radius

        if self.position.y > inferior:
            self.position.y = inferior
            self.speed[1] = -abs(self.speed[1])
            self.hit2_sound.play()
            
        elif self.position.y < superior:
            self.position.y = superior
            self.speed[1] = abs(self.speed[1])
            self.hit2_sound.play()

        self.position.x+=self.speed[0]
        self.position.y+=self.speed[1]

        self.form=pygame.Rect(self.position.x, self.position.y, self.radius, self.radius)
       
        pygame.draw.ellipse(screen, self.color, self.form)
        