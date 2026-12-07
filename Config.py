class Config:
    # Tela
    LARGURA = 1280
    ALTURA = 720
    TELA = (LARGURA, ALTURA)
    FPS = 120
    COR_FUNDO = 'black'

    # Bola
    BOLA_TAMANHO = 30
    BOLA_POS_INICIAL = (LARGURA // 2, ALTURA // 2)

    # Jogadores
    JOGADOR_TAMANHO = 100
    MARGEM_JOGADOR = 50        
    JOGADOR1_POS = (MARGEM_JOGADOR, ALTURA // 2)
    JOGADOR2_POS = (LARGURA - MARGEM_JOGADOR, ALTURA // 2)
    
    # cores
    BRANCO = (255, 255, 255)
    CINZA = (190, 190, 190)
    AMARELO = (255, 255, 0)
    AZUL=(0,50,190)
    BLACK=(0,0,0)
    
    # poderes
    ENERGY_GOAL = 3
    ENERGY_BAR_SAVE = 2
    ENERGY_POWER_SHOT = 2
    POWER_SHOT_SPEED = 5
    MAX_BALL_SPEED = 10
    MAX_STEP = 6
    MAX_POWERS = 3
    LASER_SPREAD_PUSH = 4
    LASER_SPREAD_BALL = 4
    DEBUG_HITBOX = False
    
    # effects volume
    EFFECTS_VOLUME = 0.3
    
    # velocidade da bola
    