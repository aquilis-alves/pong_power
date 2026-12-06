import random
import pygame
from Config import Config as cg
from extra_bar import Extra_bar, Atention_bar


class GeneralPower:


    @staticmethod
    def speed_ball(ball):
        ball.speed[0] *= 2
        ball.speed[1] *= 2
        ball.quick=True
        
    @staticmethod
    def small_ball(ball):
        ball.radius -= 10
        ball.small=True

    @staticmethod
    def many_balls():
        return random.choice([2,3,4])

    @staticmethod
    def big_ball(ball):
        ball.radius += 15
        ball.big=True

    @staticmethod
    def random_direction(ball):
        ball.speed[0]*=0.08
        ball.speed[1]*=0.08
        GeneralPower.time_random=pygame.time.get_ticks()

    @staticmethod
    def extra_bar_atention():
        place=random.choice([[cg.LARGURA//2,70],[cg.LARGURA//2, 660]])
        return Atention_bar(pygame.Rect(place[0], place[1], cg.JOGADOR_TAMANHO, 15))

        


class PlayerPower:

    players_with_lock_debuff=[]
    players_small_debuff=[]
  

    @staticmethod
    def lock_player(player1,player2):
        
        player=random.choice([player1,player2])
        if player not in PlayerPower.players_with_lock_debuff:
            PlayerPower.players_with_lock_debuff.append(player)
            player.free=False

    
    @staticmethod
    def small_player(player1, player2):
        player=random.choice([player1,player2])
        if player not in PlayerPower.players_small_debuff:
            PlayerPower.players_small_debuff.append(player)
            player.height-=60
            player.small=True

    @staticmethod
    def extra_bar(player1, player2):
        
        place=random.choice([[30,cg.ALTURA//2],[cg.LARGURA-50, cg.ALTURA//2]])
        extra=Extra_bar(pygame.Rect(place[0], place[1], 15, cg.JOGADOR_TAMANHO))
        extra.player_helped=random.choice([player1, player2])

        return extra

    

       


    
        





    