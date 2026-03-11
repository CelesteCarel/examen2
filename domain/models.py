class Paciente:
    def __init__(self, nombre, edad, sintoma):
        self.nombre = nombre
        self.edad = edad
        self.sintoma = sintoma


class Triaje:
    def __init__(self, paciente_id, prioridad, fecha):
        self.paciente_id = paciente_id
        self.prioridad = prioridad
        self.fecha = fecha
