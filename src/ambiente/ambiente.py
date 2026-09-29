from src.utils.constantes import Acao, TipoCelula
from src.config import MedidaDesempenho

from src.ambiente.celula import Celula

class Percepcao:
    def __init__(self):
        self.posicao = None
        self.esta_sujo_aqui = False
        self.obstaculo_esquerda = False
        self.obstaculo_direita = False
        self.obstaculo_cima = False
        self.obstaculo_baixo = False

class ResultadoPasso:
    def __init__(self):
        self.acao_executada = None
        self.pontos_ganhos_no_passo = 0
        self.pontuacao_total_atual = 0
        self.simulacao_terminou = False

class Ambiente:
    def __init__(self, linhas, colunas, medida_desempenho, tempo_vida_maximo):
        self.linhas = linhas
        self.colunas = colunas
        self.medida_desempenho = medida_desempenho
        self.tempo_vida_maximo = tempo_vida_maximo

        self.grade = [
            [None for _ in range(colunas)]
            for _ in range(linhas)
        ]

        self.pontuacao_total = 0
        self.passo_atual = 0
        self.posicao_agente = None
        self.historico_de_eventos = []

    def definir_configuracao_inicial(self, mapa_sujeira, mapa_obstaculos, posicao_inicial_agente):
        for linha in range(self.linhas):
            for coluna in range(self.colunas):

                if mapa_obstaculos[linha][coluna]:
                    self.grade[linha][coluna] = Celula(TipoCelula.OBSTACULO)

                elif mapa_sujeira[linha][coluna]:
                    self.grade[linha][coluna] = Celula(TipoCelula.SUJA)

                else:
                    self.grade[linha][coluna] = Celula(TipoCelula.LIMPA)

        self.posicao_agente = posicao_inicial_agente
        self.pontuacao_total = 0
        self.passo_atual = 0
        self.historico_de_eventos = []

    def gerar_percepcao(self):
        linha, coluna = self.posicao_agente

        celula_atual = self.grade[linha][coluna]

        percepcao = Percepcao()

        percepcao.posicao = self.posicao_agente
        percepcao.esta_sujo_aqui = celula_atual.esta_suja()

        percepcao.obstaculo_esquerda = (
            self.verificar_obstaculo_ou_limite(
                Acao.MOVER_ESQUERDA
            )
        )

        percepcao.obstaculo_direita = (
            self.verificar_obstaculo_ou_limite(
                Acao.MOVER_DIREITA
            )
        )

        percepcao.obstaculo_cima = (
            self.verificar_obstaculo_ou_limite(
                Acao.MOVER_CIMA
            )
        )

        percepcao.obstaculo_baixo = (
            self.verificar_obstaculo_ou_limite(
                Acao.MOVER_BAIXO
            )
        )

        return percepcao

    def executar_acao(self, acao):
        pontos_do_passo = 0

        linha, coluna = self.posicao_agente
        celula_atual = self.grade[linha][coluna]

        if acao == Acao.ASPIRAR:

            if celula_atual.esta_suja():
                celula_atual.limpar()
                pontos_do_passo += 1

        elif acao in (
            Acao.MOVER_ESQUERDA,
            Acao.MOVER_DIREITA,
            Acao.MOVER_CIMA,
            Acao.MOVER_BAIXO
        ):

            nova_posicao = self.calcular_posicao_na_direcao(
                self.posicao_agente,
                acao
            )

            if self.posicao_valida(nova_posicao):
                self.posicao_agente = nova_posicao
            else:
                nova_posicao = self.posicao_agente

            if (
                self.medida_desempenho
                == MedidaDesempenho.MEDIDA_2_COM_PENALIDADE
            ):
                pontos_do_passo -= 1

        elif acao == Acao.NAO_FAZER_NADA:
            pass

        self.pontuacao_total += pontos_do_passo
        self.passo_atual += 1

        self.registrar_no_historico(
            self.passo_atual,
            acao,
            pontos_do_passo
        )

        resultado = ResultadoPasso()

        resultado.acao_executada = acao
        resultado.pontos_ganhos_no_passo = pontos_do_passo
        resultado.pontuacao_total_atual = self.pontuacao_total
        resultado.simulacao_terminou = (
            self.passo_atual >= self.tempo_vida_maximo
        )

        return resultado

    def verificar_obstaculo_ou_limite(self, direcao):
        posicao_destino = self.calcular_posicao_na_direcao(
            self.posicao_agente,
            direcao
        )

        linha, coluna = posicao_destino

        if (
            linha < 0
            or linha >= self.linhas
            or coluna < 0
            or coluna >= self.colunas
        ):
            return True

        return self.grade[linha][coluna].eh_obstaculo()

    def obter_estado_visual(self):
        return {
            "grade": self.grade,
            "posicao_agente": self.posicao_agente
        }
        
    def calcular_posicao_na_direcao(self, posicao_atual, direcao):
        linha, coluna = posicao_atual

        if direcao == Acao.MOVER_ESQUERDA:
            coluna -= 1

        elif direcao == Acao.MOVER_DIREITA:
            coluna += 1

        elif direcao == Acao.MOVER_CIMA:
            linha -= 1

        elif direcao == Acao.MOVER_BAIXO:
            linha += 1

        return (linha, coluna)
    
    def posicao_valida(self, posicao):
        linha, coluna = posicao

        if (
            linha < 0
            or linha >= self.linhas
            or coluna < 0
            or coluna >= self.colunas
        ):
            return False

        return not self.grade[linha][coluna].eh_obstaculo()
    
    def registrar_no_historico(self, passo, acao, pontos):
        evento = {
            "passo": passo,
            "acao": acao,
            "pontos": pontos,
            "pontuacao_total": self.pontuacao_total,
            "posicao_agente": self.posicao_agente
        }

        self.historico_de_eventos.append(evento)