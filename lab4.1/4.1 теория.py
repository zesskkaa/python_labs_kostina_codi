# Лабораторная работа 4.1
# Вариант 1
# Костина К.С
# Алгоритмы сжатия RLE и LZW

# Исходная строка
text = "11111111000000001111111100000000"


#  Алгоритм RLE 

# Сжатие RLE
def rle_encode(data):
    encoding = []
    i = 0

    while i < len(data):
        count = 1

        while i + 1 < len(data) and data[i] == data[i + 1]:
            count += 1
            i += 1

        encoding.append((count, data[i]))
        i += 1

    return encoding


# Восстановление RLE
def rle_decode(data):
    decoding = ""

    for count, symbol in data:
        decoding += symbol * count

    return decoding


#  Алгоритм LZW 

# Сжатие LZW
def lzw_compress(uncompressed):
    dictionary = {chr(i): i for i in range(256)}
    dict_size = 256

    w = ""
    result = []

    for c in uncompressed:
        wc = w + c

        if wc in dictionary:
            w = wc
        else:
            result.append(dictionary[w])
            dictionary[wc] = dict_size
            dict_size += 1
            w = c

    if w:
        result.append(dictionary[w])

    return result


# Восстановление LZW
def lzw_decompress(compressed):
    if not compressed:
        return ""

    dictionary = {i: chr(i) for i in range(256)}
    dict_size = 256

    w = chr(compressed[0])
    result = [w]

    for k in compressed[1:]:
        if k in dictionary:
            entry = dictionary[k]
        elif k == dict_size:
            entry = w + w[0]
        else:
            raise ValueError("Некорректный LZW-код")

        result.append(entry)
        dictionary[dict_size] = w + entry[0]
        dict_size += 1
        w = entry

    return "".join(result)


#  Тестирование программы 

print("ЛАБОРАТОРНАЯ РАБОТА 4.1")
print("Вариант 1")
print("-" * 45)

print("Исходная строка:", text)
print("Длина исходной строки:", len(text), "символов")


# RLE
rle_enc = rle_encode(text)
rle_dec = rle_decode(rle_enc)

print("\n--- АЛГОРИТМ RLE ---")
print("Сжатый код:", rle_enc)
print("Количество пар:", len(rle_enc))
print("Размер сжатых данных:", len(rle_enc) * 2, "байт")
print("Восстановленная строка:", rle_dec)
print("Проверка восстановления:", rle_dec == text)

rle_ratio = len(text) / (len(rle_enc) * 2)
print("Коэффициент сжатия RLE:", round(rle_ratio, 2))


# LZW
lzw_enc = lzw_compress(text)
lzw_dec = lzw_decompress(lzw_enc)

print("\n--- АЛГОРИТМ LZW ---")
print("LZW-коды:", lzw_enc)
print("Количество кодов:", len(lzw_enc))
print("Размер сжатых данных:", len(lzw_enc) * 2, "байт")
print("Восстановленная строка:", lzw_dec)
print("Проверка восстановления:", lzw_dec == text)

lzw_ratio = len(text) / (len(lzw_enc) * 2)
print("Коэффициент сжатия LZW:", round(lzw_ratio, 2))


#  Итоговый вывод 

print("\n--- ИТОГОВЫЙ ВЫВОД ---")

if rle_dec == text and lzw_dec == text:
    print("Оба алгоритма восстановили исходную строку правильно.")
else:
    print("Обнаружена ошибка восстановления.")

if rle_ratio > lzw_ratio:
    print("Для данного варианта эффективнее алгоритм RLE.")
elif lzw_ratio > rle_ratio:
    print("Для данного варианта эффективнее алгоритм LZW.")
else:
    print("Оба алгоритма показали одинаковый результат.")
