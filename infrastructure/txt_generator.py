def generar_txt(data):

    nombre = data["nombre"]

    archivo = f"triaje_{nombre}.txt"

    with open(archivo, "w") as f:

        f.write("FICHA DE TRIAJE\n")
        f.write(f"Paciente: {data['nombre']}\n")
        f.write(f"Edad: {data['edad']}\n")
        f.write(f"Sintoma: {data['sintoma']}\n")
        f.write(f"Prioridad: {data['prioridad']}\n")
        f.write(f"Fecha: {data['fecha']}\n")
