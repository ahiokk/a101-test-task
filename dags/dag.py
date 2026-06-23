from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator
import paho.mqtt.client as mqtt
import pendulum


def publish_surname():
    # в paho-mqtt со второй версии нужно явно указывать версию callback api, иначе ошибка
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    # брокер живет в том же контейнере, поэтому localhost
    client.connect(host='localhost', port=1883)
    # без цикла сообщение может не успеть уйти до disconnect 
    client.loop_start()
    info =client.publish(topic='candidates/surname', payload='Chikobava')
    info.wait_for_publish()
    client.loop_stop()
    client.disconnect()

with DAG(
    dag_id='surname',
    schedule=None, # по тз запускаем только вручную
    start_date=pendulum.datetime(2026,6,23,tz='UTC'),
    catchup=False, # не догоняем пропущенные прошлые запуски
) as dag:
    task = PythonOperator(
        task_id='surname_task',
        python_callable=publish_surname,
    )