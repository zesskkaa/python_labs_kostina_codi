# Лабораторная работа 5
# Вариант 1
# Костина К.С

import hashlib
import hmac

# Секретный ключ
SECRET_KEY = b'super_secret_ship_key'


def create_message(ship_id, coord, course):
    return f"ID:{ship_id}|COORD:{coord}|COURSE:{course}"


def compute_hash(message):
    return hashlib.sha256(message.encode()).hexdigest()


def compute_mac(message, key):
    return hmac.new(key, message.encode(), hashlib.sha256).hexdigest()


def main():
    # 1. Исходные данные
    ship_id = "987654321"
    orig_coord = "50°00'N, 30°00'E"
    course = "180"

    message = create_message(ship_id, orig_coord, course)

    print("Исходное сообщение:", message)

    # 2. Вычисление хэша и MAC
    orig_hash = compute_hash(message)
    orig_mac = compute_mac(message, SECRET_KEY)

    print("Хэш SHA-256:", orig_hash[:16], "...")
    print("MAC:", orig_mac[:16], "...")

    # 3. Передача сообщения
    tx_packet = {
        "msg": message,
        "hash": orig_hash,
        "mac": orig_mac
    }

    print("\nСообщение отправлено.")

    # 4. Подмена координат
    forged_coord = "51°00'N, 31°00'E"
    forged_msg = create_message(ship_id, forged_coord, course)

    forged_packet = {
        "msg": forged_msg,
        "hash": orig_hash,
        "mac": orig_mac
    }

    print("\n[Атака] Подмененное сообщение:", forged_msg)

    # 5. Проверка на приемной стороне
    rx_msg = forged_packet["msg"]
    rx_hash = forged_packet["hash"]
    rx_mac = forged_packet["mac"]

    # Проверка хэша
    calc_hash = compute_hash(rx_msg)

    if calc_hash != rx_hash:
        print("Хэш не совпадает! Обнаружена подмена данных.")
    else:
        print("Хэш совпадает.")

    # Проверка MAC
    calc_mac = compute_mac(rx_msg, SECRET_KEY)

    if not hmac.compare_digest(calc_mac, rx_mac):
        print("MAC не совпадает! Обнаружена подмена данных.")
    else:
        print("MAC совпадает.")

    # 6. Проверка исходного сообщения без атаки
    print("\nПроверка сообщения без атаки:")

    rx_msg = tx_packet["msg"]
    rx_hash = tx_packet["hash"]
    rx_mac = tx_packet["mac"]

    if compute_hash(rx_msg) == rx_hash:
        print("Хэш совпадает.")
    else:
        print("Хэш не совпадает.")

    if hmac.compare_digest(compute_mac(rx_msg, SECRET_KEY), rx_mac):
        print("MAC совпадает. Сообщение подлинное.")
    else:
        print("MAC не совпадает.")


if __name__ == "__main__":
    main()
