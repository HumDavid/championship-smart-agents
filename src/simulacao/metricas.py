import math

from src.utils.constantes import TipoAgente

class Metricas:
    def __init__(self):
        self.pontuacoes_por_tipo_agente = {}
        self.pontuacoes_por_tipo_agente[TipoAgente.REATIVO_SIMPLES] = []
        self.pontuacoes_por_tipo_agente[TipoAgente.REATIVO_BASEADO_EM_MODELO] = []

    def registrar_pontuacao_final(self, tipo_agente, pontuacao):
        self.pontuacoes_por_tipo_agente[tipo_agente].append(pontuacao)

    def calcular_media(self, tipo_agente):
        lista = self.pontuacoes_por_tipo_agente[tipo_agente]

        if not lista:
            return 0

        return sum(lista) / len(lista)

    def calcular_desvio_padrao(self, tipo_agente):
        lista = self.pontuacoes_por_tipo_agente[tipo_agente]

        if not lista:
            return 0

        media = self.calcular_media(tipo_agente)

        soma_dos_quadrados = sum(
            (pontuacao - media) ** 2
            for pontuacao in lista
        )

        variancia = soma_dos_quadrados / len(lista)

        return math.sqrt(variancia)

    def exportar_para_tabela(self):
        pontuacoes_rs = self.pontuacoes_por_tipo_agente[TipoAgente.REATIVO_SIMPLES]
        pontuacoes_rbm = self.pontuacoes_por_tipo_agente[TipoAgente.REATIVO_BASEADO_EM_MODELO]

        quantidade_configuracoes = max(len(pontuacoes_rs), len(pontuacoes_rbm))

        tabela = []

        for indice in range(quantidade_configuracoes):
            pontuacoes_rs = (
                pontuacoes_rs[indice]
                if indice < len(pontuacoes_rs)
                else None
            )

            pontuacoes_rbm = (
                pontuacoes_rbm[indice]
                if indice < len(pontuacoes_rbm)
                else None
            )

            tabela.append({
                "Configuracao": indice + 1,
                "Pontuacao_RS": pontuacoes_rs,
                "Pontuacao_RBM": pontuacoes_rbm
            })
        tabela.append({
            "Configuracoes": "Media",
            "Pontuacao_RS": self.calcular_media(TipoAgente.REATIVO_SIMPLES),
            "Pontuacao_RBM": self.calcular_media(TipoAgente.REATIVO_BASEADO_EM_MODELO)
        })

        return tabela

    def reiniciar(self):
        self.pontuacoes_por_tipo_agente[TipoAgente.REATIVO_SIMPLES] = []
        self.pontuacoes_por_tipo_agente[TipoAgente.REATIVO_BASEADO_EM_MODELO] = []