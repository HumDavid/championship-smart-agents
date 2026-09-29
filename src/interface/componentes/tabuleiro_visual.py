import pygame

from src import config
from src.utils.constantes import TipoCelula
from src.utils.cores import COR_CELULA_LIMPA, COR_CELULA_SUJA, COR_OBSTACULO, COR_GRADE

class TabuleiroVisual:
    def __init__(self, area, cor_destaque):
        self.area_retangular = area
        self.cor_destaque = cor_destaque

        self.estado_visual_atual = None
        self.tamanho_da_celula = self.calcular_tamanho_da_celula(
            area,
            config.LINHAS_TABULEIRO,
            config.COLUNAS_TABULEIRO
        )

    def calcular_tamanho_da_celula(self, area, quantidade_linhas, quantidade_colunas):
        largura_celula = area.width // quantidade_colunas
        altura_celula = area.height // quantidade_linhas

        return min(largura_celula, altura_celula)

    def atualizar_estado(self, novo_estado_visual):
        self.estado_visual_atual = novo_estado_visual

    def calcular_posicao_pixel(self, linha, coluna):
        x = (self.area_retangular.left + coluna * self.tamanho_da_celula)
        y = (self.area_retangular.top + linha * self.tamanho_da_celula)

        return pygame.Rect(
            x,
            y,
            self.tamanho_da_celula,
            self.tamanho_da_celula
        )

    def desenhar(self, janela):
        if self.estado_visual_atual is None:
            return

        grade = self.estado_visual_atual["grade"]
        for linha in range(config.LINHAS_TABULEIRO):
            for coluna in range(config.COLUNAS_TABULEIRO):
                celula = grade[linha][coluna]
                posicao_pixel = self.calcular_posicao_pixel(linha, coluna)
                cor_celula = self.obter_cor_celula(celula)

                pygame.draw.rect(janela, cor_celula, posicao_pixel)
                pygame.draw.rect(janela, COR_GRADE, posicao_pixel, width=1)

        self.desenhar_agente(janela)

    def obter_cor_celula(self, celula):
        tipo = celula.tipo

        if tipo == TipoCelula.LIMPA:
            return COR_CELULA_LIMPA

        if tipo == TipoCelula.SUJA:
            return COR_CELULA_SUJA

        if tipo == TipoCelula.OBSTACULO:
            return COR_OBSTACULO

        raise ValueError(f"Tipo de célula desconhecido: {tipo}")

    def desenhar_agente(self, janela):
        posicao_agente = self.estado_visual_atual["posicao_agente"]

        linha, coluna = posicao_agente

        retangulo_celula = self.calcular_posicao_pixel(linha, coluna)
        centro = retangulo_celula.center
        raio = int(self.tamanho_da_celula * 0.35)

        pygame.draw.circle(
            janela,
            self.cor_destaque,
            centro,
            raio
        )