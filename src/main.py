import pygame
import config
from interface import gerenciador_telas

class Screem:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("Projeto 1")

        ## essas duas linhas abaixo vão estar no config.py
        GAME_W, GAME_H, SCALE = 160, 144, 5
        self.WIN_W, self.WIN_H = GAME_W * SCALE, GAME_H * SCALE

        self.window = pygame.display.set_mode((self.WIN_W, self.WIN_H))
        self.screen = pygame.Surface((GAME_W, GAME_H))
        
        self.clock = pygame.time.Clock()

        # self.gerenciador = GerenciadorTelas(self.screem)

    def run(self):
        running = True
        while running:
            dt = self.clock.tick(60) / 20000

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                else:
                    # self.gerenciador.tratar_evento(event)
                    pass

            # self.gerenciador.atualizar(dt)
            
            scaled = pygame.transform.scale(self.screen, (self.WIN_W, self.WIN_H))
            self.window.blit(scaled, (0, 0))
            pygame.display.flip()

if __name__ == "__main__":
    screem = Screem()
    screem.run()