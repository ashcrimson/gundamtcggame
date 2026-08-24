import json
import os


RUTA_CARTAS = os.path.join(
    "datos",
    "cartas.json"
)


class Carta:
    def __init__(self, datos):

        self.product_id = datos.get("product_id")
        self.card_number = datos.get("card_number")
        self.nombre = datos.get("name", "Sin nombre")

        self.set_code = datos.get("set_code")
        self.set_name = datos.get("set_name")

        self.rareza = datos.get("rarity")
        self.tipo = datos.get("card_type")
        self.color = datos.get("color")

        self.nivel = datos.get("level", 0)
        self.costo = datos.get("cost", 0)

        self.ap = datos.get("ap", 0)
        self.hp = datos.get("hp", 0)

        self.efecto = datos.get("effect")
        self.imagen_url = datos.get("image_url")

        # Estado de la carta durante la partida
        self.seleccionada = False
        self.recurso_seleccionado = False
        self.campo_seleccionado = False

        self.girada = False
        self.puede_atacar = True

    def __repr__(self):
        return (
            f"Carta("
            f"{self.card_number} - "
            f"{self.nombre} - "
            f"{self.rareza}"
            f")"
        )


def cargar_cartas():

    if not os.path.exists(RUTA_CARTAS):
        print("No se encontró:")
        print(RUTA_CARTAS)
        return []

    with open(
        RUTA_CARTAS,
        "r",
        encoding="utf-8"
    ) as archivo:

        datos = json.load(archivo)

    cartas = []

    for datos_carta in datos:

        carta = Carta(datos_carta)

        cartas.append(carta)

    return cartas


if __name__ == "__main__":

    cartas = cargar_cartas()

    print()
    print("================================")
    print("CARTAS CARGADAS")
    print("================================")
    print(f"Total: {len(cartas)}")
    print()

    for carta in cartas[:10]:
        print(
            carta.card_number,
            "-",
            carta.nombre,
            "-",
            carta.rareza,
            "-",
            carta.tipo
        )


def obtener_cartas_unicas():
    cartas = cargar_cartas()

    unicas = {}

    for carta in cartas:
        if carta.card_number not in unicas:
            unicas[carta.card_number] = carta

    return list(unicas.values())