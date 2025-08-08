import pygame
import pygame.time

SPRITE_SIZE = 70

class Character(pygame.sprite.Sprite):
    def __init__(self) -> None:
        super().__init__()
        self.image = pygame.Surface((SPRITE_SIZE, SPRITE_SIZE))
        self.rect = self.image.get_rect()
        pygame.draw.circle(
            self.image, (192, 192, 192), self.rect.center, self.image.get_height() / 2
        )
        self.image.set_colorkey((0, 0, 0))
        self.mask = pygame.mask.from_surface(self.image)
   


   

