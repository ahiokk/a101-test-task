FROM apache/airflow:3.2.2-python3.12

USER root
RUN apt-get update && apt-get install -y supervisor mosquitto

USER airflow
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY mosquitto.conf .
COPY supervisord.conf .

# базово в начале cmd вписывается 'airflow ...'. убираем, контейнер падает
ENTRYPOINT [] 
CMD ["supervisord", "-c", "/opt/airflow/supervisord.conf"]