import pygame
pygame.init()

clock=pygame.time.Clock()
ventana= pygame.display.set_mode((800,500))
pygame.display.set_caption("salvar.mob()")
clock=pygame.time.Clock()
salir=False
rectangulo_ventana=ventana.get_rect()
x=rectangulo_ventana.x
y=rectangulo_ventana.y


# Personaje, no funciona porque no encuentra la imagen
jug=pygame.image.load("personaje_prueba.png")
rect_jug=jug.get_rect()


## bucle de juego
while not salir:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            salir=True
        rect_jug.x+=1
        rect_jug.y+=1
        ventana.blit(jug, rect_jug)
        pygame.display.flip()
        clock.tick(60)

pygame.quit()

## prueba de spritem tatata



