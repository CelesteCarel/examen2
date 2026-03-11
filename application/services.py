from datetime import datetime

def calcular_prioridad(edad, sintoma):

    if "pecho" in sintoma.lower():
        return "CRITICO"

    if edad > 60:
        return "ALTA"

    return "MEDIA"


def generar_triaje(edad, sintoma):
    prioridad = calcular_prioridad(edad, sintoma)

    return {
        "prioridad": prioridad,
        "fecha": str(datetime.now())
    }
