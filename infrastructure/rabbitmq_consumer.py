import pika
import json
from txt_generator import generar_txt

def callback(ch, method, properties, body):

    data = json.loads(body)

    generar_txt(data)

def consumir():

    connection = pika.BlockingConnection(
        pika.ConnectionParameters("localhost")
    )

    channel = connection.channel()

    channel.queue_declare(queue="cola_triaje")

    channel.basic_consume(
        queue="cola_triaje",
        on_message_callback=callback,
        auto_ack=True
    )

    print("Esperando mensajes...")
    channel.start_consuming()

consumir()
