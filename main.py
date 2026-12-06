import pygame, sys

#ESCENARIO
class Estado_Juego():
    def __init__(self):
        self.state= 'intro'

    def intro(self):
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type==pygame.MOUSEBUTTONDOWN:
                self.state== 'juego_principal'

                        
        pygame.display.flip()
        #ventana.blit(iniciar_texto(800/2,500/2))
         

    def juego_principal(self):
        for event in pygame.event.get():
                if event.type==pygame.QUIT:
                    pygame.quit()
                    sys.exit()          
        personaje_grupo.draw(ventana)            #pinta en pantalla los sprites
        personaje_grupo.update()
        pygame.display.flip()

    def controlador_escenario(self):
         if self.state=='juego_principal':
             self.juego_principal() 
         if self.state== 'intro':
              self.intro()


estado_juego= Estado_Juego()





pygame.init()
clock=pygame.time.Clock()
ventana= pygame.display.set_mode((800,500))
#fondo= pygame.image.load("personaje_prueba.png")  #esto carga el fondo
pygame.display.set_caption("salvar.mob()")
clock=pygame.time.Clock()
pygame.mouse.set_visible(False)

#iniciar_texto= pygame.image.load("iniciar.png")



# Personaje

class personaje (pygame.sprite.Sprite):       #herencia de sprites de pygame
    def __init__(self, ancho, alto, pos_x, pos_y, color): 
        super().__init__()                                      #inicializamos la herencia
        self.image = pygame.Surface([ancho, alto])              #creamos la imagen de nuestro objeto
        self.image.fill(color)                                  #pinta la imagen
        self.rect = self.image.get_rect()                       #hace que la "hitbox" del sprite sea exacta a la de su imagen
        self.rect.center = [pos_x, pos_y]                       #posiciona en un espacio el sprite cn esa tupla en los ejes x e y

#Podemos hacer que los enemigos hereden de la clase personaje,
#pero del polimorfismo ya nos ocuparemos mas adelante.

#OBJETOS
jugador = personaje (50,50, 100, 100,(255, 255, 255)) #Crea un objeto personaje color blanco

#GRUPOS DE OBJETOS
personaje_grupo= pygame.sprite.Group()          #los sprites se tienen que pintar en grupo
personaje_grupo.add(jugador)                 #añadimos nuestro objeto jugador al grupo

## bucle de juego
while True:
        estado_juego.controlador_escenario()
        clock.tick(60)





