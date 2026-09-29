import pygame

from src import config
from src.interface.componentes.fonte import (
    desenhar_texto_centralizado,
    tamanho_texto
)
from src.interface.componentes.fonte import desenhar_texto_centralizado
from src.utils.cores import COR_BOTAO_NORMAL, COR_TEXTO_PADRAO


class SeletorVelocidade:
    def __init__(self, posicao, ao_mudar):
        self.opcoes = config.VELOCIDADES_DISPONIVEIS

        nomes_opcoes = list(self.opcoes.keys())

        velocidade_padrao = config.VELOCIDADE_PADRAO

        self.indice_opcao_atual = nomes_opcoes.index(
            self._encontrar_nome_da_velocidade(velocidade_padrao)
        )

        self.area_retangular = self.calcular_retangulo(posicao)
        self.funcao_ao_mudar = ao_mudar

    def _encontrar_nome_da_velocidade(self, velocidade):
        for nome, valor in self.opcoes.items():
            if valor == velocidade:
                return nome

        raise ValueError(
            f"Velocidade {velocidade} não encontrada."
        )

    def calcular_retangulo(self, posicao):
        nomes_opcoes = list(self.opcoes.keys())

        textos = [
            "Velocidade: " + nome.capitalize()
            for nome in nomes_opcoes
        ]

        larguras = [
            tamanho_texto(texto, escala=1)[0]
            for texto in textos
        ]

        largura = max(larguras) + 8
        altura = tamanho_texto(textos[0], escala=1)[1] + 4

        return pygame.Rect(
            posicao[0],
            posicao[1],
            largura,
            altura
        )

    def tratar_evento(self, evento):
        if evento.type == pygame.MOUSEBUTTONDOWN:
            if self.area_retangular.collidepoint(evento.pos):

                nomes_opcoes = list(self.opcoes.keys())

                self.indice_opcao_atual = (
                    self.indice_opcao_atual + 1
                ) % len(nomes_opcoes)

                nome_opcao = nomes_opcoes[self.indice_opcao_atual]

                nova_velocidade = self.opcoes[nome_opcao]

                self.funcao_ao_mudar(nova_velocidade)

    def desenhar(self, janela):
        nomes_opcoes = list(self.opcoes.keys())

        nome_opcao = nomes_opcoes[self.indice_opcao_atual]

        rotulo = nome_opcao.capitalize()

        pygame.draw.rect(
            janela,
            COR_BOTAO_NORMAL,
            self.area_retangular
        )

        desenhar_texto_centralizado(
            janela,
            "Velocidade: " + rotulo,
            self.area_retangular,
            COR_TEXTO_PADRAO,
            escala=1
        )