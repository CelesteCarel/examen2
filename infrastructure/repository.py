from infrastructure.database import get_connection


def guardar_paciente(nombre, edad, sintoma):
    conn = get_connection()
    cursor = conn.cursor()

    query = "INSERT INTO pacientes (nombre, edad, sintoma) VALUES (%s,%s,%s)"
    cursor.execute(query, (nombre, edad, sintoma))

    conn.commit()
    paciente_id = cursor.lastrowid

    cursor.close()
    conn.close()

    return paciente_id


def obtener_pacientes():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM pacientes")
    pacientes = cursor.fetchall()

    cursor.close()
    conn.close()

    return pacientes


def obtener_paciente(id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM pacientes WHERE id=%s", (id,))
    paciente = cursor.fetchone()

    cursor.close()
    conn.close()

    return paciente


def actualizar_paciente(id, nombre, edad, sintoma):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    UPDATE pacientes
    SET nombre=%s, edad=%s, sintoma=%s
    WHERE id=%s
    """

    cursor.execute(query, (nombre, edad, sintoma, id))

    conn.commit()

    cursor.close()
    conn.close()


def eliminar_paciente(id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM pacientes WHERE id=%s", (id,))

    conn.commit()

    cursor.close()
    conn.close()
