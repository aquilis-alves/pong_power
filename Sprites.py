import os
import pygame
from Config import Config as cg

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def sprite(nome):
    return os.path.join(BASE_DIR, "assets", "sprites", nome)


class Sprites:
    screen = pygame.display.get_surface() or pygame.display.set_mode(cg.TELA)

    #bar sprites
    bar_blue = pygame.image.load(sprite('azul_barra_normal.png')).convert_alpha()
    bar_orange = pygame.image.load(sprite('laranja_barra_normal.png')).convert_alpha()
    small_bar_blue = pygame.image.load(sprite('azul_barra_pequena.png')).convert_alpha()
    small_bar_orange = pygame.image.load(sprite('laranja_barra_pequena.png')).convert_alpha()
    save_bar = pygame.image.load(sprite('save_bar.png')).convert_alpha()


    #ball sprites
    ball1 = pygame.image.load(sprite('esfera_branca_normal1.png')).convert_alpha()
    ball2 =  pygame.image.load(sprite('esfera_branca_normal2.png')).convert_alpha()
    small_ball1 =  pygame.image.load(sprite('esfera_branca_pequena1.png')).convert_alpha()
    small_ball2 =  pygame.image.load(sprite('esfera_branca_pequena2.png')).convert_alpha()
    big_ball1 =  pygame.image.load(sprite('esfera_branca_grande1.png')).convert_alpha()
    big_ball2 =  pygame.image.load(sprite('esfera_branca_grande2.png')).convert_alpha()
    speed_ball1 =  pygame.image.load(sprite('esfera_brilhante_normal1.png')).convert_alpha()
    speed_ball2 =  pygame.image.load(sprite('esfera_brilhante_normal2.png')).convert_alpha()
    small_speed_ball1 =  pygame.image.load(sprite('esfera_brilhante_pequena1.png')).convert_alpha()
    small_speed_ball2 =  pygame.image.load(sprite('esfera_brilhante_pequena2.png')).convert_alpha()
    big_speed_ball1 =  pygame.image.load(sprite('esfera_brilhante_grande1.png')).convert_alpha()
    big_speed_ball2 =  pygame.image.load(sprite('esfera_brilhante_grande2.png')).convert_alpha()

  
    
    #save_bar = pygame.Surface((15, cg.JOGADOR_TAMANHO))
    #save_bar.fill((0, 255, 120))