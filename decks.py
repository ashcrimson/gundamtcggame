from cartas import cargar_cartas


# ==========================================================
# STARTER DECK: ZEON'S RUSH [ST03]
# ==========================================================

ZEONS_RUSH = {
    "ST03-001": 2,
    "ST03-002": 4,
    "ST03-003": 4,
    "ST03-004": 3,
    "ST03-005": 3,
    "ST03-006": 2,
    "ST03-007": 3,
    "ST03-008": 4,
    "ST03-009": 3,
    "ST03-010": 4,
    "ST03-011": 4,
    "ST03-012": 3,
    "ST03-013": 3,
    "ST03-014": 2,
    "ST03-015": 3,
    "ST03-016": 3,
}


def crear_zeons_rush():

    cartas = cargar_cartas()

    mazo = []

    for numero, cantidad in ZEONS_RUSH.items():

        carta_encontrada = None

        for carta in cartas:

            if carta.card_number == numero:
                carta_encontrada = carta
                break

        if carta_encontrada is None:
            print(f"ERROR: No se encontró {numero}")
            continue

        for _ in range(cantidad):
            mazo.append(carta_encontrada)

    return mazo


if __name__ == "__main__":

    mazo = crear_zeons_rush()

    print()
    print("================================")
    print("ZEON'S RUSH")
    print("================================")

    print(f"Cartas en el mazo: {len(mazo)}")
    print()

    for carta in mazo:

        print(
            carta.card_number,
            "-",
            carta.nombre,
            "-",
            carta.rareza
        )