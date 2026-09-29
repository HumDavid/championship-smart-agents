import random

from src.agentes.agente_base import AgenteBase
from src.utils.constantes import Acao, TipoAgente, TipoCelula

class AgenteReativoBaseadoEmModelo(AgenteBase):
    def __init__(self):
        super().__init__("Agente Reativo Baseado em Modelo", TipoAgente.REATIVO_BASEADO_EM_MODELO)
        self.reiniciar()

    def reiniciar(self):
        self.mapa_conhecido = {}
        self.celulas_visitadas = set()
        self.posicao_atual_conhecida = None
        self.ultima_direcao_de_exploracao = None
        self.log_de_acoes = []

    def atualizar_estado_interno(self, percepcao):
        self.posicao_atual_conhecida = percepcao.posicao
        self.celulas_visitadas.add(percepcao.posicao)

        if percepcao.esta_sujo_aqui:
            self.mapa_conhecido[percepcao.posicao] = TipoCelula.SUJA
        else:
            self.mapa_conhecido[percepcao.posicao] = TipoCelula.LIMPA

        self.registrar_vizinho(percepcao.posicao, Acao.MOVER_ESQUERDA, percepcao.obstaculo_esquerda)
        self.registrar_vizinho(percepcao.posicao, Acao.MOVER_DIREITA, percepcao.obstaculo_direita)
        self.registrar_vizinho(percepcao.posicao, Acao.MOVER_CIMA, percepcao.obstaculo_cima)
        self.registrar_vizinho(percepcao.posicao, Acao.MOVER_BAIXO, percepcao.obstaculo_baixo)

    def registrar_vizinho(self, posicao_base, direcao, eh_obstaculo):
        posicao_vizinha = self.calcular_posicao_na_direcao(posicao_base, direcao)
        if eh_obstaculo:
            self.mapa_conhecido[posicao_vizinha] = TipoCelula.OBSTACULO
        elif posicao_vizinha not in self.mapa_conhecido:
            self.mapa_conhecido[posicao_vizinha] = "DESCONHECIDO"

    def escolher_acao(self, percepcao):
        self.atualizar_estado_interno(percepcao)
        if percepcao.esta_sujo_aqui:
            acao_escolhida = Acao.ASPIRAR
            return acao_escolhida

        direcoes_candidatas = []
        direcoes = [
            Acao.MOVER_ESQUERDA,
            Acao.MOVER_DIREITA,
            Acao.MOVER_CIMA,
            Acao.MOVER_BAIXO
        ]

        for direcao in direcoes:
            posicao_vizinha = self.calcular_posicao_na_direcao(self.posicao_atual_conhecida, direcao)
            if self.mapa_conhecido.get(posicao_vizinha) != TipoCelula.OBSTACULO:
                jah_visitada = (posicao_vizinha in self.celulas_visitadas)
                direcoes_candidatas.append((direcao, jah_visitada))

        if not direcoes_candidatas:
            acao_escolhida = Acao.NAO_FAZER_NADA
            return acao_escolhida

        direcoes_nao_visitadas = [
            direcao
            for direcao, jah_visitada in direcoes_candidatas
            if not jah_visitada
        ]

        if direcoes_nao_visitadas:
            if(self.ultima_direcao_de_exploracao in direcoes_nao_visitadas):
                direcao_escolhida = (self.ultima_direcao_de_exploracao)
            else:
                direcao_escolhida = self.escolher_aleatoriamente(direcoes_nao_visitadas)
        else:
            direcao_escolhida = self.escolher_aleatoriamente([
                direcao
                for direcao, jah_visitada in direcoes_candidatas
            ])

        self.ultima_direcao_de_exploracao = direcao_escolhida
        acao_escolhida = direcao_escolhida
        return acao_escolhida
    
    def calcular_posicao_na_direcao(self, posicao_base, direcao):
        linha, coluna = posicao_base

        if direcao == Acao.MOVER_ESQUERDA:
            coluna -= 1

        elif direcao == Acao.MOVER_DIREITA:
            coluna += 1

        elif direcao == Acao.MOVER_CIMA:
            linha -= 1

        elif direcao == Acao.MOVER_BAIXO:
            linha += 1

        return (linha, coluna)
    
    def escolher_aleatoriamente(self, opcoes):
        return random.choice(opcoes)