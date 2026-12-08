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
fuente1= pygame.font.Font(None, 45)
fuente2= pygame.font.Font(None, 30)
Inicio_texto = 'juego.empezar()'
Salir_texto = 'juego.salir()'
rect_inicio=pygame.Rect(x/2-125,y/2-25,250,50)
rect_salir=pygame.Rect(rect_inicio.x+rect_inicio.x/4-8, rect_inicio.y+70,125,30)




class jugador(pygame.sprite.Sprite):
     def __init__(self, ancho, alto, pos_x, pos_y, color):
          super().__init__()
          self.vida=3
          self.velocidad=5
          self.salto=5
          self.image=pygame.Surface([ancho,alto])
          self.image.fill(color)
          self.rect = self.image.get_rect()
          self.rect.center=[pos_x,pos_y]
          
          
     def mover(self):
          for event in pygame.event.get(self):
               if event.type==pygame.K_LEFT:
                    if pygame.event.type ==pygame.K_DOWN:
                         self.pos_x += self.velocidad
                    if pygame.event.type == pygame.K_UP:
                         self.pos_x -= self.velocidad
          
               
        
     
jug= jugador(10,20, 100,y-50, (230,230,230))
cosa= pygame.sprite.Group()
cosa.add(jug)

class plataforma (pygame.sprite.Sprite):
     def __init__(self,ancho, alto, pos_x, pos_y, color):
          super().__init__()
          self.image=pygame.Surface([ancho,alto])
          self.image.fill(color)
          self.rect= self.image.get_rect()
          self.rect.topleft=[pos_x,pos_y]
     
suelo= plataforma(x, 50, 0,460,(0,0,0))
grupo_plat= pygame.sprite.Group()
grupo_plat.add(suelo)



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
            if event.type==pygame.MOUSEBUTTONDOWN:
                if rect_salir.collidepoint(event.pos):
                    pygame.quit()
                    sys.exit()

        pygame.draw.rect(ventana, (0, 0, 0), rect_inicio, 3)
        boton_inicio= fuente1.render(Inicio_texto,True, (255,0,0))
        ventana.blit(boton_inicio, (rect_inicio.x +5, rect_inicio.y+5))
        pygame.draw.rect(ventana, (0,0,0), rect_salir,3)
        boton_salir= fuente2.render(Salir_texto, True, (200,0,0))
        ventana.blit(boton_salir, (rect_salir.x+5, rect_salir.y+5))
        pygame.display.flip()
         
    def juego_principal(self):
        for event in pygame.event.get():
                if event.type==pygame.QUIT:
                    pygame.quit()
                    sys.exit()   
                if event.type==pygame.K_LEFT:
                    if pygame.event.type ==pygame.K_DOWN:
                        jug.pos_x += jug.velocidad
                    if pygame.event.type == pygame.K_UP:
                        jug.pos_x -= jug.velocidad
        
        
        ventana.fill(fondo_color)
        

        #pintao
        grupo_plat.draw(ventana)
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





