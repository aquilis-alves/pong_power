import os
import pygame
from Config import Config as cg

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def sprite(nome):
    return os.path.join(BASE_DIR, "assets", "sprites", nome)

LASER_SCALE = 2

def escala(img):
    return pygame.transform.scale(img, (img.get_width() * LASER_SCALE, img.get_height() * LASER_SCALE))

def cortar_frames(sheet, n):
    h = sheet.get_height() // n
    return [escala(sheet.subsurface((0, i * h, sheet.get_width(), h))) for i in range(n)]


class Sprites:
    screen = pygame.display.get_surface() or pygame.display.set_mode(cg.TELA)

    #bar sprites
    bar_blue = pygame.image.load(sprite('azul_barra_normal.png')).convert_alpha()
    bar_orange = pygame.image.load(sprite('laranja_barra_normal.png')).convert_alpha()
    small_bar_blue = pygame.image.load(sprite('azul_barra_pequena.png')).convert_alpha()
    small_bar_orange = pygame.image.load(sprite('laranja_barra_pequena.png')).convert_alpha()
    save_bar = pygame.image.load(sprite('save_bar.png')).convert_alpha()
    atention_extra_bar=pygame.image.load(sprite('barra_atencao.png')).convert_alpha()


    #ball sprites
    ball1 = pygame.image.load(sprite('esfera_branca_normal1.png')).convert_alpha()
    ball2 =  pygame.image.load(sprite('esfera_branca_normal2.png')).convert_alpha()
    ball3 =  pygame.image.load(sprite('esfera_branca_normal3.png')).convert_alpha()

    small_ball1 =  pygame.image.load(sprite('esfera_branca_pequena1.png')).convert_alpha()
    small_ball2 =  pygame.image.load(sprite('esfera_branca_pequena2.png')).convert_alpha()
    small_ball3 =  pygame.image.load(sprite('esfera_branca_pequena3.png')).convert_alpha()

    big_ball1 =  pygame.image.load(sprite('esfera_branca_grande1.png')).convert_alpha()
    big_ball2 =  pygame.image.load(sprite('esfera_branca_grande2.png')).convert_alpha()
    big_ball3 =  pygame.image.load(sprite('esfera_branca_grande3.png')).convert_alpha()

    speed_ball1 =  pygame.image.load(sprite('esfera_brilhante_normal1.png')).convert_alpha()
    speed_ball2 =  pygame.image.load(sprite('esfera_brilhante_normal2.png')).convert_alpha()
    speed_ball3 =  pygame.image.load(sprite('esfera_brilhante_normal3.png')).convert_alpha()

    small_speed_ball1 =  pygame.image.load(sprite('esfera_brilhante_pequena1.png')).convert_alpha()
    small_speed_ball2 =  pygame.image.load(sprite('esfera_brilhante_pequena2.png')).convert_alpha()
    small_speed_ball3 =  pygame.image.load(sprite('esfera_brilhante_pequena3.png')).convert_alpha()

    big_speed_ball1 =  pygame.image.load(sprite('esfera_brilhante_grande1.png')).convert_alpha()
    big_speed_ball2 =  pygame.image.load(sprite('esfera_brilhante_grande2.png')).convert_alpha()
    big_speed_ball3 =  pygame.image.load(sprite('esfera_brilhante_grande2.png')).convert_alpha()

    laser_bolt = escala(pygame.image.load(sprite('Projectile_93.png')).convert_alpha())
    push_proj = escala(pygame.image.load(sprite('Projectile_272.png')).convert_alpha())

    smoke_frames = [pygame.image.load(sprite(n)).convert_alpha()
                    for n in ('Projectile_511.png', 'Projectile_512.png', 'Projectile_513.png')]