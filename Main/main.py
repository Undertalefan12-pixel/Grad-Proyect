import pgzrun
import webbrowser

# --- 1. CONFIGURACIÓN ---
WIDTH = 800
HEIGHT = 600
GRAVITY = 0.5

tiempo_transcurrido = 0
link_abierto = False
input_texto = "" 
juego_completado = False

# --- 2. OBJETOS DEL JUEGO (PLATAFORMAS Y BOTONES) ---
plataformas = [
    Rect((0, 550), (800, 50)),    
    Rect((200, 400), (150, 25)),   
    Rect((450, 300), (150, 25))
]

# Aquí están tus botones de colores (x, y, ancho, alto, color)
botones = [
    {'rect': Rect((100, 50), (60, 20)), 'color': 'red', 'activado': False},
    {'rect': Rect((370, 50), (60, 20)), 'color': 'green', 'activado': False},
    {'rect': Rect((640, 50), (60, 20)), 'color': 'blue', 'activado': False}
]

# --- 3. CLASE PEPINO ---
class Pepino(Actor):
    def __init__(self, x, y):
        super().__init__('pepino_idle', (x, y))
        self.sprites = {
            'walking': [f'walking_animation.pepino_walk_{i}' for i in range(11)],
            'jumping': [f'jumping_animation.jumping_{i}' for i in range(1, 10)],
            'idle': ['pepino_idle']
        }
        self.state = 'idle'
        self.frame_index = 0
        self.frame_timer = 0
        self.vy = 0
        self.on_ground = False

    def update(self, dt):
        self.vy += GRAVITY
        self.y += self.vy

        self.on_ground = False
        for plat in plataformas:
            if self.colliderect(plat) and self.vy > 0:
                self.y = plat.top - (self.height / 2)
                self.vy = 0
                self.on_ground = True

        # Check de colisión con botones (se activan al tocarlos)
        for b in botones:
            if self.colliderect(b['rect']):
                b['activado'] = True

        moving = False
        if not juego_completado:
            if keyboard.left:
                self.x -= 5
                self.flip_x = True
                moving = True
            elif keyboard.right:
                self.x += 5
                self.flip_x = False
                moving = True
            if keyboard.space and self.on_ground:
                self.vy = -12
                self.on_ground = False

        if not self.on_ground: self.state = 'jumping'
        elif moving: self.state = 'walking'
        else: self.state = 'idle'

        self.frame_timer += dt
        if self.frame_timer > 0.08:
            self.frame_timer = 0
            lista = self.sprites.get(self.state, self.sprites['idle'])
            self.frame_index = (self.frame_index + 1) % len(lista)
            try: self.image = lista[self.frame_index]
            except: self.image = 'pepino_idle'

pepino = Pepino(400, 500)

# --- 4. DIBUJO Y LÓGICA ---

def draw():
    screen.clear()
    
    # Dibujar plataformas
    for plat in plataformas:
        screen.draw.filled_rect(plat, (100, 50, 0))
        screen.draw.rect(plat, (255, 255, 255))

    # Dibujar BOTONES DE COLORES
    for b in botones:
        color = b['color'] if not b['activado'] else 'white' # Cambia a blanco al pisarlo
        screen.draw.filled_rect(b['rect'], color)
        screen.draw.text(b['color'].upper(), (b['rect'].x, b['rect'].y - 20), color="white", fontsize=15)

    pepino.draw()

    # Caja de entrada (Solo si el tiempo pasó o los botones se activaron)
    if link_abierto and not juego_completado:
        screen.draw.filled_rect(Rect((200, 200), (400, 200)), (20, 20, 20))
        screen.draw.rect(Rect((200, 200), (400, 200)), (0, 255, 0))
        screen.draw.text("CONEXIÓN DE SEGURIDAD ESTABLECIDA", (210, 220), color="green", fontsize=22)
        screen.draw.text("TOKEN:", (210, 260), color="white", fontsize=30)
        screen.draw.filled_rect(Rect((310, 255), (250, 40)), (50, 50, 50))
        screen.draw.text(input_texto + "|", (320, 260), color="cyan", fontsize=35)
        screen.draw.text("REVISE LA TERMINAL EXTERNA PARA EL CÓDIGO", (210, 320), color="gray", fontsize=16)
    
    if juego_completado:
        screen.draw.filled_rect(Rect((150, 250), (500, 100)), (0, 100, 0))
        screen.draw.text("ACCESO CONCEDIDO", (200, 280), color="white", fontsize=50)

def update(dt):
    global tiempo_transcurrido, link_abierto
    pepino.update(dt)

    # Si todos los botones están activados O pasan 15 segundos, se abre la web
    todos_botones = all(b['activado'] for b in botones)
    tiempo_transcurrido += dt
    
    if (tiempo_transcurrido >= 15 or todos_botones) and not link_abierto:
        webbrowser.open("http://127.0.0.1:5000")
        link_abierto = True

def on_key_down(key, unicode):
    global input_texto, juego_completado
    if link_abierto and not juego_completado:
        if unicode and unicode.isalnum(): input_texto += unicode.upper()
        if key == keys.BACKSPACE: input_texto = input_texto[:-1]
        if key == keys.RETURN:
            if input_texto == "11C76C": juego_completado = True
            else: input_texto = ""

pgzrun.go()