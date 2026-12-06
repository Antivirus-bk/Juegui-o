import pygame, sys
pygame.init()
clock=pygame.time.Clock()
ventana= pygame.display.set_mode((800,500))
#fondo= pygame.image.load("personaje_prueba.png")  #esto carga el fondo
pygame.display.set_caption("salvar.mob()")
clock=pygame.time.Clock()
pygame.mouse.set_visible(True)


#TEXTO
fuente= pygame.font.Font(None, 55)
Inicio_texto = 'INICIAR'
rect_inicio=pygame.Rect(330,250,150,40)

#ESCENARIO
class Estado_Juego():
    def __init__(self):
        self.state = 'intro'

    def intro(self):
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type==pygame.MOUSEBUTTONDOWN:
                 if rect_inicio.collidepoint(event.pos):
                      self.state = 'juego_principal'

            
        
        pygame.draw.rect(ventana, (0, 0, 0), rect_inicio, 3)
        boton_inicio= fuente.render(Inicio_texto,True, (255,0,0))
        ventana.blit(boton_inicio, (rect_inicio.x +3, rect_inicio.y+3))
        pygame.display.flip()
         

    def juego_principal(self):
        for event in pygame.event.get():
                if event.type==pygame.QUIT:
                    pygame.quit()
                    sys.exit()     

        pygame.display.flip()
        personaje_grupo.draw(ventana)            #pinta en pantalla los sprites
        

    def controlador_escenario(self):
         if self.state =='juego_principal':
             self.juego_principal() 
         if self.state == 'intro':
              self.intro()


estado_juego= Estado_Juego()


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





