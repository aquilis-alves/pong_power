import os
import pygame
from Config import Config as cg

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def sprite(nome):
    return os.path.join(BASE_DIR, "assets", "sprites", nome)


class Sprites:
    screen = pygame.display.get_surface() or pygame.display.set_mode(cg.TELA)
    bar_blue = pygame.image.load(sprite('azul_barra_normal.png')).convert_alpha()
    bar_orange = pygame.image.load(sprite('laranja_barra_normal.png')).convert_alpha()
    small_bar_blue = pygame.image.load(sprite('azul_barra_pequena.png')).convert_alpha()
    small_bar_orange = pygame.image.load(sprite('laranja_barra_pequena.png')).convert_alpha()
    # save_bar = pygame.image.load(sprite('NOME_QUE_VOCE_ACHOU.png')).convert_alpha()
    
    save_bar = pygame.Surface((15, cg.JOGADOR_TAMANHO))
    save_bar.fill((0, 255, 120))