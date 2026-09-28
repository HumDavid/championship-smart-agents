import random

class ConfiguracaoInicial:
    def __init__(self):
        self.mapa_sujeira = None
        self.mapa_obstaculos = None
        self.posicao_inicial_agente = None

class GeradorAmbiente:

    @staticmethod
    def gerar_configuracao(linhas, colunas, probabilidade_sujeira, probabilidade_obstaculo, semente_aleatoria=None):
        if semente_aleatoria is not None:
            random.seed(semente_aleatoria)

        mapa_obstaculos = [
            [False for _ in range(colunas)]
            for _ in range(linhas)
        ]

        mapa_sujeira = [
            [False for _ in range(colunas)]
            for _ in range(linhas)
        ]

        for linha in range(linhas):
            for coluna in range(colunas):
                if random.uniform(0, 1) < probabilidade_obstaculo:
                    mapa_obstaculos[linha][coluna] = True
                elif random.uniform(0, 1) < probabilidade_sujeira:
                    mapa_sujeira[linha][coluna] = True
        posicoes_livres = []

        for linha in range(linhas):
            for coluna in range(colunas):
                if not mapa_obstaculos[linha][coluna]:
                    posicoes_livres.append((linha, coluna))
        posicao_inicial_agente = random.choice(posicoes_livres)
        configuracao = ConfiguracaoInicial()

        configuracao.mapa_sujeira = mapa_sujeira
        configuracao.mapa_obstaculos = mapa_obstaculos
        configuracao.posicao_inicial_agente = posicao_inicial_agente

        return configuracao