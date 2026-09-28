from enum import Enum

class Acao(Enum):
    ASPIRAR = 1
    MOVER_ESQUERDA = 2
    MOVER_DIREITA = 3
    MOVER_CIMA = 4
    MOVER_BAIXO = 5
    NAO_FAZER_NADA = 6

class TipoCelula(Enum):
    LIMPA = 1
    SUJA = 2
    OBSTACULO = 3

class TipoAgente(Enum):
    REATIVO_SIMPLES = 1
    REATIVO_BASEADO_EM_MODELO = 2

class TelaID(Enum):
    MENU = 1
    SIMULACAO_DOIS_MODELOS = 2
    SIMULACAO_APENAS_RS = 3
    SIMULACAO_APENAS_RBM = 4