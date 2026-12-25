# Лабораторная работа 6
#Костина К.С.
#Вариант 1
import zlib
from cryptography.fernet import Fernet


# Функция перевода символов AIS в биты
def ais_to_bits(text):
    bits = ""

    for symbol in text:
        value = ord(symbol) - 48
        bits += format(value, "06b")

    return bits


# Функция получения значения из битов
def get_value(bits):
    return int(bits, 2)


# Функция перевода дополнительного кода
def get_signed_value(bits):
    value = int(bits, 2)

    if bits[0] == "1":
        value = value - (2 ** len(bits))

    return value


# Функция расчета CRC-32
def calculate_crc32(data):
    return zlib.crc32(data)


def main():

    print("ЛАБОРАТОРНАЯ РАБОТА 6")
    print("Вариант 1")
    print("--------------------------------")

    # 1. Исходные данные AIS
    ais_text = "15Mg=@P0000000001"
    ais_text = ais_text.ljust(24, "0")

    print("Исходная строка AIS:", ais_text)

    # Перевод строки в биты
    bits = ais_to_bits(ais_text)

    print("\nБитовая последовательность:")
    print(bits)

    # 2. Декодирование данных
    mmsi = get_value(bits[8:38])

    lat_bits = bits[88:115]
    lon_bits = bits[115:143]
    sog_bits = bits[49:59]

    latitude = get_signed_value(lat_bits) / 600000
    longitude = get_signed_value(lon_bits) / 600000
    speed = get_value(sog_bits) / 10

    if lat_bits[0] == "1":
        lat_dir = "S"
    else:
        lat_dir = "N"

    if lon_bits[0] == "1":
        lon_dir = "W"
    else:
        lon_dir = "E"

    print("\n--- Декодированные данные ---")
    print("MMSI:", mmsi)
    print("Широта:", round(abs(latitude), 5), lat_dir)
    print("Долгота:", round(abs(longitude), 5), lon_dir)
    print("Скорость:", speed, "узлов")

    # 3. Формирование сообщения
    course = 180
    status = "UNDERWAY"

    original_msg = (
        f"ID:{mmsi}|LAT:{latitude:.5f}|"
        f"LON:{longitude:.5f}|COURSE:{course}|"
        f"SPEED:{speed}|STATUS:{status}"
    )

    print("\nИсходное сообщение:")
    print(original_msg)

    # 4. Сжатие данных
    compressed_data = zlib.compress(original_msg.encode("utf-8"))

    print("\nСжатый размер:", len(compressed_data), "байт")

    # 5. Шифрование
    key = Fernet.generate_key()
    cipher = Fernet(key)

    encrypted_data = cipher.encrypt(compressed_data)

    print("Зашифрованный размер:", len(encrypted_data), "байт")

    # 6. Вычисление CRC-32
    crc_checksum = calculate_crc32(encrypted_data)

    print("CRC-32 шифротекста:", crc_checksum)

    # 7. Имитация передачи с ошибкой
    print("\n--- Передача по каналу с ошибкой ---")

    tampered_data = bytearray(encrypted_data)
    tampered_data[-1] = tampered_data[-1] ^ 0xFF
    tampered_data = bytes(tampered_data)

    # 8. Проверка принятого сообщения
    received_crc = calculate_crc32(tampered_data)

    if received_crc != crc_checksum:
        print("ОШИБКА: CRC не совпадает!")
        print("Пакет поврежден. Требуется повторная передача.")

    else:
        print("CRC совпадает. Расшифровка...")

        decrypted_data = cipher.decrypt(tampered_data)
        decompressed_data = zlib.decompress(decrypted_data).decode("utf-8")

        print("Восстановленное сообщение:")
        print(decompressed_data)

    # 9. Передача без ошибки
    print("\n--- Передача без ошибки ---")

    received_data = encrypted_data
    received_crc = calculate_crc32(received_data)

    if received_crc == crc_checksum:
        print("CRC совпадает. Ошибок нет.")

        decrypted_data = cipher.decrypt(received_data)
        decompressed_data = zlib.decompress(decrypted_data).decode("utf-8")

        print("Восстановленное сообщение:")
        print(decompressed_data)

    else:
        print("Ошибка передачи данных.")


if __name__ == "__main__":
    main()
