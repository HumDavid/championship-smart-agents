import pygame

from src.interface.componentes.fonte import desenhar_texto, tamanho_texto
from src.utils.cores import COR_TEXTO_PONTOS_POSITIVOS, COR_TEXTO_PONTOS_NEGATIVOS

class PainelPontuacao:
    def __init__(self, titulo, cor, area):
        self.titulo = titulo
        self.cor_tema = cor
        self.area_retangular = area
        self.pontuacao_atual = 0

    def atualizar_pontuacao(self, nova_pontuacao):
        self.pontuacao_atual = nova_pontuacao

    def desenhar(self, janela):
        if self.pontuacao_atual >= 0:
            cor_pontuacao = COR_TEXTO_PONTOS_POSITIVOS
        else:
            cor_pontuacao = COR_TEXTO_PONTOS_NEGATIVOS
        texto_pontuacao = f"Pontos: {self.pontuacao_atual}"

        desenhar_texto(
            janela,
            self.titulo,
            self.area_retangular.left,
            self.area_retangular.top,
            escala=1,
            cor=self.cor_tema
        )

        largura_texto, altura_texto = tamanho_texto(texto_pontuacao, escala=1)

        x_pontuacao = (self.area_retangular.right - largura_texto)
        y_pontuacao = (self.area_retangular.top - altura_texto) // 2

        desenhar_texto(
            janela,
            texto_pontuacao,
            x_pontuacao,
            y_pontuacao,
            escala=1,
            cor=cor_pontuacao
        )