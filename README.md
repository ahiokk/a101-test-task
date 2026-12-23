# Airflow and MQTT in one container

[Read in Russian](README_RU.md)

For this A101 take-home assignment, I built a container that runs Apache Airflow and the Eclipse Mosquitto MQTT broker. Triggering the `surname` DAG publishes my surname to `candidates/surname`. The Python subscriber prints the message it receives.

[Supervisor](supervisord.conf) starts both processes. The assignment called for one container. For a production deployment I would run the scheduler and the broker as separate services so they could restart independently.

## Follow a message through the system

1. [Both processes are running](pics/%D0%BA%D0%BE%D0%BD%D1%82%D0%B5%D0%B9%D0%BD%D0%B5%D1%80_%D1%81_%D0%B4%D0%B2%D1%83%D0%BC%D1%8F_%D0%BF%D1%80%D0%BE%D1%86%D0%B5%D1%81%D1%81%D0%B0%D0%BC%D0%B8_%D0%B2%D0%BD%D1%83%D1%82%D1%80%D0%B8.png) in the container.
2. [Airflow completes the DAG run](pics/%D1%83%D1%81%D0%BF%D0%B5%D1%88%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%83%D1%81%D0%BA_%D0%B2_Airflow.png). The publisher is in [dags/dag.py](dags/dag.py).
3. [The subscriber receives the surname](pics/%D0%BF%D0%BE%D0%B4%D0%BF%D0%B8%D1%81%D1%87%D0%B8%D0%BA_%D0%BF%D0%BE%D0%BB%D1%83%D1%87%D0%B8%D0%BB_%D1%84%D0%B0%D0%BC%D0%B8%D0%BB%D0%B8%D1%8E.png). See [subscriber.py](subscriber.py) for the client.

The screenshots show the original run in Russian.
