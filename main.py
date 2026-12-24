from datetime import date, timedelta
from pyscript import document

# La Semana 1 comienza el lunes 21 de diciembre de 2026.
FECHA_INICIO = date(2026, 12, 21)

HORARIOS = [
    {
        "Daniel": "Lavar los platos",
        "Britany": "Botar la basura",
        "Thiago": "Descanso",
    },
    {
        "Thiago": "Lavar los platos",
        "Daniel": "Botar la basura",
        "Britany": "Descanso",
    },
    {
        "Britany": "Lavar los platos",
        "Thiago": "Botar la basura",
        "Daniel": "Descanso",
    },
]

def obtener_horario(hoy=None):
    """Calcula la semana actual y devuelve sus fechas y responsabilidades."""
    if hoy is None:
        hoy = date.today()

    semanas_transcurridas = (hoy - FECHA_INICIO).days // 7
    numero_semana = semanas_transcurridas + 1
    posicion = semanas_transcurridas % len(HORARIOS)

    inicio = FECHA_INICIO + timedelta(weeks=semanas_transcurridas)
    fin = inicio + timedelta(days=6)

    return numero_semana, inicio, fin, HORARIOS[posicion]


def mostrar_horario():
    numero, inicio, fin, horario = obtener_horario()

    document.querySelector("#week-number").innerText = f"Semana {numero}"
    document.querySelector("#week-dates").innerText = (
        f"{inicio.strftime('%d/%m/%Y')} — {fin.strftime('%d/%m/%Y')}"
    )

    contenedor = document.querySelector("#people")
    contenedor.innerHTML = ""

    iconos = {
        "Lavar los platos": "🍽️",
        "Botar la basura": "🗑️",
        "Descanso": "☕",
    }
    clases = {
        "Lavar los platos": "dishes",
        "Botar la basura": "trash",
        "Descanso": "rest",
    }

    for persona, tarea in horario.items():
        tarjeta = document.createElement("article")
        tarjeta.className = "person-card"
        tarjeta.innerHTML = f"""
            <div class="person-avatar">{persona[0].upper()}</div>
            <div class="person-info">
                <h2>{persona}</h2>
                <p class="task {clases[tarea]}">
                    <span>{iconos[tarea]}</span> {tarea}
                </p>
            </div>
        """
        contenedor.appendChild(tarjeta)

    document.querySelector("#status").innerText = (
        "La rotación se calcula automáticamente según la fecha actual."
    )


mostrar_horario()
