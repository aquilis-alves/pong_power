import pygame

def criar_campo(largura, altura, topo=50, margem=20,
                cor_fundo=(0,0,60), cor_linha=(60, 60, 60), espessura=3):
    surf = pygame.Surface((largura, altura))
    surf.fill(cor_fundo)

    # área do campo (topo=50 deixa espaço para placar/HUD, igual ao limite do player)
    campo = pygame.Rect(margem, topo, largura - 2 * margem, altura - topo - margem)

    # escala: o campo real tem 105 x 68 metros
    ex = campo.width / 105
    ey = campo.height / 68

    def retangulo(rect):
        pygame.draw.rect(surf, cor_linha, rect, espessura)

    # linhas externas e linha do meio
    retangulo(campo)
    pygame.draw.line(surf, cor_linha, (campo.centerx, campo.top),
                     (campo.centerx, campo.bottom), espessura)

    # círculo central e marca do centro
    pygame.draw.circle(surf, cor_linha, campo.center, int(9.15 * ey), espessura)
    pygame.draw.circle(surf, cor_linha, campo.center, 4)

    # grande área (16,5 x 40,32) e pequena área (5,5 x 18,32), nos dois lados
    for lado in ("esq", "dir"):
        for prof, larg in ((16.5, 40.32), (5.5, 18.32)):
            w, h = prof * ex, larg * ey
            x = campo.left if lado == "esq" else campo.right - w
            retangulo(pygame.Rect(x, campo.centery - h / 2, w, h))

        # marca do pênalti (11 m da linha de fundo)
        px = campo.left + 11 * ex if lado == "esq" else campo.right - 11 * ex
        pygame.draw.circle(surf, cor_linha, (px, campo.centery), 3)

    return surf