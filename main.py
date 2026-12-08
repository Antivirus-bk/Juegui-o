import pygame, sys
pygame.init()
clock=pygame.time.Clock()

x=800
y=500
ventana= pygame.display.set_mode((x,y))
pygame.display.set_caption("salvar.mob()")
clock=pygame.time.Clock()
pygame.mouse.set_visible(True)

fondo_color=pygame.Color('grey12')

#TEXTO
fuente= pygame.font.Font(None, 55)
Inicio_texto = 'INICIAR'
rect_inicio=pygame.Rect(330,250,150,40)




class jugador(pygame.sprite.Sprite):
     def __init__(self, ancho, alto, pos_x, pos_y, color):
          super().__init__()
          self.vida=3
          self.velocidad=5
          self.salto=5
          self.image=pygame.Surface([ancho,alto])
          self.image.fill(color)
          self.rect = self.image.get_rect()

     
jug= jugador(10,20, x/3,y-50, (230,230,230))
cosa= pygame.sprite.Group()
cosa.add(jug)

enemigo= pygame.Rect(600, 250-15, 20,30 )
#GRUPOS DE OBJETOS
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
        
        ventana.fill(fondo_color)
        

        #pintao
        cosa.draw(ventana)
        pygame.display.flip()

    def controlador_escenario(self):
         if self.state =='juego_principal':
             self.juego_principal() 
         if self.state == 'intro':
              self.intro()


estado_juego= Estado_Juego()

## bucle de juego
while True:
        estado_juego.controlador_escenario()
        clock.tick(60)





