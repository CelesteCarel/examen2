import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="127.0.0.1",
        user="clinica_user",
        password="12345",
        database="clinica"
    )
