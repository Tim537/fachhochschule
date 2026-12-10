import json
import logging
from logging.handlers import TimedRotatingFileHandler
import os
from pathlib import Path
import subprocess
import sys
import time

modus = "producer"
username = "ds123"
rotation = True 
ziel = "ds123@gswabu:/home/ds123/temperaturlogs/"

ordner = Path(__file__).resolve().parent
log_dir = ordner / "logs"
topic = f"{username}-cpu-temp"

if modus in ("producer", "consumer"):
    beispiel = ordner / "kafka-python-example"
    sys.path.insert(0, str(beispiel))
    os.chdir(beispiel)
    from confluent_kafka import Consumer, Producer
    from oauth_config import oauth_config

if modus == "producer":
    import requests

    url = "http://infbdt-monitor.hochschule-trier.de:9090/api/v1/query?query=ipmi_temperature_celsius%7Bname=%20%27CPU1%20Temp%27%7D"
    producer = Producer(oauth_config | {"client.id": f"{username}-temp-producer"})

    while True:
        antwort = requests.get(url, timeout=10)
        antwort.raise_for_status()
        for result in antwort.json()["data"]["result"]:
            rechner = result["metric"]["instance"]
            zeitstempel, temperatur = result["value"]
            messwert = {"rechner": rechner, "zeitstempel": zeitstempel, "temperatur": temperatur}
            producer.produce(topic, key=rechner, value=json.dumps(messwert))
        producer.flush()
        time.sleep(60)

elif modus == "consumer":
    log_dir.mkdir(exist_ok=True)
    logdatei = log_dir / "temp.log"
    if rotation:
        handler = TimedRotatingFileHandler(logdatei, when="H", encoding="utf-8", utc=True)
    else:
        handler = logging.FileHandler(logdatei, encoding="utf-8")
    logging.basicConfig(level=logging.INFO, format="%(message)s", handlers=[handler])

    consumer = Consumer(oauth_config | {
        "group.id": f"{username}-temp",
        "auto.offset.reset": "earliest",
    })
    consumer.subscribe([topic])
    try:
        while True:
            msg = consumer.poll(1.0)
            if msg is None:
                continue
            if msg.error():
                print(msg.error())
                continue
            messwert = json.loads(msg.value())
            logging.info("{rechner}\t{zeitstempel}\t{temperatur}".format_map(messwert))
    finally:
        consumer.close()

elif modus == "sync":
    subprocess.run(
        ["rsync", "-av", "--include=/temp.log.*", "--exclude=*", f"{log_dir}/", ziel],
        check=True,
    )
