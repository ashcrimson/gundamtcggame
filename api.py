import requests
import json
import os
import time


URL = "https://api.gcgapi.com/v1/cards"

TIPOS = [
    "UNIT",
    "PILOT",
    "COMMAND",
    "BASE",
    "RESOURCE"
]

CARPETA = "datos"


def obtener_cartas_por_tipo(tipo):

    todas_las_cartas = []
    offset = 0
    limit = 250

    while True:

        parametros = {
            "card_type": tipo,
            "limit": limit,
            "offset": offset
        }

        respuesta = requests.get(
            URL,
            params=parametros,
            timeout=30
        )

        respuesta.raise_for_status()

        datos = respuesta.json()

        meta = datos["_meta"]
        cartas = datos["data"]

        print(
            f"{tipo}: "
            f"{offset + 1}-{offset + len(cartas)} "
            f"de {meta['total']}"
        )

        todas_las_cartas.extend(cartas)

        # Ya descargamos todo
        if offset + len(cartas) >= meta["total"]:
            break

        offset += limit

        # Pequeña pausa para no bombardear la API
        time.sleep(0.2)

    return todas_las_cartas


def guardar_cartas(cartas):

    os.makedirs(CARPETA, exist_ok=True)

    ruta = os.path.join(
        CARPETA,
        "cartas.json"
    )

    with open(
        ruta,
        "w",
        encoding="utf-8"
    ) as archivo:

        json.dump(
            cartas,
            archivo,
            ensure_ascii=False,
            indent=4
        )

    print()
    print(f"Cartas guardadas: {len(cartas)}")
    print(f"Archivo: {ruta}")


def descargar_todas_las_cartas():

    print("Descargando cartas...")
    print()

    todas_las_cartas = []

    for tipo in TIPOS:

        print(f"Descargando {tipo}...")

        cartas = obtener_cartas_por_tipo(tipo)

        print(
            f"{tipo}: {len(cartas)} cartas"
        )

        todas_las_cartas.extend(cartas)

        print()

    if len(todas_las_cartas) == 0:

        print("No se descargaron cartas.")
        return

    guardar_cartas(todas_las_cartas)

    print()
    print("================================")
    print("DESCARGA COMPLETADA")
    print("================================")
    print(
        f"Total de cartas: "
        f"{len(todas_las_cartas)}"
    )


if __name__ == "__main__":
    descargar_todas_las_cartas()