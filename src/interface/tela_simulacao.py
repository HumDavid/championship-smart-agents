import pygame

from src import config

from src.ambiente.ambiente import Ambiente
from src.agentes.agente_reativo_simples import AgenteReativoSimples
from src.agentes.agente_reativo_baseado_modelo import AgenteReativoBaseadoEmModelo
from src.simulacao.controlador_simulacao import ControladorSimulacao

from src.interface.componentes.botao import Botao
from src.interface.componentes.painel_pontuacao import PainelPontuacao
from src.interface.componentes.painel_log import PainelLog
from src.interface.componentes.tabuleiro_visual import TabuleiroVisual
from src.interface.componentes.seletor_velocidade import SeletorVelocidade

from src.utils.constantes import TelaID, TipoAgente
from src.utils.cores import COR_MODELO_RS, COR_MODELO_RBM

class BlocoModelo:
    def __init__(self):
        self.indice_agente = None
        self.tipo_agente = None
        self.cor_tema = None
        self.painel_pontuacao = None
        self.painel_log = None
        self.tabuleiro_visual = None
        self.botao_play_pause = None
        self.seletor_velocidade = None

class TelaSimulacao:
    def __init__(self, gerenciador, modo):
        self.gerenciador = gerenciador
        self.modo = modo
        self.controlador = None
        self.blocos_de_interface = []

        self.botao_voltar_ao_menu = Botao(
            texto="Voltar",
            posicao=(4, 4),
            ao_clicar=self.voltar_ao_menu
        )

    def ao_entrar(self):

        lista_ambiente_agente = []

        if (
            self.modo == TelaID.SIMULACAO_DOIS_MODELOS
            or self.modo == TelaID.SIMULACAO_APENAS_RS
        ):
            ambiente_rs = Ambiente(
                config.LINHAS_TABULEIRO,
                config.COLUNAS_TABULEIRO,
                config.MEDIDA_DESEMPENHO_PADRAO,
                config.TEMPO_VIDA_MAXIMO
            )

            agente_rs = AgenteReativoSimples()

            lista_ambiente_agente.append(
                (ambiente_rs, agente_rs)
            )

        if (
            self.modo == TelaID.SIMULACAO_DOIS_MODELOS
            or self.modo == TelaID.SIMULACAO_APENAS_RBM
        ):
            ambiente_rbm = Ambiente(
                config.LINHAS_TABULEIRO,
                config.COLUNAS_TABULEIRO,
                config.MEDIDA_DESEMPENHO_PADRAO,
                config.TEMPO_VIDA_MAXIMO
            )

            agente_rbm = AgenteReativoBaseadoEmModelo()

            lista_ambiente_agente.append(
                (ambiente_rbm, agente_rbm)
            )

        self.controlador = ControladorSimulacao(
            lista_ambiente_agente,
            config.VELOCIDADE_PADRAO
        )

        self.controlador.iniciar_nova_configuracao()

        self.blocos_de_interface = self.montar_blocos_de_interface(
            lista_ambiente_agente
        )

    def montar_blocos_de_interface(self, lista_ambiente_agente):

        blocos = []
        quantidade = len(lista_ambiente_agente)

        for indice in range(quantidade):

            ambiente, agente = lista_ambiente_agente[indice]

            if agente.tipo == TipoAgente.REATIVO_SIMPLES:
                cor = COR_MODELO_RS
            else:
                cor = COR_MODELO_RBM

            area_esquerda = self.calcular_area_bloco_esquerdo(
                indice,
                quantidade
            )

            area_tabuleiro = self.calcular_area_tabuleiro(
                indice,
                quantidade
            )

            bloco = BlocoModelo()

            bloco.indice_agente = indice
            bloco.tipo_agente = agente.tipo
            bloco.cor_tema = cor

            bloco.painel_pontuacao = PainelPontuacao(
                titulo=agente.nome,
                cor=cor,
                area=pygame.Rect(
                    area_esquerda.left,
                    area_esquerda.top,
                    area_esquerda.width,
                    15
                )
            )

            area_log = pygame.Rect(
                area_esquerda.left,
                area_tabuleiro.bottom + 3,
                area_esquerda.width,
                area_esquerda.bottom
                - (area_tabuleiro.bottom + 3)
                - 25
            )

            bloco.painel_log = PainelLog(
                cor=cor,
                area=area_log
            )

            bloco.tabuleiro_visual = TabuleiroVisual(
                area=area_tabuleiro,
                cor_destaque=cor
            )

            bloco.botao_play_pause = Botao(
                texto="Play Or Pause",
                posicao=(
                    area_esquerda.left,
                    area_esquerda.bottom - 20
                ),
                ao_clicar=self.controlador.alterar_play_pause
            )

            x_velocidade = (
                bloco.botao_play_pause.area_triangular.right + 4
            )

            bloco.seletor_velocidade = SeletorVelocidade(
                posicao=(
                    x_velocidade,
                    area_esquerda.bottom - 20
                ),
                ao_mudar=self.controlador.definir_velocidade
            )

            blocos.append(bloco)

        return blocos

    def calcular_area_bloco_esquerdo(self, indice, quantidade):

        margem = 4
        espacamento = 4

        largura_disponivel = config.LARGURA_JANELA - (2 * margem)

        if quantidade == 1:
            largura = largura_disponivel
            x = margem
        else:
            largura = (
                largura_disponivel - espacamento
            ) // 2

            x = margem + indice * (largura + espacamento)

        y = 25
        altura = config.ALTURA_JANELA - y - margem

        return pygame.Rect(
            x,
            y,
            largura,
            altura
        )

    def calcular_area_tabuleiro(self, indice, quantidade):
        area_bloco = self.calcular_area_bloco_esquerdo(
            indice,
            quantidade
        )

        margem = 3

        if quantidade == 1:
            tamanho = min(
                area_bloco.width - 2 * margem,
                area_bloco.height - 75
            )
        else:
            tamanho = min(
                area_bloco.width - 2 * margem,
                area_bloco.height - 45
            )

        x = area_bloco.centerx - tamanho // 2
        y = area_bloco.top + 20

        return pygame.Rect(
            x,
            y,
            tamanho,
            tamanho
        )

    def tratar_evento(self, evento):

        self.botao_voltar_ao_menu.tratar_evento(evento)

        for bloco in self.blocos_de_interface:

            bloco.botao_play_pause.tratar_evento(evento)

            bloco.seletor_velocidade.tratar_evento(evento)

            bloco.painel_log.tratar_evento(evento)

    def atualizar(self, delta_tempo):

        self.controlador.atualizar(delta_tempo)

        for bloco in self.blocos_de_interface:

            estado_visual = self.controlador.obter_estado_visual(
                bloco.indice_agente
            )

            pontuacao = self.controlador.obter_pontuacao_atual(
                bloco.indice_agente
            )

            log = self.controlador.obter_log(
                bloco.indice_agente
            )

            bloco.tabuleiro_visual.atualizar_estado(
                estado_visual
            )

            bloco.painel_pontuacao.atualizar_pontuacao(
                pontuacao
            )

            bloco.painel_log.atualizar_linhas(
                log
            )

    def desenhar(self, janela):

        self.botao_voltar_ao_menu.desenhar(janela)

        for bloco in self.blocos_de_interface:

            bloco.painel_pontuacao.desenhar(janela)

            bloco.painel_log.desenhar(janela)

            bloco.tabuleiro_visual.desenhar(janela)

            bloco.botao_play_pause.desenhar(janela)

            bloco.seletor_velocidade.desenhar(janela)

    def voltar_ao_menu(self):

        self.gerenciador.trocar_para(
            TelaID.MENU
        )