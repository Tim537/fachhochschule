import requests
import json
import time
from datetime import datetime

while True:
    cpu_text = requests.get("http://infbdt-monitor.hochschule-trier.de:9090/api/v1/query?query=ipmi_temperature_celsius%7Bname=%20%27CPU1%20Temp%27%7D").text
    cpu_json = json.loads(cpu_text)

    time_str = datetime.now().strftime("%Y%m%d%H")

    logs = []

    for result in cpu_json["data"]["result"]:
        logs.append(f"{result["metric"]["instance"]}\t{result["value"][0]}\t{result["value"][1]} ")

    with open(f"templog-{time_str}", "a") as log_file:
        for log in logs:
            log_file.write(log + "\n")

    time.sleep(60)