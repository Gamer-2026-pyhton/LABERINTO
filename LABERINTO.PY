from pygame import *#importa el modulo pygame y todas sus funciones
'''Clases requeridas'''# comentario que indica que a continuacion se definen las clases requeridas para el juego

#clase padre para todos los objetos del juego
class GameSprite(sprite.Sprite):# crea la clase GameSprite que hereda de sprite.Sprite
    def __init__(self, player_image, player_x, player_y, player_speed):# constructor de la clase GameSprite que recibe como parametros la imagen del jugador, su posicion en x e y y su velocidad   
        super().__init__()# llama al constructor de la clase padre sprite.Sprite para inicializar la clase GameSprite
        # cada objeto debe almacenar una propiedad image
        self.image = transform.scale(image.load(player_image), (65, 65))# carga la imagen del jugador, la escala a un tamaño de 65x65 y la asigna a la propiedad image del objeto
        self.speed = player_speed# asigna la velocidad del jugador a la propiedad speed del objeto
        # cada objeto debe almacenar una propiedad rect en la cual esta inscrito
        self.rect = self.image.get_rect()# obtiene el rectangulo de la imagen y lo asigna a la propiedad rect del objeto
        self.rect.x = player_x# asigna la posicion en x del jugador a la propiedad rect.x del objeto
        self.rect.y = player_y# asigna la posicion en y del jugador a la propiedad rect.y del objeto

    def reset(self): # metodo que dibuja el objeto en la ventana del juego
        window.blit(self.image, (self.rect.x, self.rect.y))# dibuja la imagen del objeto en la ventana del juego en la posicion especificada por rect.x y rect.y

#clase derivada para el objeto jugador        
class Player(GameSprite):# crea la clase Player que hereda de GameSprite
    def update(self):# metodo que actualiza la posicion del jugador en la ventana del juego segun las teclas presionadas por el usuario
        keys = key.get_pressed() # obtiene el estado de todas las teclas del teclado y lo asigna a la variable keys
        if keys[K_LEFT] and self.rect.x > 5: # si la
            self.rect.x -= self.speed # si la tecla izquierda esta presionada y la posicion en x del jugador es mayor a 5, se resta la velocidad del jugador a su posicion en x para moverlo hacia la izquierda
        if keys[K_RIGHT] and self.rect.x < win_width - 80:# si la tecla derecha esta presionada y la posicion en x del jugador es menor a win_width - 80, se suma la velocidad del jugador a su posicion en x para moverlo hacia la derecha
            self.rect.x += self.speed # si la tecla derecha esta presionada y la posicion en x del jugador es menor a win_width - 80, se suma la velocidad del jugador a su posicion en x para moverlo hacia la derecha
        if keys[K_UP] and self.rect.y > 5: # si la tecla arriba esta presionada y la posicion en y del jugador es mayor a 5, se resta la velocidad del jugador a su posicion en y para moverlo hacia arriba
            self.rect.y -= self.speed # si la tecla arriba esta presionada y la posicion en y del jugador es mayor a 5, se resta la velocidad del jugador a su posicion en y para moverlo hacia arriba
        if keys[K_DOWN] and self.rect.y < win_height - 80: # si la tecla abajo esta presionada y la posicion en y del jugador es menor a win_height - 80, se suma la velocidad del jugador a su posicion en y para moverlo hacia abajo
            self.rect.y += self.speed # si la tecla abajo esta presionada y la posicion en y del jugador es menor a win_height - 80, se suma la velocidad del jugador a su posicion en y para moverlo hacia abajo

#clase derivada para el objeto enemigo (se mueve solo)
class Enemy(GameSprite): # crea la clase Enemy que hereda de GameSprite
   def update(self):# metodo que actualiza la posicion del enemigo en la ventana del juego segun su direccion de movimiento
        if self.rect.x <= 470:# si la posicion en x del enemigo es menor o igual a 470, se asigna la direccion de movimiento hacia la derecha
            self.side = 'derecha'# si la posicion en x del enemigo es menor o igual a 470, se asigna la direccion de movimiento hacia la derecha
        if self.rect.x >=  win_width - 85:# si la posicion en x del enemigo es mayor o igual a win_width - 85, se asigna la direccion de movimiento hacia la izquierda
            self.side = 'izquierda'# si la posicion en x del enemigo es mayor o igual a win_width - 85, se asigna la direccion de movimiento hacia la izquierda
        if self.side == 'izquierda': # si la direccion de movimiento del enemigo es hacia la izquierda, se resta la velocidad del enemigo a su posicion en x para moverlo hacia la izquierda
            self.rect.x -= self.speed # si la direccion de movimiento del enemigo es hacia la izquierda, se resta la velocidad del enemigo a su posicion en x para moverlo hacia la izquierda
        else:# si la direccion de movimiento del enemigo es hacia la derecha, se suma la velocidad del enemigo a su posicion en x para moverlo hacia la derecha
            self.rect.x += self.speed # si la direccion de movimiento del enemigo es hacia la derecha, se suma la velocidad del enemigo a su posicion en x para moverlo hacia la derecha

#clase derivada para el objeto de los obstaculos
class Wall(sprite.Sprite):# crea la clase Wall que hereda de sprite.Sprite
    def __init__(self, color_1, color_2, color_3, wall_x, wall_y, wall_width, wall_height):# constructor de la clase Wall que recibe como parametros los colores RGB de la pared, su posicion en x e y, su ancho y su alto
        super().__init__()# llama al constructor de la clase padre sprite.Sprite para inicializar la clase Wall
        self.color_1 = color_1# asigna el valor del color rojo de la pared a la propiedad color_1 del objeto
        self.color_2 = color_2# asigna el valor del color verde de la pared a la propiedad color_2 del objeto
        self.color_3 = color_3# asigna el valor del color azul de la pared a la propiedad color_3 del objeto
        self.width = wall_width# asigna el valor del ancho de la pared a la propiedad width del objeto
        self.height = wall_height
        # imagen de la pared - un rectangulo del color y tamaño deseado
        self.image = Surface((self.width, self.height))# crea una superficie de la imagen de la pared con el tamaño especificado por width y height y la asigna a la propiedad image del objeto
        self.image.fill((color_1, color_2, color_3))# llena la superficie de la imagen de la pared con el color especificado por color_1, color_2 y color_3
        # cada objeto debe almacenar una propiedad rect 
        self.rect = self.image.get_rect()# obtiene el rectangulo de la imagen de la pared y lo asigna a la propiedad rect del objeto
        self.rect.x = wall_x# asigna la posicion en x de la pared a la propiedad rect.x del objeto
        self.rect.y = wall_y# asigna la posicion en y de la pared a la propiedad rect.y del objeto

    def draw_wall(self):# metodo que dibuja la pared en la ventana del juego
        window.blit(self.image, (self.rect.x, self.rect.y))# dibuja la imagen de la pared en la ventana del juego en la posicion especificada por rect.x y rect.y      
           #draw.rect(window, (self.color_1, self.color_2, self.color_3), (self.rect.x, self.rect.y, self.width, self.height))

#Ecenario del juego
win_width = 700# asigna el valor del ancho de la ventana del juego a la variable win_width
win_height = 500# asigna el valor del alto de la ventana del juego a la variable win_height
window = display.set_mode((win_width, win_height))# crea la ventana del juego con el tamaño especificado por win_width y win_height y la asigna a la variable window
display.set_caption('laberinto') # establece el titulo de la ventana del juego a 'laberinto'    
background = transform.scale(image.load('background.jpg'), (win_width, win_height))# carga la imagen de fondo del juego, la escala al tamaño de la ventana del juego y la asigna a la variable background

#personajes del juego:
player = Player('hero.png', 5, win_height - 80, 4)# crea un objeto de la clase Player con la imagen 'hero.png', la posicion en x de 5, la posicion en y de win_height - 80 y la velocidad de 4, y lo asigna a la variable player
monster = Enemy('cyborg.png', win_width - 80, 280, 2)#  crea un objeto de la clase Enemy con la imagen 'cyborg.png', la posicion en x de win_width - 80, la posicion en y de 280 y la velocidad de 2, y lo asigna a la variable monster
final = GameSprite('treasure.png', win_width - 120, win_height - 80, 0)# crea un objeto de la clase GameSprite con la imagen 'treasure.png', la posicion en x de win_width - 120, la posicion en y de win_height - 80 y la velocidad de 0, y lo asigna a la variable final

#paredes del juego
w1 = Wall(154, 205, 50, 100, 20, 450, 10)# crea un objeto de la clase Wall con el color RGB (154, 205, 50), la posicion en x de 20, la posicion en y de 10, el ancho de 450 y el alto de 10, y lo asigna a la variable w1
w2 = Wall(154, 205, 50, 100, 480, 450, 10)# crea un objeto de la clase Wall con el color RGB (154, 205, 50), la posicion en x de 480, la posicion en y de 10, el ancho de 450 y el alto de 10, y lo asigna a la variable w2
w3 = Wall(154, 205, 50, 100, 20, 10, 470)# crea un objeto de la clase Wall con el color RGB (154, 205, 50), la posicion en x de 20, la posicion en y de 10, el ancho de 10 y el alto de 470, y lo asigna a la variable w3


game = True # asigna el valor True a la variable game para indicar que el juego esta en curso
finish = False# asigna el valor False a la variable finish para indicar que el juego no ha terminado
clock = time.Clock() # crea un objeto de la clase Clock y lo asigna a la variable clock para controlar el tiempo del juego
FPS = 60 # asigna el valor 60 a la variable FPS para establecer la cantidad de cuadros por segundo del juego

font.init() # inicializa el modulo de fuentes de pygame para poder usar fuentes en el juego
font = font.Font(None, 70) # crea un objeto de la clase Font con la fuente predeterminada y el tamaño de 70, y lo asigna a la variable font para usarlo en el juego
win = font.render('GANASTE', True, (255, 215, 0)) # renderiza el texto 'GANASTE' con la fuente especificada por font, el color amarillo (255, 215, 0) y lo asigna a la variable win para mostrarlo en caso de victoria
lose = font.render('PERDISTE', True, (255, 0, 0))# renderiza el texto 'PERDISTE' con la fuente especificada por font, el color rojo (255, 0, 0) y lo asigna a la variable lose para mostrarlo en caso de derrota

#musica del juego
mixer.init() # inicializa el modulo de mezcla de sonido de pygame para poder usar sonidos en el juego
mixer.music.load('jungles.ogg') # carga la musica de fondo del juego desde el archivo 'jungles.ogg' y la asigna a la musica de mezcla para reproducirla durante el juego
mixer.music.play()# reproduce la musica de fondo del juego en un bucle continuo

money = mixer.Sound('money.ogg')# carga el sonido de victoria del juego desde el archivo 'money.ogg' y lo asigna a la variable money para reproducirlo en caso de victoria
kick = mixer.Sound('kick.ogg')# carga el sonido de derrota del juego desde el archivo 'kick.ogg' y lo asigna a la variable kick para reproducirlo en caso de derrota

while game:# bucle principal del juego que se ejecuta mientras la variable game sea True
    for e in event.get():# bucle que recorre todos los eventos del juego obtenidos por la funcion event.get() y los asigna a la variable e para procesarlos
        if e.type == QUIT:# si el tipo de evento es QUIT, se asigna el valor False a la variable game para salir del bucle principal del juego y cerrar la ventana
            game = False# si el tipo de evento es QUIT, se asigna el valor False a la variable game para salir del bucle principal del juego y cerrar la ventana

    if finish != True:# si la variable finish no es True, se ejecuta el bloque de codigo para actualizar y dibujar los objetos del juego en la ventana
        window.blit(background, (0, 0))# dibuja la imagen de fondo del juego en la ventana del juego en la posicion (0, 0)
        player.update()# actualiza la posicion del jugador en la ventana del juego segun las teclas presionadas por el usuario
        monster.update()#actualiza la posicion del enemigo en la ventana del juego segun su direccion de movimiento

        player.reset()# dibuja el jugador en la ventana del juego en su posicion actualizada
        monster.reset()# dibuja el enemigo en la ventana del juego en su posicion actualizada
        final.reset()# dibuja el tesoro en la ventana del juego en su posicion especificada

        w1.draw_wall()# dibuja la pared w1 en la ventana del juego en su posicion especificada
        w2.draw_wall()# dibuja la pared w2 en la ventana del juego en su posicion especificada
        w3.draw_wall()# dibuja la pared w3 en la ventana del juego en su posicion especificada

        #Situacion de derrota
        if sprite.collide_rect(player, monster) or sprite.collide_rect(player, w1) or sprite.collide_rect(player, w2) or sprite.collide_rect(player, w3):#  si el jugador colisiona con el enemigo o con alguna de las paredes, se asigna el valor True a la variable finish para indicar que el juego ha terminado, se dibuja el mensaje de derrota en la ventana del juego y se reproduce el sonido de derrota
            finish = True#  si el jugador colisiona con el enemigo o con alguna de las paredes, se asigna el valor True a la variable finish para indicar que el juego ha terminado, se dibuja el mensaje de derrota en la ventana del juego y se reproduce el sonido de derrota
            window.blit(lose, (200, 200))#  si el jugador colisiona con el enemigo o con alguna de las paredes, se asigna el valor True a la variable finish para indicar que el juego ha terminado, se dibuja el mensaje de derrota en la ventana del juego y se reproduce el sonido de derrota
            kick.play()#

        #Situacion de victoria
        if sprite.collide_rect(player, final):# si el jugador colisiona con el tesoro, se asigna el valor True a la variable finish para indicar que el juego ha terminado, se dibuja el mensaje de victoria en la ventana del juego y se reproduce el sonido de victoria
            finish = True# si el jugador colisiona con el tesoro, se asigna el valor True a la variable finish para indicar que el juego ha terminado, se dibuja el mensaje de victoria en la ventana del juego y se reproduce el sonido de victoria
            window.blit(win, (200, 200))# si el jugador colisiona con el tesoro, se asigna el valor True a la variable finish para indicar que el juego ha terminado, se dibuja el mensaje de victoria en la ventana del juego y se reproduce el sonido de victoria
            money.play()  # si el jugador colisiona con el tesoro, se asigna el valor True a la variable finish para indicar que el juego ha terminado, se dibuja el mensaje de victoria en la ventana del juego y se reproduce el sonido de victoria

    display.update() # actualiza la pantalla del juego para mostrar los cambios realizados en la ventana del juego
    clock.tick(FPS) # limita la cantidad de cuadros por segundo del juego a la cantidad especificada por la variable FPS para controlar el tiempo del juego