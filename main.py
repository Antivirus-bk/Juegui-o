import pygame
pygame.init()

clock=pygame.time.Clock()
ventana= pygame.display.set_mode((800,500))
pygame.display.set_caption("salvar.mob()")
clock=pygame.time.Clock()


# Personaje

# sprites

## bucle de juego
while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
          

       
    
        pygame.display.flip()
        clock.tick(60)





