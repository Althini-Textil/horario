from datetime import date, timedelta

FECHA_INICIO = date(2026, 12, 21)

HORARIOS = [
    {
        "Daniel": "Lavar los platos",
        "Britany": "Botar la basura",
        "Thiago": "Descanso"
    },
    {
        "Thiago": "Lavar los platos",
        "Daniel": "Botar la basura",
        "Britany": "Descanso"
    },
    {
        "Thiago": "Botar la basura",
        "Daniel": "Descanso",
        "Britany": "Lavar los platos"
    }
]

def mostrar_horario():
    hoy = date.today()

    dias = (hoy - FECHA_INICIO).days
    numero_semana = (dias // 7) + 1

    posicion = (numero_semana - 1) % 3

    horario = HORARIOS[posicion]

    inicio = FECHA_INICIO + timedelta(
        weeks=numero_semana - 1
    )
    fin = inicio + timedelta(days=6)

    print("=" * 35)
    print("       HORARIO FAMILIAR")
    print("=" * 35)

    print(f"\nSEMANA {numero_semana}")
    print(f"Del {inicio} al {fin}\n")

    for persona, tarea in horario.items():
        print(f"{persona}: {tarea}")

    print("\n" + "=" * 35)
    print("Horario automático de solo lectura")
    print("=" * 35)


if __name__ == "__main__":
    mostrar_horario()