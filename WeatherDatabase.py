
import requests
import sqlite3
import time
from datetime import datetime


# Місто для отримання погоди
CITY = "Zhytomyr"

# Створення бази даних
connection = sqlite3.connect("weather.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS weather (
    date_time TEXT,
    temperature REAL
)
""")

connection.commit()


# Отримання погоди
def get_weather():
    url = f"https://wttr.in/{CITY}?format=j1"

    try:
        response = requests.get(url, timeout=20)
        response.raise_for_status()

        data = response.json()

        temperature = float(
            data["current_condition"][0]["temp_C"]
        )

        date_time = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        return date_time, temperature

    except Exception as error:
        print("Помилка отримання погоди:", error)
        return None


# Запис інформації в базу даних
def save_weather(date_time, temperature):
    cursor.execute(
        "INSERT INTO weather VALUES (?, ?)",
        (date_time, temperature)
    )

    connection.commit()


# Основна програма
print("Програма моніторингу погоди")
print("Місто:", CITY)
print("Оновлення кожні 30 хвилин")
print("Для зупинки натисніть Ctrl + C")
print("--------------------------------")

try:
    while True:
        weather = get_weather()

        if weather:
            date_time, temperature = weather

            save_weather(date_time, temperature)

            print("Дата і час:", date_time)
            print("Температура:", temperature, "°C")
            print("Дані збережено в базу даних!")
            print("--------------------------------")

        print("Наступне оновлення через 30 хвилин...")
        time.sleep(1800)

except KeyboardInterrupt:
    print("\nПрограму зупинено користувачем.")

finally:
    connection.close()
    print("З'єднання з базою даних закрито.")
