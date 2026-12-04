
import pygame
import random

pygame.init()

# ----- Configuración de la ventana -----
TAM = 25               # tamaño de cada cuadro
COLUMNAS = 24
FILAS = 20
ANCHO = COLUMNAS * TAM
ALTO = (FILAS * TAM )+ 40    

ventana = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Juego de la Serpiente")
reloj = pygame.time.Clock()

fuente = pygame.font.SysFont(None, 32)
fuente_grande = pygame.font.SysFont(None, 64)

# ----- Colores (R, G, B) -----
NEGRO = (15, 15, 20)
GRIS = (40, 40, 50)
BLANCO = (240, 240, 240)
VERDE = (60, 200, 90)
VERDE_OSCURO = (30, 140, 60)
ROJO = (220, 60, 60)
AMARILLO = (250, 210, 70)


def nueva_comida(serpiente):
    # Busca una posición al azar que no esté sobre la serpiente
    while True:
        x = random.randint(0, COLUMNAS - 1)
        y = random.randint(0, FILAS - 1)
        if [x, y] not in serpiente:
            return [x, y]


def escribir(texto, fuente_usada, color, y):
    # Escribe un texto centrado en la pantalla
    imagen = fuente_usada.render(texto, True, color)
    x = ANCHO // 2 - imagen.get_width() // 2
    ventana.blit(imagen, (x, y))


def dibujar_juego(serpiente, comida, puntos):
    ventana.fill(NEGRO)

    # Fondo de cuadros (tipo tablero)
    for x in range(COLUMNAS):
        for y in range(FILAS):
            if (x + y) % 2 == 0:
                pygame.draw.rect(ventana, GRIS, (x * TAM, y * TAM + 40, TAM, TAM))

    # Comida
    pygame.draw.ellipse(ventana, ROJO,
                        (comida[0] * TAM + 2, comida[1] * TAM + 42, TAM - 4, TAM - 4))

    # Serpiente: la cabeza de la serpiente
    for i in range(len(serpiente)):
        parte = serpiente[i]
        if i == 0:
            color = VERDE_OSCURO
        else:
            color = VERDE
        pygame.draw.rect(ventana, color,
                         (parte[0] * TAM + 1, parte[1] * TAM + 41, TAM - 2, TAM - 2),
                         border_radius=6)

    # Puntaje arriba
    texto = fuente.render("Puntos: " + str(puntos), True, BLANCO)
    ventana.blit(texto, (10, 10))

    pygame.display.update()


def pantalla_final(puntos):
    # Muestra el puntaje y pregunta si quiere seguir jugando.
    # Devuelve True si quiere seguir y False si quiere salir.
    while True:
        ventana.fill(NEGRO)
        escribir("¡Fin del juego!", fuente_grande, ROJO, 80)
        escribir("Tu puntaje: " + str(puntos), fuente, AMARILLO, 160)
        escribir("¿Deseas seguir jugando?", fuente, BLANCO, 220)
        escribir("S = Sí     N = No", fuente, BLANCO, 260)

        escribir("Lógica de Programación", fuente, VERDE, 360)
        escribir("Trabajo Autónomo 2", fuente, VERDE, 395)
        escribir("Elaborado por: Josué Aponte", fuente, AMARILLO, 430)
        pygame.display.update()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return False
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_s:
                    return True
                elif evento.key == pygame.K_n or evento.key == pygame.K_ESCAPE:
                    return False

        reloj.tick(15)


def jugar():
    # Juega una partida y devuelve el puntaje obtenido
    serpiente = [[12, 10], [11, 10], [10, 10]]   # la cabeza es serpiente[0]
    direccion = "DERECHA"
    comida = nueva_comida(serpiente)
    puntos = 0
    velocidad = 8

    while True:
        # 1. Leer el teclado
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return -1   # -1 significa que cerró la ventana
            if evento.type == pygame.KEYDOWN:
                # No se puede ir en la dirección contraria
                if evento.key == pygame.K_UP and direccion != "ABAJO":
                    direccion = "ARRIBA"
                elif evento.key == pygame.K_DOWN and direccion != "ARRIBA":
                    direccion = "ABAJO"
                elif evento.key == pygame.K_LEFT and direccion != "DERECHA":
                    direccion = "IZQUIERDA"
                elif evento.key == pygame.K_RIGHT and direccion != "IZQUIERDA":
                    direccion = "DERECHA"

        # 2. Calcular la nueva posición de la cabeza
        x = serpiente[0][0]
        y = serpiente[0][1]
        if direccion == "ARRIBA":
            y = y - 1
        elif direccion == "ABAJO":
            y = y + 1
        elif direccion == "IZQUIERDA":
            x = x - 1
        elif direccion == "DERECHA":
            x = x + 1
        cabeza = [x, y]

        # 3. Revisar si chocó con la pared
        if x < 0 or x >= COLUMNAS or y < 0 or y >= FILAS:
            return puntos

        # 4. Revisar si chocó con su propio cuerpo
        if cabeza in serpiente[:-1]:
            return puntos

        # 5. Mover la serpiente
        serpiente.insert(0, cabeza)
        if cabeza == comida:
            puntos = puntos + 10
            comida = nueva_comida(serpiente)
            # Cada 50 puntos sube un poco la velocidad
            if puntos % 50 == 0 and velocidad < 20:
                velocidad = velocidad + 1
        else:
            serpiente.pop()   # si no comió, se quita la cola

        # 6. Dibujar todo
        dibujar_juego(serpiente, comida, puntos)
        reloj.tick(velocidad)


# ----- Programa principal -----
seguir = True
while seguir:
    puntaje = jugar()
    if puntaje == -1:
        seguir = False
    else:
        seguir = pantalla_final(puntaje)

pygame.quit()