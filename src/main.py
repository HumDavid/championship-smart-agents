import pygame
from src import config
from src.interface import gerenciador_telas

class Screem:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("Projeto 1")
        
        self.window = pygame.display.set_mode((config.WIN_W, config.WIN_H))
        self.screen = pygame.Surface((config.LARGURA_JANELA, config.ALTURA_JANELA))
        
        self.clock = pygame.time.Clock()

        # self.gerenciador = GerenciadorTelas(self.screem)

    def run(self):
        running = True
        while running:
            dt = self.clock.tick(config.FPS_ALVO) / 1000

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                else:
                    # self.gerenciador.tratar_evento(event)
                    pass

            # self.gerenciador.atualizar(dt)
            
            scaled = pygame.transform.scale(self.screen, (config.WIN_W, config.WIN_H))
            self.window.blit(scaled, (0, 0))
            pygame.display.flip()
            
        pygame.quit()

if __name__ == "__main__":
    screem = Screem()
    screem.run()