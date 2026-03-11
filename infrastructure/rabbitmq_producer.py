import pika
import json

def enviar_mensaje(datos):

    connection = pika.BlockingConnection(
        pika.ConnectionParameters("localhost")
    )

    channel = connection.channel()

    channel.queue_declare(queue="cola_triaje")

    channel.basic_publish(
        exchange="",
        routing_key="cola_triaje",
        body=json.dumps(datos)
    )

    connection.close()
