import pygame

from src import config

from src.interface.tela_id import TelaID

from src.interface.componentes.botao import Botao
from src.interface.componentes.fonte import desenhar_texto_centralizado

COR_MODELO_RS = (70, 120, 200)
COR_MODELO_RBM = (180, 100, 80)

COR_TEXTO_TITULO = (255, 255, 255)

class TelaMenu:
    def __init__(self, gerenciador):
        self.gerenciador = gerenciador
        self.botao_dois_modelos = Botao(
            texto =     "2 modelos",
            posicao =   (0, 35),
            ao_clicar = self.ir_para_dois_modelos
        )
        self.botao_modelo_rs = Botao(
            texto     = "Modelo RS",
            posicao   = (0, 65),
            cor       = COR_MODELO_RS,
            ao_clicar = self.ir_para_apenas_rs
        )
        self.botao_modelo_rbm = Botao(
            texto     = "Modelo RBM",
            posicao   = (0, 95),
            cor       = COR_MODELO_RBM,
            ao_clicar = self.ir_para_apenas_rbm
        )
        self.centralizar_botoes()

    def centralizar_botoes(self):
        centro_x = config.LARGURA_JANELA // 2
        self.botao_dois_modelos.area_triangular.centerx = centro_x
        self.botao_modelo_rs.area_triangular.centerx = centro_x
        self.botao_modelo_rbm.area_triangular.centerx = centro_x

    def ao_entrar(self):
        pass

    def tratar_evento(self, evento):
        self.botao_dois_modelos.tratar_evento(evento)
        self.botao_modelo_rs.tratar_evento(evento)
        self.botao_modelo_rbm.tratar_evento(evento)

    def atualizar(self, delta_time):
        pass

    def desenhar(self, janela):
        titulo = "AVALIACAO EXPERIMENTAL DE AGENTES INTELIGENTES"
        area_titulo = pygame.Rect(0, 0, config.LARGURA_JANELA, 20)
        desenhar_texto_centralizado(janela, titulo, area_titulo, COR_TEXTO_TITULO, escala=1)

        self.botao_dois_modelos.desenhar(janela)
        self.botao_modelo_rs.desenhar(janela)
        self.botao_modelo_rbm.desenhar(janela)

    def ir_para_dois_modelos(self):
        self.gerenciador.trocar_para(TelaID.SIMULACAO_DOIS_MODELOS)

    def ir_para_apenas_rs(self):
        self.gerenciador.trocar_para(TelaID.SIMULACAO_APENAS_RS)

    def ir_para_apenas_rbm(self):
        self.gerenciador.trocar_para(TelaID.SIMULACAO_APENAS_RBM)