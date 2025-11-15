import pygame
playing = True 
pygame.init()

screen = pygame.display.set_mode((700,500))

space = pygame.image.load("images/space bg.png")
r = pygame.image.load("images/rocket.png")

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = r
        self.rect = self.image.get_rect()

    def movement(self,k):
        if k[pygame.K_UP] and self.rect.top > 0:
            self.rect.move_ip(0,-5)
        if k[pygame.K_DOWN] and self.rect.bottom < 500:
            self.rect.move_ip(0,5)
        if k[pygame.K_RIGHT] and self.rect.right < 700:
            self.rect.move_ip(5,0)
        if k[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.move_ip(-5,0)
            # print(self.rect.x)

sprites = pygame.sprite.Group()
rocket = Player()
sprites.add(rocket)

while playing:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            playing = False

    screen.blit(space,(0,0))
    keys = pygame.key.get_pressed()
    sprites.draw(screen)
    rocket.movement(keys)
    pygame.display.update()