import pygame

from src.interface.componentes.fonte import tamanho_texto, desenhar_texto_centralizado
from src import config

COR_BOTAO_NORMAL = (80, 80, 80)
COR_BOTAO_HOVER = (120, 120, 120)
COR_TEXTO_PADRAO = (255, 255, 255)

class Botao:
    def __init__(self, texto, posicao, ao_clicar, cor=COR_BOTAO_NORMAL):
        self.texto = texto
        self.area_triangular = self.calcular_retangulo(posicao, texto)
        self.cor_base = cor
        self.esta_com_mouse_encima = False
        self.funcao_ao_clicar = ao_clicar

    def calcular_retangulo(self, posicao, texto):
        largura_texto, altura_texto = tamanho_texto(texto, escala=1)
        margem_horizontal = 8
        margem_vertical = 6
        largura = largura_texto + margem_horizontal * 2
        altura = altura_texto + margem_vertical * 2

        return pygame.Rect(posicao[0], posicao[1], largura, altura)

    def tratar_evento(self, evento):
        if evento.type == pygame.MOUSEMOTION:
            self.esta_com_mouse_encima = (self.area_triangular.collidepoint(evento.pos))
        elif evento.type == pygame.MOUSEBUTTONDOWN:
            if self.area_triangular.collidepoint(evento.pos):
                self.funcao_ao_clicar()

    def desenhar(self, janela):
        if self.esta_com_mouse_encima:
            cor_desenho = COR_BOTAO_HOVER
        else:
            cor_desenho = self.cor_base

        pygame.draw.rect(janela, cor_desenho, self.area_triangular)
        desenhar_texto_centralizado(janela, self.texto, self.area_triangular, COR_TEXTO_PADRAO, escala=1)