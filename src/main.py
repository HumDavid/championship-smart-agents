import pygame

from src import config
from src.interface.gerenciador_telas import GerenciadorTelas
from src.utils.cores import FUNDO

class Screen:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("Projeto 1")
        
        self.window = pygame.display.set_mode((config.WIN_W, config.WIN_H))
        self.screen = pygame.Surface((config.LARGURA_JANELA, config.ALTURA_JANELA))
        
        self.clock = pygame.time.Clock()

        self.gerenciador = GerenciadorTelas(self.screen)

    def run(self):
        running = True

        while running:
            dt = self.clock.tick(config.FPS_ALVO) / 1000

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                else:
                    if event.type in (
                        pygame.MOUSEMOTION,
                        pygame.MOUSEBUTTONDOWN,
                        pygame.MOUSEBUTTONUP
                    ):
                        escala_x = config.LARGURA_JANELA / config.WIN_W
                        escala_y = config.ALTURA_JANELA / config.WIN_H

                        posicao_x = int(event.pos[0] * escala_x)
                        posicao_y = int(event.pos[1] * escala_y)

                        event.pos = (posicao_x, posicao_y)

                    self.gerenciador.tratar_evento(event)

            # Atualiza a simulação independentemente de eventos
            self.gerenciador.atualizar(dt)

            self.screen.fill(FUNDO)

            self.gerenciador.desenhar(self.screen)

            scaled = pygame.transform.scale(
                self.screen,
                (config.WIN_W, config.WIN_H)
            )

            self.window.blit(scaled, (0, 0))
            pygame.display.flip()

        pygame.quit()

if __name__ == "__main__":
    screen = Screen()
    screen.run()