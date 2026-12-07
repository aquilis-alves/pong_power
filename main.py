import pygame
import math
import os
from Config import Config as cg
from player import player
from Ball import Ball
from powers import GeneralPower, PlayerPower
from game_over import Game_over
from menu import Menu
import random
from Sprites import Sprites as spt
from extra_bar import Extra_bar
from campo import criar_campo
from Sounds import sounds

pygame.init()
sounds.apply_volume()
screen = pygame.display.set_mode(cg.TELA)
clock = pygame.time.Clock()
running = True

campo = criar_campo(cg.LARGURA, cg.ALTURA)

menu = Menu(screen, clock)

game_on=False
countage=[3,2,1]
count=1000
first_count=pygame.time.get_ticks()
index=-1

random_direction_speeds=(2,-2,3,-3, 4,-4)

EXCLUSIVE = {'Small_ball': 'Big_ball', 'Big_ball': 'Small_ball'}

font = pygame.font.SysFont('consolas', 25)
font_count = pygame.font.SysFont('dejavusansmono', 150)

duration_power = 7000  

power_time = 0

lasers = []
smokes = []
smokes.clear()

big_bar_orange = pygame.transform.scale(spt.bar_orange, (spt.bar_orange.get_width(), spt.bar_orange.get_height() + 60))
big_bar_blue = pygame.transform.scale(spt.bar_blue, (spt.bar_blue.get_width(), spt.bar_blue.get_height() + 60))

    

def pick_bar(p, normal, small, big):
    if p.small and p.big:
        return normal
    if p.small:
        return small
    if p.big:
        return big
    return normal

def false_scored_extra_balls(ball):    
    if ball.position.x > cg.LARGURA or ball.position.x < 0:
            return True
    return False
    
def scored(ball, player1, player2):
    if ball.form.centerx - ball.radius > cg.LARGURA:
        player1.score += 1
        player1.add_energy(cg.ENERGY_GOAL)
        return True
    
    elif ball.form.centerx + ball.radius < 0:
        player2.score += 1
        player2.add_energy(cg.ENERGY_GOAL)
        return True
    
    return False
        
def limit_speed(ball):
    v = pygame.Vector2(ball.speed)
    if v.length() > cg.MAX_BALL_SPEED:
        v.scale_to_length(cg.MAX_BALL_SPEED)
        ball.speed[0], ball.speed[1] = v.x, v.y

def colidir(ball, p):
    # verifica colisao da bola com player
    if not ball.form.colliderect(p.form):
        return
    
    if pygame.Vector2(ball.speed).length() >= cg.POWER_SHOT_SPEED:
        p.add_energy(cg.ENERGY_POWER_SHOT)
    
    sobre_x = min(ball.form.right, p.form.right) - max(ball.form.left, p.form.left)
    sobre_y = min(ball.form.bottom, p.form.bottom) - max(ball.form.top, p.form.top)

    
    if sobre_x < sobre_y:

       
        sounds.hit_sound.play()

        if ball.form.centerx < p.form.centerx:
            ball.position.x = p.form.left - ball.radius
            ball.speed[0] = -abs(ball.speed[0] - p.speed.x * 0.01)
        else:
            ball.position.x = p.form.right
            ball.speed[0] = abs(ball.speed[0] + p.speed.x * 0.01)
    else:
        # batida em cima ou embaixo da barra
        
        sounds.hit_sound.play()

        if ball.form.centery < p.form.centery:
            ball.position.y = p.form.top - ball.radius
            ball.speed[1] = -abs(ball.speed[1] - p.speed.y * 0.01)
        else:
            ball.position.y = p.form.bottom
            ball.speed[1] = abs(ball.speed[1] + p.speed.y * 0.01)
            
    limit_speed(ball)
            
def who_win(player1, player2, max_points):
    if (player1.score >= player2.score + 2) and max(player1.score, player2.score) >= max_points:
        return player1.nome
    elif (player2.score >= player1.score + 2) and max(player1.score, player2.score) >= max_points:
        return player2.nome
    
    return False


class Laser:
    SPEED = 900
    SPIN_SPEED = 720
    HITBOX = {'ball': (14, 14, 12), 'push': (28, 28, 0)}

    def __init__(self, owner, kind, target, spread_deg, delay=0.0):
        self.owner = owner
        self.kind = kind                  
        self.target = target
        self.spread = spread_deg
        self.delay = delay                
        self.forward = 1 if owner.is_player1 else -1
        self.pos = pygame.Vector2(0, 0)
        self.dir = None         
        self.rect = pygame.Rect(0, 0, *Laser.HITBOX[kind][:2])
        self.images = []
        self.spin = 0.0
        self.color = (255, 0, 255) if kind == 'push' else (0, 255, 120)

    def target_velocity(self):
        if self.kind == 'push':
            return pygame.Vector2(self.target.speed)
        return pygame.Vector2(self.target.speed) * cg.FPS   # bola: px/frame -> px/s

    def predict_point(self):
        target_pos = pygame.Vector2(self.target.form.center)
        vel = self.target_velocity()
        future = target_pos.copy()
        for _ in range(3):
            t = min((future - self.pos).length() / self.SPEED, 0.4)
            future = target_pos + vel * t
        return future

    def launch(self):
        self.pos = pygame.Vector2(self.owner.form.center)
        d = self.predict_point() - self.pos

        if d.length() == 0 or d.normalize().x * self.forward < 0.1:
            d = pygame.Vector2(self.forward, 0)

        self.dir = d.normalize().rotate(random.uniform(-self.spread, self.spread))
        self.build_images()

    def build_images(self):
        if self.kind == 'push':
            self.images = [spt.push_proj]     # a banana gira no draw
        else:
            ang = math.degrees(math.atan2(-self.dir.y, self.dir.x))
            self.images = [pygame.transform.rotate(spt.laser_bolt, ang - 90)]

    def update(self, dt):
        if self.dir is None:
            self.delay -= dt
            if self.delay > 0:
                return
            self.launch()
        self.pos += self.dir * self.SPEED * dt
        if self.kind == 'push':
            # gira "rolando" para a frente: horário indo para a direita, anti-horário para a esquerda
            self.spin = (self.spin - self.forward * self.SPIN_SPEED * dt) % 360
        w, h, ahead = Laser.HITBOX[self.kind]
        self.rect.size = (w, h)
        self.rect.center = (round(self.pos.x + self.dir.x * ahead),
                            round(self.pos.y + self.dir.y * ahead))

    def draw(self, screen):
        img = self.images[0]
        if self.kind == 'push':
            img = pygame.transform.rotate(img, self.spin)
        screen.blit(img, img.get_rect(center=(round(self.pos.x), round(self.pos.y))))
        if cg.DEBUG_HITBOX:
            pygame.draw.rect(screen, (255, 255, 255), self.rect, 1)

    def off_screen(self):
        return (self.pos.x < -50 or self.pos.x > cg.LARGURA + 50
                or self.pos.y < 50 or self.pos.y > cg.ALTURA)

class Smoke:
    LIFE = 0.55     # duração total, em segundos
    GROW = 0.2      # fração da vida gasta crescendo

    def __init__(self, x, y, image, max_scale, delay=0.0):
        self.pos = pygame.Vector2(x, y)
        self.image = image
        self.max_scale = max_scale
        self.t = -delay          # negativo = ainda esperando para aparecer

    def update(self, dt):
        self.t += dt

    def done(self):
        return self.t >= self.LIFE

    def draw(self, screen):
        if self.t < 0:
            return
        p = self.t / self.LIFE
        if p < self.GROW:
            q = p / self.GROW
            q = 1 - (1 - q) ** 2                 # começa rápido e vai freando
            scale = 0.3 + (self.max_scale - 0.3) * q
            alpha = 255
        else:
            q = (p - self.GROW) / (1 - self.GROW)
            scale = self.max_scale * (1 - 0.5 * q)   # encolhe até a metade
            alpha = int(255 * (1 - q))               # e some

        w = max(1, int(self.image.get_width() * scale))
        h = max(1, int(self.image.get_height() * scale))
        img = pygame.transform.scale(self.image, (w, h))
        img.set_alpha(alpha)
        screen.blit(img, img.get_rect(center=(round(self.pos.x), round(self.pos.y))))


def spawn_smoke(x, y):
    frames = random.sample(spt.smoke_frames, len(spt.smoke_frames))
    for i, img in enumerate(frames):
        ox, oy = random.randint(-12, 12), random.randint(-12, 12)
        smokes.append(Smoke(x + ox, y + oy, img, random.uniform(1.8, 2.6), delay=i * 0.05))


def update_smokes(dt):
    for s in smokes[:]:
        s.update(dt)
        s.draw(screen)
        if s.done():
            smokes.remove(s)
            
SPECIALS = ['Freeze_enemy', 'Big_bar', 'Push_laser', 'Ball_lasers']

SPECIAL_INFO = {
    'Freeze_enemy': ('CONGELAR', (0, 255, 255)),
    'Big_bar':      ('BARRA GRANDE', (255, 165, 0)),
    'Push_laser':   ('EMPURRA', (255, 0, 255)),
    'Ball_lasers':  ('DARDOS', (0, 255, 120)),
}

small_font = pygame.font.SysFont('consolas,dejavusansmono,liberationmono,monospace', 16)

def roll_special(p, avoid=None):
    opcoes = [s for s in SPECIALS if s != p.next_special and s != avoid]
    p.next_special = random.choice(opcoes)

def activate_special(p):
    enemy = player2 if p is player1 else player1
    special = p.next_special
    p.energy = 0
    
    match special:
        case 'Freeze_enemy':
            enemy.frozen_timer = 1.5
        case 'Big_bar':
            p.big_timer = 5.0
        case 'Push_laser':
            lasers.append(Laser(p, 'push', enemy, cg.LASER_SPREAD_PUSH))
        case 'Ball_lasers':
            for i in range(3):
                lasers.append(Laser(p, 'ball', main_ball, cg.LASER_SPREAD_BALL, delay=i * 0.25))

    roll_special(p)
    
                
def update_lasers(dt):
    for laser in lasers[:]:
        laser.update(dt)
        if laser.dir is None:      # ainda esperando para sair
            continue

        laser.draw(screen)
        enemy = player2 if laser.owner is player1 else player1
        hit = False

        if laser.kind == 'push':
            if laser.rect.colliderect(enemy.form):
                back = -1 if enemy.is_player1 else 1
                vertical = 1 if laser.rect.centery < enemy.form.centery else -1
                enemy.push(pygame.Vector2(back * 800, vertical * 1000), 0.15)
                sounds.ball_explosion_sound.play()
                spawn_smoke(*laser.rect.center)
                hit = True
        else:
            for b in balls_in_game:
                if laser.rect.colliderect(b.form):
                    nova_vel = min(pygame.Vector2(b.speed).length() * 1.2, cg.MAX_BALL_SPEED)
                    nova_dir = laser.dir.rotate(random.uniform(-20, 20))
                    b.speed[0] = nova_dir.x * nova_vel
                    b.speed[1] = nova_dir.y * nova_vel
                    sounds.gold_knife_sound.play()
                    hit = True
                    break

        if hit or laser.off_screen():
            lasers.remove(laser)
            
def draw_energy(screen, p, x):
    w, h, y = 200, 14, 8
    pygame.draw.rect(screen, (60, 60, 60), (x, y, w, h))
    cor = (255, 215, 0) if p.special_ready else (0, 200, 255)
    pygame.draw.rect(screen, cor, (x, y, int(w * p.energy / p.energy_max), h))
    pygame.draw.rect(screen, (255, 255, 255), (x, y, w, h), 2)

    nome, cor_poder = SPECIAL_INFO[p.next_special]
    if p.special_ready:
        texto = f'{nome}'
        cor_texto = cor_poder
    else:
        texto = nome
        cor_texto = (140, 140, 140)

    screen.blit(small_font.render(texto, True, cor_texto), (x, y + h + 4))

def draw_other_things(screen, player1, player2):

    screen.blit(font.render(f'{player2.score}', True, (255,255,255)), [(cg.LARGURA//2)+30, 15])
    screen.blit(font.render(f'{player1.score}', True, (255,255,255)), [(cg.LARGURA//2)-40, 15])
    screen.blit(font.render(f'{player2.nome}', True, (255,255,255)), [(cg.LARGURA//2)+150, 15])
    screen.blit(font.render(f'{player1.nome}', True, (255,255,255)), [(cg.LARGURA//2)-370, 15])
    pygame.draw.rect(screen, (242, 133, 0), ((cg.LARGURA//2)-380, 8, 230, 40), 3)
    pygame.draw.rect(screen, (0, 100, 255), ((cg.LARGURA//2)+140, 8, 230, 40), 3)
    
    draw_energy(screen, player1, 20)
    draw_energy(screen, player2, cg.LARGURA - 220)

while running:

    menu_option = menu.run()

    
    ball = Ball(cg.BOLA_POS_INICIAL, cg.TELA, cg.BOLA_TAMANHO)
    player1 = player(menu.nome1,cg.JOGADOR_TAMANHO, cg.JOGADOR1_POS, cg.TELA)
    player2 = player(menu.nome2,cg.JOGADOR_TAMANHO, cg.JOGADOR2_POS, cg.TELA, is_player1=False)

    roll_special(player1)
    roll_special(player2, player1.next_special)

    players = [player1, player2]
    balls_in_game=[ball]
    main_ball=balls_in_game[0]
    possible_powers=['Fast_ball','Lock_player1','Lock_player2','Small_ball','Small_player1','Small_player2', 'Many_balls','Big_ball',
                     'Extra_bar1', 'Extra_bar2', 'Random_direction', 'Atention_bar1','Atention_bar2']
    powers_in_game={}
    power_targets = {}
    extra_bars=[]
    atention_bars=[]
    PlayerPower.players_with_lock_debuff.clear()
    PlayerPower.players_small_debuff.clear()
    lasers = []

    max_points = 0

    wait_time = random.choice([3000,4000,5000]) 
    inicial_time = pygame.time.get_ticks()

    if menu_option == "melhor de 5":
        max_points = 5
        
    elif menu_option == "melhor de 10":
        max_points = 10
        
    elif menu_option == "partida infinita":
        max_points = -1
        
    elif menu_option == 'sair':
        running = False

    
    while max_points != 0:
    
        class Power:
           
            @staticmethod
            def select_power(power_type,activate):
                match power_type:
                    case 'Fast_ball':
                        if activate:
                            power_targets['Fast_ball'] = main_ball
                            GeneralPower.speed_ball(main_ball)
                        else:
                            b = power_targets.pop('Fast_ball', None)
                            if b:
                                b.speed[0] /= 2
                                b.speed[1] /= 2
                                b.color = (255, 255, 255)
                                main_ball.quick=False

                    case 'Small_ball':
                        if activate:
                            power_targets['Small_ball'] = main_ball
                            GeneralPower.small_ball(main_ball)
                        else:
                            b = power_targets.pop('Small_ball', None)
                            if b:
                                b.radius = cg.BOLA_TAMANHO
                                main_ball.small=False

                    case 'Big_ball':
                        if activate:
                            sounds.bigball.play()
                            GeneralPower.big_ball(main_ball)
                        else:
                            main_ball.radius=cg.BOLA_TAMANHO
                            main_ball.big=False

                    case 'Many_balls':
                        if activate:
                            
                            sounds.ball_explosion_sound.play()
                            plus_balls=GeneralPower.many_balls()
                            for _ in range(plus_balls):
                                balls_in_game.append(Ball((main_ball.position.x, main_ball.position.y), cg.TELA, cg.BOLA_TAMANHO))
                                balls_in_game[-1].radius=main_ball.radius
                                balls_in_game[-1].color=main_ball.color
                                extra_ball_speed=[0.5,-0.5,1,-1,2,-2,3,-3]
                                balls_in_game[-1].speed=[random.choice(extra_ball_speed), random.choice(extra_ball_speed)]           
                        else:
                            pass

                    case 'Atention_bar1' | 'Atention_bar2':
                        if activate:
                            atention_bars.append(GeneralPower.extra_bar_atention())
                        else:
                            atention_bars.pop(0)
                            
                    case 'Small_player1' | 'Small_player2':
                        if activate:
                            sounds.small_sound.play()
                            PlayerPower.small_player(player1, player2)
                        else:
                            if PlayerPower.players_small_debuff:
                                PlayerPower.players_small_debuff[0].height=cg.JOGADOR_TAMANHO
                                PlayerPower.players_small_debuff.pop(0).small=False
                            
                    case 'Lock_player1' | 'Lock_player2':
                        if activate:
                            sounds.lock_sound.play()
                            PlayerPower.lock_player(player1, player2)
                        else:
                            if PlayerPower.players_with_lock_debuff:
                                PlayerPower.players_with_lock_debuff.pop(0).free=True

                    case 'Extra_bar1' | 'Extra_bar2':
                        if activate:
                            extra_bars.append((PlayerPower.extra_bar(player1, player2)))
                        else:
                            extra_bars.pop(0)

                    case 'Random_direction':
                        if activate:
                            sounds.stop_ball_sound.play()
                            GeneralPower.random_direction(main_ball)
                        else:
                            sounds.random_direction_sound.play()
                            main_ball.speed=[random.choice(random_direction_speeds), random.choice(random_direction_speeds)]
                        
            @staticmethod
            def manage_powers(power_type):
                match power_type:
                    case 'Fast_ball':
                        b = power_targets.get('Fast_ball')
                        if b:
                            b.color = (255, 255, 0)
                    case 'Lock_player1' | 'Lock_player2':
                        for player_locked in PlayerPower.players_with_lock_debuff:
                            pygame.draw.line(screen, (255,100,100), (player_locked.form.centerx-2, cg.ALTURA), (player_locked.form.centerx-2, 50), 2)
                            pygame.draw.line(screen, (255,0,0), (player_locked.form.centerx, cg.ALTURA), (player_locked.form.centerx, 50), 3)
                            pygame.draw.line(screen, (255,100,100), (player_locked.form.centerx+2, cg.ALTURA), (player_locked.form.centerx+2, 50), 2)


                    case 'Extra_bar1' | 'Extra_bar2':
                        now = pygame.time.get_ticks()
                        for extra in extra_bars:
                            screen.blit(spt.save_bar, (extra.form.x, extra.form.y))
                            if extra.form.top < 50 or extra.form.bottom > 720:
                                extra.speed *= -1

                            extra.form.y += extra.speed

                            if main_ball.form.colliderect(extra.form) and now - getattr(extra, 'last_hit', 0) > 300:
                                extra.last_hit = now
                                sounds.save_sound.play()
                                main_ball.speed=[main_ball.speed[0]*-1, main_ball.speed[1]*-1]
                                owner = player1 if extra.form.centerx < cg.LARGURA // 2 else player2
                                owner.add_energy(cg.ENERGY_BAR_SAVE)

                    case 'Atention_bar1' | 'Atention_bar2':
                        for atention_bar in atention_bars:
                            screen.blit(spt.atention_extra_bar, (atention_bar.form.x, atention_bar.form.y))
                            if atention_bar.form.left < 0 or atention_bar.form.right > 1280:
                                atention_bar.speed *= -1

                            atention_bar.form.x += atention_bar.speed

                            if main_ball.form.colliderect(atention_bar.form):
                                sounds.atention.play()
                                main_ball.speed=[0, 0]

                    case 'Random_direction':
                        
                        pygame.draw.circle(screen, (0,200, 255), (main_ball.form.centerx, main_ball.form.centery), main_ball.radius//2+3, 40)
                        

                        
        dt = clock.tick(cg.FPS) / 1000

        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                for p in players:
                    if event.key == p.k_special and p.special_ready:
                        activate_special(p)
                        
            if event.type == pygame.QUIT:
                max_points = 0
                running = False
                    
        
        screen.blit(campo, (0, 0))

        if game_on:

            actual_time = pygame.time.get_ticks()

            if actual_time - inicial_time >= wait_time:
                available_powers = [
                    power for power in possible_powers
                    if power not in powers_in_game
                    and EXCLUSIVE.get(power) not in powers_in_game
                ] if len(powers_in_game) < cg.MAX_POWERS else []

                if available_powers:
                    new_power = random.choice(available_powers)
                    Power.select_power(new_power, True)
                    powers_in_game[new_power] = actual_time

                inicial_time = actual_time
                wait_time = random.choice([2000, 3000, 4000, 5000])

        screen.blit(pick_bar(player1, spt.bar_orange, spt.small_bar_orange, big_bar_orange), (player1.position.x, player1.position.y))
        
        screen.blit(pick_bar(player2, spt.bar_blue, spt.small_bar_blue, big_bar_blue), (player2.position.x, player2.position.y))

        for p in players:
            if p.frozen_timer > 0:
                pygame.draw.rect(screen, (0, 255, 255), p.form, 2)

        for power, start_time in list(powers_in_game.items()):
            Power.manage_powers(power)
            if actual_time - start_time >= duration_power:
                Power.select_power(power, False)

                del powers_in_game[power]


        for p in players:  
            p.update(dt, screen)

        
        second_count=pygame.time.get_ticks()


        for ball in balls_in_game[:]:
            
            if game_on:
                passos = max(1, math.ceil(pygame.Vector2(ball.speed).length() / cg.MAX_STEP))
                
                for _ in range(passos):
                    
                    ball.move(1 / passos)
                    if ball is main_ball:
                        for p in players:
                            colidir(ball, p)
                            
                    else:
                        ball.move()
                        
                ball.animation_ball(screen)
                
                if ball==main_ball:
                    if scored(ball, player1, player2):
                        sounds.point_sound.play()
                        balls_in_game.remove(ball)
                        balls_in_game.append(Ball(cg.BOLA_POS_INICIAL, cg.TELA, cg.BOLA_TAMANHO))
                        main_ball=balls_in_game[-1]
                        ball.quik=False
                        ball.small=False
                        ball.big=False
                
                    
                else:
                    if false_scored_extra_balls(ball):
                        balls_in_game.remove(ball)
                    
            else:
                screen.blit(font_count.render(f'{countage[index]}', True, (255,255,255)), [(cg.LARGURA//2)-45, (cg.ALTURA//2)-60])

                if second_count - first_count >= count:
                    if index==2:
                        sounds.c1.play()
                    else:
                        sounds.c23.play()
                    index+=1
                    first_count=second_count

                if index>2:
                    game_on=True
                    


        update_lasers(dt)
        update_smokes(dt)
        keys = pygame.key.get_pressed()
        winner = who_win(player1, player2, max_points)
        
        if (winner != False and max_points > 0):
            it_is_over = Game_over(screen, clock, winner)
            it_is_over.run()
            player1.score = 0
            player2.score = 0
            max_points = 0
            game_on=False
            index=-1
            
        if keys[pygame.K_ESCAPE]:
            it_is_over = Game_over(screen, clock, winner)
            it_is_over.run()
            player1.score = 0
            player2.score = 0
            max_points = 0
            game_on=False
            index=-1
            
    
        draw_other_things(screen, player1, player2)

        
        pygame.display.flip()


pygame.quit()