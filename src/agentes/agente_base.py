from abc import ABC, abstractmethod

from src.utils.constantes import Acao, TipoAgente

class AgenteBase(ABC):
    def __init__(self, nome, tipo):
        self.nome = nome
        self.tipo = tipo
        self.log_de_acoes = []

    @abstractmethod
    def escolher_acao(self, percepcao):
        pass

    @abstractmethod
    def reiniciar(self):
        pass

    def registrar_log(self, passo, acao, pontos_ganhos):
        linha = f"Passo {passo}: ação = {acao}"

        if pontos_ganhos != 0:
            linha += f" (pontos: {pontos_ganhos})"

        self.log_de_acoes.append(linha)