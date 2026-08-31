import pygame

WIDTH, HEIGHT = 800, 600
FPS = 80 

screen = pygame.display.set_mode((WIDTH,HEIGHT))

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BROWN = (150, 100, 0)
YELLOW = (255, 255, 0)

GROUND_HEIGHT = 50

clock = pygame.time.Clock()

pygame.font.init()
font = pygame.font.SysFont("arial", 20)

#score initial
score = 0

class Player():

    def __init__(self):
        self.width = 50 
        self.height = 80
        self.x = 20
        self.y = HEIGHT - GROUND_HEIGHT - self.height

        self.direction = "right"

        self.velocity_y = 0
        self.gravity = 0.8
        self.jump_strength = 15
        self.on_ground = True

    def jump(self):
        if self.on_ground:
            self.velocity_y = - self.jump_strength
            self.on_ground = False

    def apply_gravity(self):
        self.velocity_y += self.gravity
        self.y += self.velocity_y

        #verefica se o jogador esta no chão 
        if self.y >= HEIGHT - GROUND_HEIGHT - self.height:
            self.y = HEIGHT - GROUND_HEIGHT - self.height
            self.velocity_y = 0
            self.on_ground = True

    def update(self):
        self.apply_gravity()

class Bullet():
    def __init__(self, x, y):
        self.width = 10
        self.height = 5
        self.x = x
        self.y = y
        self.speed = 10
        self.color = YELLOW
        self.direction = "right"

    def update(self):
        if self.direction == "right":
            self.x += self.speed
        if self.direction == "left":
            self.x -= self.speed

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, (self.x, self.y, self.width, self.height))


#create player and enemy instances
        
player = Player()
enemy = Player()
enemy.x = WIDTH - 100

# lista de balas

bullets = []


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    #teclas
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player.x -= 5
        player.direction = "left"
    if keys[pygame.K_RIGHT]:
        player.x += 5
        player.direction = "right"
    if keys[pygame.K_SPACE]:
        player.jump() 

    if keys[pygame.K_f]:
        bullet_x = player.x + (player.width / 2) 
        bullet_y = player.y + (player.height / 2)
        bullet = Bullet(bullet_x, bullet_y)
        bullet.direction = player.direction
        bullets.append(bullet)


    #atualizar o jogador
    player.update()


    # update bullets
    for bullet in bullets:
        bullet.update()

    screen.fill(WHITE)


    #chão
    pygame.draw.rect(screen, BROWN, (0, HEIGHT - GROUND_HEIGHT, WIDTH, GROUND_HEIGHT))


    #player
    pygame.draw.rect(screen, BLUE, (player.x, player.y, player.width, player.height))

    #enemy 
    pygame.draw.rect(screen, RED, (enemy.x, enemy.y, enemy.width, enemy.height))

    #bullets
    for bullet in bullets:
        bullet.draw(screen)


    #textos
    score_text = font.render(f"Score: {score}", True, BLACK)   

    #desenhar na tela 
    screen.blit(score_text, (10, 10))

    pygame.display.flip()
    clock.tick(FPS)
