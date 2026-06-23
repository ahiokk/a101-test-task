import paho.mqtt.client as mqtt


def on_connect(client, userdata, flags, reason_code, properties):
    print("Подключился к брокеру, жду сообщения в топике candidates/surname")
    client.subscribe("candidates/surname")


def on_message(client, userdata, msg):
    print(f"Топик: {msg.topic}\nСообщение: {msg.payload.decode('utf-8')}")


client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_connect = on_connect
client.on_message = on_message
client.connect("localhost", 1883)
client.loop_forever()
