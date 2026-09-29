import pygame

from src.interface.componentes.fonte import desenhar_texto, tamanho_texto


class PainelLog:
    def __init__(self, cor, area):
        self.cor_tema = cor
        self.area_retangular = area

        self.linhas_completas = []
        self.deslocamento_rolagem = 0

        _, altura_texto = tamanho_texto("Ag", escala=1)
        self.altura_linha = altura_texto + 5

        self.linhas_visiveis_por_vez = (
            self.area_retangular.height // self.altura_linha
        )

    def atualizar_linhas(self, novas_linhas):
        if len(novas_linhas) != len(self.linhas_completas):
            self.linhas_completas = list(novas_linhas)

            max_rolagem = max(
                0,
                len(self.linhas_completas) - self.linhas_visiveis_por_vez
            )

            self.deslocamento_rolagem = max_rolagem

    def tratar_evento(self, evento):
        if evento.type == pygame.MOUSEWHEEL:
            posicao_mouse = pygame.mouse.get_pos()

            if self.area_retangular.collidepoint(posicao_mouse):
                max_rolagem = max(
                    0,
                    len(self.linhas_completas)
                    - self.linhas_visiveis_por_vez
                )

                self.deslocamento_rolagem -= evento.y

                self.deslocamento_rolagem = max(
                    0,
                    min(
                        self.deslocamento_rolagem,
                        max_rolagem
                    )
                )

    def desenhar(self, janela):
        pygame.draw.rect(
            janela,
            (255, 255, 255),
            self.area_retangular
        )

        pygame.draw.rect(
            janela,
            self.cor_tema,
            self.area_retangular,
            width=1
        )

        indice_inicial = self.deslocamento_rolagem

        indice_final = min(
            len(self.linhas_completas),
            indice_inicial + self.linhas_visiveis_por_vez
        )

        posicao_y = self.area_retangular.top + 2

        for indice in range(indice_inicial, indice_final):
            linha = self.linhas_completas[indice]

            self._desenhar_linha(
                janela,
                linha,
                self.area_retangular.left,
                posicao_y
            )

            posicao_y += self.altura_linha

    def _desenhar_linha(self, janela, linha, x, y):
        if isinstance(linha, str):
            desenhar_texto(
                janela,
                linha,
                x,
                y,
                escala=1,
                cor=self.cor_tema
            )
            return

        passo = linha.get("passo", "")
        acao = linha.get("acao", "")
        pontos = linha.get("pontos", 0)

        nome_acao = acao.name.replace("_", " ").title()
        texto_principal = f"Passo {passo}: {nome_acao}"
        texto_pontos = f" ({pontos:+d})"

        desenhar_texto(
            janela,
            texto_principal,
            x,
            y,
            escala=1,
            cor=self.cor_tema
        )

        if pontos != 0:
            largura_principal, _ = tamanho_texto(
                texto_principal,
                escala=1
            )

            x_pontos = x + largura_principal

            desenhar_texto(
                janela,
                texto_pontos,
                x_pontos,
                y,
                escala=1,
                cor=self.cor_tema
            )

            largura_pontos, altura_pontos = tamanho_texto(
                texto_pontos,
                escala=1
            )

            y_sublinhado = y + altura_pontos

            pygame.draw.line(
                janela,
                self.cor_tema,
                (x_pontos, y_sublinhado),
                (x_pontos + largura_pontos, y_sublinhado)
            )