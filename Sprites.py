import pygame
from Config import Config as cg

class Sprites:

    screen = pygame.display.set_mode(cg.TELA)

    bar_blue=pygame.image.load('pong_power/assets/sprites/azul_barra_normal.png').convert_alpha()
    bar_orange=pygame.image.load('pong_power/assets/sprites/laranja_barra_normal.png').convert_alpha()
    small_bar_blue=pygame.image.load('pong_power/assets/sprites/azul_barra_pequena.png').convert_alpha()
    small_bar_orange=pygame.image.load('pong_power/assets/sprites/laranja_barra_pequena.png').convert_alpha()
    save_bar=pygame.image.load('pong_power/assets/sprites/save_bar.png').convert_alpha()


