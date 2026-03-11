from fastapi import FastAPI
from infrastructure.repository import *

app = FastAPI()


@app.post("/pacientes")
def crear_paciente(nombre: str, edad: int, sintoma: str):
    paciente_id = guardar_paciente(nombre, edad, sintoma)

    return {
        "mensaje": "Paciente registrado",
        "id": paciente_id
    }


@app.get("/pacientes")
def listar_pacientes():
    return obtener_pacientes()


@app.get("/pacientes/{id}")
def obtener_un_paciente(id: int):
    return obtener_paciente(id)


@app.put("/pacientes/{id}")
def actualizar_un_paciente(id: int, nombre: str, edad: int, sintoma: str):
    actualizar_paciente(id, nombre, edad, sintoma)

    return {"mensaje": "Paciente actualizado"}


@app.delete("/pacientes/{id}")
def eliminar_un_paciente(id: int):
    eliminar_paciente(id)

    return {"mensaje": "Paciente eliminado"}
