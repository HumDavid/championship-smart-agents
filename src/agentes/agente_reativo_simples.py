import random

from src.agentes.agente_base import AgenteBase
from src.utils.constantes import Acao, TipoAgente

class AgenteReativoSimples(AgenteBase):
    def __init__(self):
        super().__init__("Agente Reativo Simples", TipoAgente.REATIVO_SIMPLES)

    def reiniciar(self):
        self.log_de_acoes = []

    def escolher_acao(self, percepcao):
        if percepcao.esta_sujo_aqui:
            acao_escolhida = Acao.ASPIRAR
        else:
            direcoes_livres = []
            if not percepcao.obstaculo_esquerda:
                direcoes_livres.append(Acao.MOVER_ESQUERDA)
            if not percepcao.obstaculo_direita:
                direcoes_livres.append(Acao.MOVER_DIREITA)
            if not percepcao.obstaculo_cima:
                direcoes_livres.append(Acao.MOVER_CIMA)
            if not percepcao.obstaculo_baixo:
                direcoes_livres.append(Acao.MOVER_BAIXO)

            if direcoes_livres:
                acao_escolhida = random.choice(direcoes_livres)
            else:
                acao_escolhida = Acao.NAO_FAZER_NADA
        return acao_escolhida