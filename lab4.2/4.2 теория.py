# Лабораторная работа 4.2
# Вариант 1
# Костина К.С
# Функция деления по модулю 2
def crc_division(data, generator):
    data = list(data)
    n = len(generator)

    for i in range(len(data) - n + 1):
        if data[i] == '1':
            for j in range(n):
                data[i + j] = str(int(data[i + j]) ^ int(generator[j]))

    return "".join(data[-(n - 1):])


# Функция расчета CRC
def calculate_crc(data, generator):
    r = len(generator) - 1
    data = data + "0" * r

    remainder = crc_division(data, generator)

    return data[:-r] + remainder


# Функция проверки сообщения
def check_crc(data, generator):
    remainder = crc_division(data, generator)

    if remainder == "0" * (len(generator) - 1):
        return "Ошибок нет"
    else:
        return "Обнаружена ошибка, остаток: " + remainder


# Исходные данные для варианта 1
data = "101100"
generator = "1101"

print("Лабораторная работа 4.2")
print("Вариант 1")
print("--------------------------------")

print("Исходные данные:", data)
print("Порождающий полином:", generator)

# Расчет CRC
tx_data = calculate_crc(data, generator)

print("\nПередаваемая последовательность:", tx_data)

# Изменение одного бита
rx_data = list(tx_data)

if rx_data[2] == '0':
    rx_data[2] = '1'
else:
    rx_data[2] = '0'

rx_data = "".join(rx_data)

print("Принятая последовательность с ошибкой:", rx_data)

# Проверка сообщения с ошибкой
print("Результат проверки:", check_crc(rx_data, generator))

# Проверка сообщения без ошибки
print("\nПроверка сообщения без ошибки:")
print("Результат проверки:", check_crc(tx_data, generator))
