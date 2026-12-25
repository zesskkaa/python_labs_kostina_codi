#Лабораторная работа 3.2
#Вариант-1
#Костина К.С

import math

def hamming_encode(data_bits):
    """Кодирование Хэмминга (определение позиций 1, 2, 4, 8...)."""
    m = len(data_bits)
    k = 0
    while 2**k < m + k + 1:
        k += 1
    n = m + k
    code = ['0'] * n
    #размещение информационных бит на позициях, не являющихся степенями двойки
    j = 0
    for i in range(1, n + 1):
        if (i & (i - 1)) != 0:  #если не степень двойки
            code[i-1] = data_bits[j]
            j += 1
    #вычисление проверочных бит
    for i in range(k):
        pos = 2**i
        parity = 0
        for j in range(1, n + 1):
            if (j & pos) != 0:  
                if j != pos:    # Исключаx сам проверочный бит
                    parity ^= int(code[j-1])
        code[pos-1] = str(parity)
    return "".join(code)

def hamming_decode(code):
    """Декодирование Хэмминга и поиск ошибки."""
    n = len(code)
    k = int(math.log2(n)) + 1
    syndrome = 0
    for i in range(k):
        pos = 2**i
        parity = 0
        for j in range(1, n + 1):
            if (j & pos) != 0:
                parity ^= int(code[j-1])
        if parity != 0:
            syndrome += pos

    if syndrome == 0:
        return code, "Ошибок нет"
    # Исправление ошибки
    err_pos = syndrome - 1
    fixed_code = list(code)
    fixed_code[err_pos] = '1' if fixed_code[err_pos] == '0' else '0'
    return "".join(fixed_code), f"Ошибка в позиции {syndrome}"

def poly_div_mod2(dividend, divisor):
    """Деление полиномов по модулю 2 (строковое представление)."""
    dividend = list(dividend)
    divisor = list(divisor)
    d_len = len(divisor)
    for i in range(len(dividend) - d_len + 1):
        if dividend[i] == '1':
            for j in range(d_len):
                dividend[i+j] = str((int(dividend[i+j]) ^ int(divisor[j])))
    # Остаток - последние d_len - 1 символов
    remainder = "".join(dividend[-(d_len-1):])
    return remainder

def cyclic_encode(data, generator="10011"):
    """Кодирование циклическим кодом."""
    k = len(generator) - 1
    shifted_data = data + "0" * k
    remainder = poly_div_mod2(shifted_data, generator)
    return data + remainder

def cyclic_decode(received, generator="10011"):
    """Обнаружение и исправление ошибки циклического кода."""
    k = len(generator) - 1
    n = len(received)
    # Проверка на наличие ошибки
    remainder = poly_div_mod2(received, generator)
    if remainder == "0" * k:
        return received, "Ошибок нет"
    # Поиск R0 (синдром ошибки в старшем разряде)
    # Для старшего разряда длина n: многочлен x^(n-1)
    poly_x = "1" + "0" * (n - 1)
    R0 = poly_div_mod2(poly_x, generator)
    # Сдвиги
    current_word = received
    shifts = 0
    while True:
        shifts += 1
        current_word = current_word[1:] + "0"
        R_curr = poly_div_mod2(current_word, generator)
        if R_curr == R0:
            break
    err_pos = shifts + 1
    # Исправление
    fixed_code = list(received)
    err_idx = err_pos - 1
    fixed_code[err_idx] = '1' if fixed_code[err_idx] == '0' else '0'
    return "".join(fixed_code), f"Ошибка в позиции {err_pos} (найдено за {shifts} сдвигов)"

def main():
    print("=" * 60)
    print("ЛАБОРАТОРНАЯ РАБОТА №3.2")
    print("Помехоустойчивое кодирование на Python")
    print("=" * 60)

    # --- ЧАСТЬ 1. ХЭММИНГ ---
    print("\nЧАСТЬ 1. КОД ХЭММИНГА")
    data_h = "000101"
    encoded_h = hamming_encode(data_h)
    print(f"Исходное слово: {data_h}")
    print(f"Кодовое слово:  {encoded_h}")
    # Внесение ошибки в позицию 5
    err_pos_h = 5
    err_h = list(encoded_h)
    err_h[err_pos_h-1] = '1' if err_h[err_pos_h-1] == '0' else '0'
    err_h = "".join(err_h)
    print(f"С ошибкой в {err_pos_h}: {err_h}")
    fixed_h, msg_h = hamming_decode(err_h)
    print(f"Исправлено:     {fixed_h}")
    print(f"Результат:      {msg_h}")

    # --- ЧАСТЬ 2. ЦИКЛИЧЕСКИЙ КОД ---
    print("\nЧАСТЬ 2. ЦИКЛИЧЕСКИЙ КОД")
    data_c = "100111"
    G = "10011" # x^4 + x + 1
    encoded_c = cyclic_encode(data_c, G)
    print(f"Исходное слово: {data_c}")
    print(f"Кодовое слово:  {encoded_c}")
    # Внесение ошибки в позицию 6
    err_pos_c = 6
    err_c = list(encoded_c)
    err_c[err_pos_c-1] = '1' if err_c[err_pos_c-1] == '0' else '0'
    err_c = "".join(err_c)
    print(f"С ошибкой в {err_pos_c}: {err_c}")
    fixed_c, msg_c = cyclic_decode(err_c, G)
    print(f"Исправлено:     {fixed_c}")
    print(f"Результат:      {msg_c}")

if __name__ == "__main__":
    main()
