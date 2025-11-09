import requests
import time
import json
import os

# ===== ТВОИ ДАННЫЕ =====
TOKEN = "8450628451:AAHZvbKTUXDbUVWXCusDz_IMEickWIIScgY"
CHAT_ID = 7711373753
# =======================

SENT_FILE = "sent.json"

# Создаём файл для хранения уже отправленных IDO
if not os.path.exists(SENT_FILE):
    with open(SENT_FILE, "w") as f:
        json.dump([], f)

# Функция отправки сообщений в Telegram
def send_message(text):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": str(text)}
    response = requests.post(url, json=payload)
    print("Отправлено сообщение, статус:", response.status_code, response.text)

# Функция получения IDO с CryptoRank
def get_cryptorank_ido():
    try:
        url = "https://api.cryptorank.io/v1/ieo"
        r = requests.get(url)
        data = r.json()
        return data.get("data", [])
    except Exception as e:
        print("Ошибка при получении IDO:", e)
        return []

# Основной цикл бота
def main():
    send_message("В процессе")
    while True:
        # Загружаем уже отправленные IDO
        with open(SENT_FILE, "r") as f:
            sent = json.load(f)

        ido_list = get_cryptorank_ido()

        for ido in ido_list:
            name = ido.get("name", "Unknown")
            date = ido.get("date", "Unknown")
            link = ido.get("overview", "")

            key = name + date
            if key in sent:
                continue  # Уже отправляли

            msg = f"🚀 Новый IDO найден!\nНазвание: {name}\nДата: {date}\n{link}"
            send_message(msg)
            sent.append(key)

        # Сохраняем обновлённый список
        with open(SENT_FILE, "w") as f:
            json.dump(sent, f)

        # Ждём 60 секунд
        time.sleep(60)

if __name__ == "__main__":
    main()
