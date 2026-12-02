
from datetime import datetime


def write_log(message):
    timestamp = datetime.now().strftime("%d.%m.%Y %H:%M:%S")

    with open("diagnostic_log.txt", "a", encoding="utf-8") as file:
        file.write(f"[{timestamp}] {message}\n")
