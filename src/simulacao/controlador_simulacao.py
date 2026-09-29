from src import config

from src.ambiente.gerador_ambiente import GeradorAmbiente
from src.simulacao.metricas import Metricas

class ControladorSimulacao:
    def __init__(self, lista_de_pares_ambiente_agente, velocidade_inicial):
        self.agentes_ativos = lista_de_pares_ambiente_agente
        self.esta_pausado = True
        self.velocidade_atual = velocidade_inicial
        self.tempo_acumulado = 0
        self.metricas = Metricas()

    def iniciar_nova_configuracao(self):
        configuracao = GeradorAmbiente.gerar_configuracao(
            config.LINHAS_TABULEIRO,
            config.COLUNAS_TABULEIRO,
            config.PROBABILIDADE_SUJEIRA_INICIAL,
            config.PROBABILIDADE_OBSTACULO_INICIAL
        )

        for ambiente, agente in self.agentes_ativos:
            ambiente.definir_configuracao_inicial(
                configuracao.mapa_sujeira,
                configuracao.mapa_obstaculos,
                configuracao.posicao_inicial_agente
            )
            agente.reiniciar()

        self.esta_pausado = True
        self.tempo_acumulado = 0

    def alterar_play_pause(self):
        self.esta_pausado = not self.esta_pausado

    def definir_velocidade(self, nova_velocidade):
        self.velocidade_atual = nova_velocidade

    def atualizar(self, delta_time):
        if self.esta_pausado:
            return
        self.tempo_acumulado += delta_time
        intervalo_entre_passos = 1 / self.velocidade_atual

        while self.tempo_acumulado >= intervalo_entre_passos:
            self.executar_um_passo_para_todos_os_agentes()
            self.tempo_acumulado -= intervalo_entre_passos

    def executar_um_passo_para_todos_os_agentes(self):
        for ambiente, agente in self.agentes_ativos:
            if ambiente.passo_atual >= ambiente.tempo_vida_maximo:
                continue
            percepcao = ambiente.gerar_percepcao()
            acao = agente.escolher_acao(percepcao)
            resultado = ambiente.executar_acao(acao)
            agente.registrar_log(
                ambiente.passo_atual,
                acao,
                resultado.pontos_ganhos_no_passo
            )

            if resultado.simulacao_terminou:
                self.metricas.registrar_pontuacao_final(
                    agente.tipo,
                    resultado.pontuacao_total_atual
                )

    def obter_estado_visual(self, indice_agente):
        ambiente, agente = self.agentes_ativos[indice_agente]
        return ambiente.obter_estado_visual()

    def obter_pontuacao_atual(self, indice_agente):
        ambiente, agente = self.agentes_ativos[indice_agente]
        return ambiente.pontuacao_total
    
    def obter_log(self, indice_agente):
        ambiente, agente = self.agentes_ativos[indice_agente]
        return ambiente.historico_de_eventos