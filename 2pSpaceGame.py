import pygame, math, random
from pygame.locals import *
pygame.init()
screen = pygame.display.set_mode((1000,500))
playing = True

font = pygame.font.SysFont("palatinolinotype", 75)

bg = pygame.image.load("images/spacebg.png")
bg = pygame.transform.scale(bg,(1000,500))

bullets1=[]
bullets2=[]

p1 = pygame.image.load("images/P1.png")
p1 = pygame.transform.scale(p1, (75,75))
p1 = pygame.transform.rotate(p1, 90)
col1 = pygame.Rect(50,200, 75,75)
health1 = 100


p2 = pygame.image.load("images/P2.png")
p2 = pygame.transform.scale(p2, (75,75))
p2 = pygame.transform.rotate(p2, 270)
col2 = pygame.Rect(900,200, 75,75)
health2 = 100


bar = pygame.Rect(500, 0, 10, 500)

def move1(key_pressed):
    if key_pressed[pygame.K_a] and col1.x > 0:
        col1.x -= 3
    if key_pressed[pygame.K_d] and col1.x < 425:
        col1.x += 3
    if key_pressed[pygame.K_s] and col1.y < 425:
        col1.y += 4
    if key_pressed[pygame.K_w] and col1.y > 0:
        col1.y -= 4

def move2(key_pressed):
    if key_pressed[pygame.K_LEFT] and col2.x > 530:
        col2.x -= 3
    if key_pressed[pygame.K_RIGHT] and col2.x < 925:
        col2.x += 3
    if key_pressed[pygame.K_DOWN] and col2.y < 425:
        col2.y += 4
    if key_pressed[pygame.K_UP] and col2.y > 0:
        col2.y -= 4

clock = pygame.time.Clock()

while playing:
    clock .tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            playing = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LCTRL:
                bullet = pygame.Rect(col1.x+50, col1.y+32, 25, 5)
                bullets1.append(bullet)
            if event.key == pygame. K_RCTRL:
                bullet = pygame.Rect(col2.x-50, col2.y+32, 25, 5)
                bullets2.append(bullet)
    screen.blit(bg, (0,0))
    pygame.draw.rect(screen, "white", bar)
    lefthealth = font.render(("Health: "+ str(health1)), True, "palevioletred1")
    screen.blit(lefthealth, (55, 15))
    righthealth = font.render(("Health: "+ str(health2)), True, "gold1")
    screen.blit(righthealth, (575, 15))
    screen.blit(p1, (col1.x, col1.y))
    screen.blit(p2, (col2.x, col2.y))
    key_pressed = pygame.key.get_pressed()
    move1(key_pressed)
    move2(key_pressed)
    for b1 in bullets1:
        pygame.draw.rect(screen, "red", b1)
        b1.x = b1.x+7
        if b1.colliderect(col2) and health2 > 5:
            bullets1.remove(b1)
            health2 = health2 - 5
        elif b1.colliderect(col2) and health2 < 10:
            health2 = 0
            print("P1 Wins")
            bullets1.remove(b1)
    for b2 in bullets2:
        pygame.draw.rect(screen, "orange", b2)
        b2.x = b2.x-7
        if b2.colliderect(col1):
            bullets2.remove(b2)
            health1 = health1-5
    pygame.display.update()