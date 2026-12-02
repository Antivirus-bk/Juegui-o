import pygame
pygame.init()

clock=pygame.time.Clock()
ventana= pygame.display.set_mode((800,500))
pygame.display.set_caption("salvar.mob()")
clock=pygame.time.Clock()


# Personaje

class personaje (pygame.sprite.Sprite):       #herencia de sprites de pygame
    def __init__(self, ancho, alto, pos_x, pos_y, color): 
        super().__init__()                                      #inicializamos la herencia
        self.image = pygame.Surface([ancho, alto])              #creamos la imagend e nuestro objeto
        self.image.fill(color)                                  #pinta la imagen
        self.rect = self.image.get_rect()                       #hace que la "hitbox" del sprite sea exacta a la de su imagen
        self.rect.center = [pos_x, pos_y]                       #posiciona en un espacio el sprite cn esa tupla en los ejes x e y

#Podemos hacer que los enemigos hereden de la clase personaje,
#pero del polimorfismo ya nos ocuparemos mas adelante.

jugador = personaje (50,50, 100, 100,(255, 255, 255)) #Crea un objeto personaje color blanco

personaje_grupo= pygame.sprite.Group()          #los sprites se tienen que pintar en grupo
personaje_grupo.add(jugador)                 #añadimos nuestro objeto jugador al grupo

## bucle de juego
while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
          

       
    
        pygame.display.flip()
        personaje_grupo.draw(ventana)            #pinta en pantalla los sprites
        clock.tick(60)





