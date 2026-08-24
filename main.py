import pygame
from cartas import obtener_cartas_unicas

pygame.init()

ANCHO = 1280
ALTO = 720

pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Gundam TCG")

reloj = pygame.time.Clock()

# Colores
FONDO = (18, 22, 30)
CAMPO = (28, 34, 45)
ZONA_BATALLA = (35, 42, 55)
BORDE = (80, 90, 110)
TEXTO = (220, 220, 220)
ZONA_SECUNDARIA = (30, 36, 48)

# Fuente
fuente = pygame.font.Font(None, 28)
DECK_JUGADOR = pygame.Rect(55, 395, 100, 150)
RESOURCE_DECK_JUGADOR = pygame.Rect(1055, 395, 170, 150)



class Carta:
    def __init__(self, datos):
        # ==========================================
        # DATOS REALES DE LA CARTA
        # ==========================================

        self.card_number = datos.card_number
        self.nombre = datos.nombre
        self.tipo = datos.tipo
        self.rareza = datos.rareza
        self.color = datos.color
        self.nivel = datos.nivel
        self.costo = datos.costo
        self.ap = datos.ap
        self.hp = datos.hp
        self.efecto = datos.efecto
        self.imagen_url = datos.imagen_url

        # ==========================================
        # ESTADO DE LA PARTIDA
        # ==========================================

        self.seleccionada = False
        self.recurso_seleccionado = False
        self.campo_seleccionado = False
        self.girada = False
        self.puede_atacar = True
        self.turno = 1

    def dibujar(self, superficie, x, y):
        ancho = 120
        alto = 170

        if self.girada:
            ancho, alto = alto, ancho

        # Carta
        rect = pygame.Rect(x, y, ancho, alto)

        pygame.draw.rect(
            superficie,
            (45, 50, 65),
            rect
        )

        if self.seleccionada or self.campo_seleccionado:
            borde = (255, 220, 80)
        else:
            borde = (150, 150, 170)

        pygame.draw.rect(
            superficie,
            borde,
            rect,
            2
        )

        # Zona de imagen
        imagen = pygame.Rect(
            x + 10,
            y + 30,
            ancho - 20,
            80
        )

        pygame.draw.rect(
            superficie,
            (25, 30, 40),
            imagen
        )

        pygame.draw.rect(
            superficie,
            (100, 105, 120),
            imagen,
            1
        )

        # Nombre
        texto_nombre = fuente.render(
            self.nombre,
            True,
            TEXTO
        )

        superficie.blit(
            texto_nombre,
            (x + 8, y + 8)
        )

        # Nivel
        texto_nivel = fuente.render(
            f"LV {self.nivel}",
            True,
            TEXTO
        )

        superficie.blit(
            texto_nivel,
            (x + 10, y + 120)
        )

        # AP
        texto_ap = fuente.render(
            f"AP {self.ap}",
            True,
            TEXTO
        )

        superficie.blit(
            texto_ap,
            (x + 10, y + 145)
        )

        # HP
        texto_hp = fuente.render(
            f"HP {self.hp}",
            True,
            TEXTO
        )

        superficie.blit(
            texto_hp,
            (x + 65, y + 145)
        )

        if self.girada:
            pygame.draw.line(
                superficie,
                (255, 220, 80),
                (x + 10, y + 10),
                (x + 110, y + 160),
                3
            )

    def contiene_punto(self, posicion, x, y):
        rect = pygame.Rect(
            x,
            y,
            120,
            170
        )

        return rect.collidepoint(posicion)

    def contiene_punto_campo(self, posicion, x, y):
        rect = pygame.Rect(
            x,
            y,
            120,
            170
        )

        return rect.collidepoint(posicion)

    def dibujar_recurso(self, superficie, x, y):
        ancho = 50
        alto = 75

        if self.girada:
            ancho, alto = alto, ancho

        rect = pygame.Rect(
            x,
            y,
            ancho,
            alto
        )

        pygame.draw.rect(
            superficie,
            (45, 50, 65),
            rect
        )

        if self.recurso_seleccionado:
            borde = (255, 220, 80)
        else:
            borde = (150, 150, 170)

        pygame.draw.rect(
            superficie,
            borde,
            rect,
            2
        )

        texto = fuente.render(
            "R",
            True,
            TEXTO
        )

        texto_rect = texto.get_rect(
            center=rect.center
        )

        superficie.blit(
            texto,
            texto_rect
        )

    def contiene_punto_recurso(self, posicion, x, y):
        rect = pygame.Rect(
            x,
            y,
            50,
            75
        )

        return rect.collidepoint(posicion)

    def contiene_punto_campo(self, posicion, x, y):
        rect = pygame.Rect(x, y, 120, 170)
        return rect.collidepoint(posicion)

    def dibujar_recurso(self, superficie, x, y):
        ancho = 50
        alto = 75

        if self.girada:
            ancho, alto = alto, ancho

        rect = pygame.Rect(x, y, ancho, alto)

        pygame.draw.rect(
            superficie,
            (45, 50, 65),
            rect
        )

        if self.recurso_seleccionado:
            borde = (255, 220, 80)
        else:
            borde = (150, 150, 170)

        pygame.draw.rect(
            superficie,
            borde,
            rect,
            2
        )

        texto = fuente.render(
            "R",
            True,
            TEXTO
        )

        texto_rect = texto.get_rect(center=rect.center)

        superficie.blit(
            texto,
            texto_rect
        )

    def contiene_punto_recurso(self, posicion, x, y):
        rect = pygame.Rect(x, y, 50, 75)
        return rect.collidepoint(posicion)

class Jugador:
    def __init__(self, nombre):
        self.nombre = nombre

        # Deck principal
        self.mazo = []

        # Resource Deck
        self.mazo_recursos = []

        # Mano
        self.mano = []

        # Battle Area
        self.campo = []

        # Resource Area
        self.recursos = []

        # Shield Area
        self.escudos = []

        # Base
        self.base = None

        # Trash
        self.trash = []

        # Removed from the game
        self.removidas = []



    def robar_carta(self):
        if len(self.mazo) == 0:
            return

        carta = self.mazo.pop(0)
        self.mano.append(carta)

    def robar_recurso(self):
        if len(self.mazo_recursos) == 0:
            return

        carta = self.mazo_recursos.pop(0)
        self.recursos.append(carta)

    def girar_recurso(self, carta):
        if carta in self.recursos:

            if not carta.girada:
                carta.girada = True

            carta.recurso_seleccionado = False


    def girar_carta_campo(self, carta):
        if carta in self.campo:

            if not carta.girada:
                carta.girada = True
                carta.puede_atacar = False

            carta.campo_seleccionado = False

    def comenzar_turno(self):

        # Recuperar recursos
        for recurso in self.recursos:
            recurso.girada = False
            recurso.recurso_seleccionado = False

        # Recuperar unidades
        for carta in self.campo:
            carta.girada = False
            carta.puede_atacar = True
            carta.campo_seleccionado = False

    def obtener_posicion_carta(self, indice):
        cantidad = len(self.mano)

        if cantidad == 0:
            return 0, 0

        ancho_carta = 120
        espacio_disponible = 1000

        if cantidad == 1:
            separacion = 0
        else:
            separacion = min(
                140,
                (espacio_disponible - ancho_carta) / (cantidad - 1)
            )

        ancho_total = ancho_carta + separacion * (cantidad - 1)

        x_inicial = (ANCHO - ancho_total) / 2

        x = int(x_inicial + indice * separacion)
        y = 500

        return x, y

    def obtener_posicion_campo(self, indice):
        cantidad = len(self.campo)

        if cantidad == 0:
            return 0, 0

        ancho_carta = 120
        espacio_disponible = 580

        if cantidad == 1:
            separacion = 0
        else:
            separacion = min(
                130,
                (espacio_disponible - ancho_carta) / (cantidad - 1)
            )

        ancho_total = ancho_carta + separacion * (cantidad - 1)

        x_inicial = 305 + (600 - ancho_total) / 2

        x = int(x_inicial + indice * separacion)
        y = 420

        return x, y
    def obtener_posicion_recurso(self, indice):
        x = 220 + indice * 130
        y = 420

        return x, y

    def jugar_carta(self, carta):

        if carta not in self.mano:
            return

        recursos_disponibles = []

        for recurso in self.recursos:

            if not recurso.girada:
                recursos_disponibles.append(recurso)

        if len(recursos_disponibles) < carta.nivel:
            return

        for i in range(carta.nivel):
            recursos_disponibles[i].girada = True
            recursos_disponibles[i].recurso_seleccionado = False

        self.mano.remove(carta)
        self.campo.append(carta)

        carta.seleccionada = False

# Crear jugador
jugador = Jugador("Jugador 1")
cartas = obtener_cartas_unicas()

for carta in cartas:

    if carta.card_number == "EB01-003":
        print()
        print("CARTA ENCONTRADA")
        print("Nombre:", carta.nombre)
        print("Nivel:", carta.nivel)
        print("Costo:", carta.costo)
        print("AP:", carta.ap)
        print("HP:", carta.hp)
        print("Rareza:", carta.rareza)
        print("Tipo:", carta.tipo)
        print("Color:", carta.color)
        print("Imagen:", carta.imagen_url)
        break

print(f"Cartas disponibles: {len(cartas)}")

for carta in cartas[:5]:
    print(
        carta.card_number,
        "-",
        carta.nombre,
        "-",
        carta.rareza,
        "-",
        carta.tipo
    )
turno = 1
fase = "MAIN"
recurso_jugado = False

cartas = obtener_cartas_unicas()

for carta in cartas:
    if carta.card_number == "EB01-003":
        carta_real = carta
        break

# Crear su mano inicial

cartas = obtener_cartas_unicas()

print(f"Cartas únicas: {len(cartas)}")

jugador.mazo = [
    Carta(carta)
    for carta in cartas
    if carta.tipo == "UNIT"
]

jugador.mazo_recursos = []

for _ in range(5):
    jugador.robar_carta()


def dibujar_tablero():
    pantalla.fill(FONDO)

    # ==========================================
    # OPONENTE
    # ==========================================

    zona_oponente = pygame.Rect(40, 20, 1200, 230)
    pygame.draw.rect(pantalla, CAMPO, zona_oponente)
    pygame.draw.rect(pantalla, BORDE, zona_oponente, 2)

    texto = fuente.render("OPONENTE", True, TEXTO)
    pantalla.blit(texto, (55, 30))

    # Deck
    zona_deck_oponente = pygame.Rect(55, 75, 100, 150)
    pygame.draw.rect(pantalla, ZONA_SECUNDARIA, zona_deck_oponente)
    pygame.draw.rect(pantalla, BORDE, zona_deck_oponente, 2)

    texto = fuente.render("DECK", True, TEXTO)
    pantalla.blit(texto, (75, 85))

    # Shields
    zona_escudos_oponente = pygame.Rect(165, 75, 130, 150)
    pygame.draw.rect(pantalla, ZONA_SECUNDARIA, zona_escudos_oponente)
    pygame.draw.rect(pantalla, BORDE, zona_escudos_oponente, 2)

    texto = fuente.render("SHIELDS", True, TEXTO)
    pantalla.blit(texto, (180, 85))

    # Battle Area
    zona_batalla_oponente = pygame.Rect(305, 75, 600, 150)
    pygame.draw.rect(pantalla, ZONA_BATALLA, zona_batalla_oponente)
    pygame.draw.rect(pantalla, BORDE, zona_batalla_oponente, 2)

    texto = fuente.render("BATTLE AREA", True, TEXTO)
    pantalla.blit(texto, (320, 85))

    # Base
    zona_base_oponente = pygame.Rect(915, 75, 130, 150)
    pygame.draw.rect(pantalla, ZONA_SECUNDARIA, zona_base_oponente)
    pygame.draw.rect(pantalla, BORDE, zona_base_oponente, 2)

    texto = fuente.render("BASE", True, TEXTO)
    pantalla.blit(texto, (950, 85))


    # ==========================================
    # ZONA CENTRAL
    # ==========================================

    zona_central = pygame.Rect(40, 260, 1200, 70)
    pygame.draw.rect(pantalla, (22, 27, 37), zona_central)
    pygame.draw.rect(pantalla, BORDE, zona_central, 2)

    if fase == "MAIN":
        texto_fase = f"TURNO {turno} - MAIN PHASE"
    else:
        texto_fase = f"TURNO {turno} - ENEMY PHASE"

    texto = fuente.render(
        texto_fase,
        True,
        TEXTO
    )
    pantalla.blit(texto, (60, 280))


    # ==========================================
    # JUGADOR
    # ==========================================

    zona_jugador = pygame.Rect(40, 340, 1200, 250)
    pygame.draw.rect(pantalla, CAMPO, zona_jugador)
    pygame.draw.rect(pantalla, BORDE, zona_jugador, 2)

    texto = fuente.render("JUGADOR", True, TEXTO)
    pantalla.blit(texto, (55, 350))

    # Deck
    pygame.draw.rect(
        pantalla,
        ZONA_SECUNDARIA,
        DECK_JUGADOR
    )
    pygame.draw.rect(
        pantalla,
        BORDE,
        DECK_JUGADOR,
        2
    )

    texto = fuente.render("DECK", True, TEXTO)
    pantalla.blit(texto, (75, 405))

    # Shields
    zona_escudos_jugador = pygame.Rect(165, 395, 130, 150)
    pygame.draw.rect(
        pantalla,
        ZONA_SECUNDARIA,
        zona_escudos_jugador
    )
    pygame.draw.rect(
        pantalla,
        BORDE,
        zona_escudos_jugador,
        2
    )

    texto = fuente.render("SHIELDS", True, TEXTO)
    pantalla.blit(texto, (180, 405))

    # Battle Area
    zona_batalla_jugador = pygame.Rect(305, 395, 600, 150)
    pygame.draw.rect(
        pantalla,
        ZONA_BATALLA,
        zona_batalla_jugador
    )
    pygame.draw.rect(
        pantalla,
        BORDE,
        zona_batalla_jugador,
        2
    )

    texto = fuente.render("BATTLE AREA", True, TEXTO)
    pantalla.blit(texto, (320, 405))

    # Base
    zona_base_jugador = pygame.Rect(915, 395, 130, 150)
    pygame.draw.rect(
        pantalla,
        ZONA_SECUNDARIA,
        zona_base_jugador
    )
    pygame.draw.rect(
        pantalla,
        BORDE,
        zona_base_jugador,
        2
    )

    texto = fuente.render("BASE", True, TEXTO)
    pantalla.blit(texto, (950, 405))

    # Resource Deck
    pygame.draw.rect(
        pantalla,
        ZONA_SECUNDARIA,
        RESOURCE_DECK_JUGADOR
    )
    pygame.draw.rect(
        pantalla,
        BORDE,
        RESOURCE_DECK_JUGADOR,
        2
    )

    texto = fuente.render("RESOURCE", True, TEXTO)
    pantalla.blit(texto, (1070, 425))

    texto = fuente.render("DECK", True, TEXTO)
    pantalla.blit(texto, (1115, 455))


    # ==========================================
    # ZONAS INFERIORES
    # ==========================================

    # Trash
    zona_trash = pygame.Rect(55, 600, 180, 90)
    pygame.draw.rect(
        pantalla,
        ZONA_SECUNDARIA,
        zona_trash
    )
    pygame.draw.rect(
        pantalla,
        BORDE,
        zona_trash,
        2
    )

    texto = fuente.render("TRASH", True, TEXTO)
    pantalla.blit(texto, (115, 635))

    # Resource Area
    zona_recursos = pygame.Rect(250, 600, 750, 90)
    pygame.draw.rect(
        pantalla,
        ZONA_BATALLA,
        zona_recursos
    )
    pygame.draw.rect(
        pantalla,
        BORDE,
        zona_recursos,
        2
    )

    texto = fuente.render(
        "RESOURCE AREA",
        True,
        TEXTO
    )
    pantalla.blit(texto, (265, 635))


def dibujar_mano():
    for i, carta in enumerate(jugador.mano):
        x, y = jugador.obtener_posicion_carta(i)
        carta.dibujar(pantalla, x, y)

def dibujar_campo():
    for i, carta in enumerate(jugador.campo):
        x, y = jugador.obtener_posicion_campo(i)

        carta.dibujar(pantalla, x, y)

def dibujar_recursos():
    for i, carta in enumerate(jugador.recursos):
        x = 270 + i * 55
        y = 605

        carta.dibujar_recurso(
            pantalla,
            x,
            y
        )

def dibujar_informacion():
    texto_mazo = fuente.render(
        f"Mazo: {len(jugador.mazo)}",
        True,
        TEXTO
    )

    texto_mano = fuente.render(
        f"Mano: {len(jugador.mano)}",
        True,
        TEXTO
    )

    pantalla.blit(texto_mazo, (1080, 600))
    pantalla.blit(texto_mano, (1080, 630))

ejecutando = True

while ejecutando:

    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            ejecutando = False

        # ==========================================
        # MOUSE
        # ==========================================

        if evento.type == pygame.MOUSEBUTTONDOWN:

            if evento.button == 1:

                # ==========================================
                # RESOURCE DECK
                # ==========================================

                if RESOURCE_DECK_JUGADOR.collidepoint(evento.pos):

                    if fase == "MAIN" and not recurso_jugado:
                        jugador.robar_recurso()
                        recurso_jugado = True

                # ==========================================
                # DECK
                # ==========================================

                elif DECK_JUGADOR.collidepoint(evento.pos):
                    jugador.robar_carta()

                else:

                    recurso_clickeado = False

                    # ==========================================
                    # RESOURCE AREA
                    # ==========================================

                    for i, carta in enumerate(jugador.recursos):

                        x = 270 + i * 55
                        y = 605

                        if carta.contiene_punto_recurso(
                                evento.pos,
                                x,
                                y
                        ):

                            if fase == "MAIN":
                                jugador.girar_recurso(carta)

                            recurso_clickeado = True
                            break

                    # ==========================================
                    # MANO
                    # ==========================================

                    if not recurso_clickeado:

                        carta_mano_clickeada = False

                        for i, carta in enumerate(jugador.mano):

                            x, y = jugador.obtener_posicion_carta(i)

                            if carta.contiene_punto(
                                    evento.pos,
                                    x,
                                    y
                            ):
                                carta.seleccionada = not carta.seleccionada
                                carta_mano_clickeada = True
                                break

                        # ==========================================
                        # BATTLE AREA
                        # ==========================================

                        if not carta_mano_clickeada:

                            for i, carta in enumerate(jugador.campo):

                                x, y = jugador.obtener_posicion_campo(i)

                                if carta.contiene_punto_campo(
                                        evento.pos,
                                        x,
                                        y
                                ):

                                    if fase == "MAIN":
                                        carta.campo_seleccionado = not carta.campo_seleccionado

                                    break

        # ==========================================
        # TECLADO
        # ==========================================

        if evento.type == pygame.KEYDOWN:

            # ==========================================
            # CAMBIAR TURNO
            # ==========================================

            if evento.key == pygame.K_t:

                if fase == "MAIN":
                    fase = "OPONENTE"

                else:
                    turno += 1
                    fase = "MAIN"

                    # Comienza nuestro nuevo turno
                    jugador.comenzar_turno()

                    # Robar carta al comenzar el turno
                    jugador.robar_carta()

                    # Permitir jugar un nuevo recurso
                    recurso_jugado = False


            # ==========================================
            # ROBAR CARTA
            # ==========================================

            if evento.key == pygame.K_d:
                jugador.robar_carta()


            # ==========================================
            # JUGAR CARTA / GIRAR CARTA
            # ==========================================

            if evento.key == pygame.K_RETURN:

                # Solo podemos realizar acciones durante nuestra MAIN PHASE
                if fase != "MAIN":
                    continue

                # ==========================================
                # CARTA EN LA MANO
                # ==========================================

                for carta in jugador.mano:

                    if carta.seleccionada:
                        jugador.jugar_carta(carta)
                        break

                # ==========================================
                # CARTA EN BATTLE AREA
                # ==========================================

                for carta in jugador.campo:

                    if carta.campo_seleccionado:
                        jugador.girar_carta_campo(carta)
                        break
    # ==========================================
    # DIBUJAR
    # ==========================================

    dibujar_tablero()
    dibujar_mano()
    dibujar_campo()
    dibujar_recursos()
    dibujar_informacion()

    pygame.display.flip()

    reloj.tick(60)

pygame.quit()