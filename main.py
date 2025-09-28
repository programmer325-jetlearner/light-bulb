import pygame 
import time

pygame.init()

WIDTH=600
HEIGHT=600

screen=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("light bulb")

img=pygame.image.load("lightbulb_off.png")
img2=pygame.image.load("lightbulb-on.png")

image=pygame.transform.scale(img,(600,600))
running=True
while running:
    screen.fill((255,255,255))
    screen.blit(image,(0,0))
    pygame.display.update()

    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
            pygame.quit()
            exit()
        if event.type==pygame.MOUSEBUTTONDOWN:
              screen.blit(img2,(0,0))
              pygame.display.update()

pygame.quit()

            


