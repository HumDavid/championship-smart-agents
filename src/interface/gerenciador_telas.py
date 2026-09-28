from src.interface.tela_menu import TelaMenu
from src.interface.tela_simulacao import TelaSimulacao
from src.utils.constantes import TelaID

class GerenciadorTelas:
    def __init__(self, janela):
        self.janela = janela
        self.telas = {
            TelaID.MENU: TelaMenu(self),
            TelaID.SIMULACAO_DOIS_MODELOS: TelaSimulacao(self, modo=TelaID.SIMULACAO_DOIS_MODELOS),
            TelaID.SIMULACAO_APENAS_RS: TelaSimulacao(self, modo=TelaID.SIMULACAO_APENAS_RS),
            TelaID.SIMULACAO_APENAS_RBM: TelaSimulacao(self, modo=TelaID.SIMULACAO_APENAS_RBM),
        }
        self.tela_atual_id = TelaID.MENU

    def trocar_para(self, novo_tela_id):
        self.telas[novo_tela_id].ao_entrar()
        self.tela_atual_id = novo_tela_id

    def tratar_evento(self, evento):
        self.telas[self.tela_atual_id].tratar_evento(evento)

    def atualizar(self, delta_time):
        self.telas[self.tela_atual_id].atualizar(delta_time)

    def desenhar(self, janela):
        self.telas[self.tela_atual_id].desenhar(janela)