from src.utils.constantes import TipoCelula

class Celula:
    def __init__(self, tipo_inicial):
        self.tipo = tipo_inicial
        self.foi_visitada_por_RS = False
        self.foi_visitada_por_RBM = False

    def esta_suja(self):
        return self.tipo == TipoCelula.SUJA

    def eh_obstaculo(self):
        return self.tipo == TipoCelula.OBSTACULO

    def limpar(self):
        if self.tipo == TipoCelula.SUJA:
            self.tipo = TipoCelula.LIMPA