import math
from collections import Counter
import heapq

def shannon_entropy(probabilities):
    """Расчёт энтропии Шеннона."""
    return -sum(p * math.log2(p) for p in probabilities if p > 0)

def self_information(p):
    """Расчёт собственной информации."""
    return -math.log2(p) if p > 0 else float('inf')

def huffman_code(symbols, probabilities):
    """Построение кода Хаффмана."""
    # Создаём список узлов: (вероятность, индекс, символ/узел)
    heap = []
    for i, (sym, prob) in enumerate(zip(symbols, probabilities)):
        heapq.heappush(heap, (prob, i, sym))
    
    # Строим дерево
    while len(heap) > 1:
        prob1, idx1, node1 = heapq.heappop(heap)
        prob2, idx2, node2 = heapq.heappop(heap)
        new_node = (node1, node2)
        heapq.heappush(heap, (prob1 + prob2, idx1, new_node))
    
    # Извлекаем корень
    _, _, root = heap[0]
    
    # Рекурсивный обход дерева для получения кодов
    codes = {}
    def traverse(node, code):
        if isinstance(node, str):
            codes[node] = code
        else:
            traverse(node[0], code + '0')
            traverse(node[1], code + '1')
    
    traverse(root, '')
    return codes

def main():
    # Данные варианта 1
    symbols = ['A', 'B', 'C', 'D', 'E']
    probabilities = [0.45, 0.25, 0.20, 0.07, 0.03]
    
    print("=" * 60)
    print("ЛАБОРАТОРНАЯ РАБОТА №1")
    print("Расчёт информационных характеристик источника")
    print("=" * 60)
    
    # 1. Расчёт собственной информации
    print("\n1. СОБСТВЕННАЯ ИНФОРМАЦИЯ СИМВОЛОВ:")
    print("-" * 40)
    for sym, p in zip(symbols, probabilities):
        I = self_information(p)
        print(f"  {sym}: P = {p:.2f}, I = {I:.3f} бит")
    
    # 2. Расчёт энтропии
    H = shannon_entropy(probabilities)
    print(f"\n2. ЭНТРОПИЯ ИСТОЧНИКА:")
    print(f"   H(X) = {H:.3f} бит/сообщение")
    
    # 3. Максимальная энтропия
    n = len(symbols)
    H_max = math.log2(n)
    print(f"\n3. МАКСИМАЛЬНАЯ ЭНТРОПИЯ:")
    print(f"   H_max = log2({n}) = {H_max:.3f} бит/сообщение")
    
    # 4. Избыточность
    R = 1 - H / H_max
    print(f"\n4. ИЗБЫТОЧНОСТЬ ИСТОЧНИКА:")
    print(f"   R = {R:.3f} = {R*100:.1f}%")
    
    # 5. Код Хаффмана
    print("\n5. КОД ХАФФМАНА:")
    print("-" * 40)
    codes = huffman_code(symbols, probabilities)
    
    # Сортируем символы для вывода
    table = sorted(zip(symbols, probabilities), key=lambda x: -x[1])
    
    print(f"{'Символ':<8} {'Вероятность':<12} {'Код':<12} {'Длина':<8}")
    print("-" * 40)
    total_len = 0
    for sym, p in table:
        code = codes[sym]
        length = len(code)
        total_len += p * length
        print(f"{sym:<8} {p:<12.2f} {code:<12} {length:<8}")
    
    # 6. Средняя длина кода
    print(f"\n6. СРЕДНЯЯ ДЛИНА КОДОВОГО СЛОВА:")
    print(f"   L_ср = {total_len:.3f} бит")
    
    # 7. Эффективность кода
    efficiency = H / total_len
    print(f"\n7. ЭФФЕКТИВНОСТЬ КОДА:")
    print(f"    = {efficiency:.3f} = {efficiency*100:.1f}%")
    
    # 8. Вывод
    print("\n" + "=" * 60)
    print("ВЫВОД:")
    print(f"  Энтропия источника H(X) = {H:.3f} бит/сообщение")
    print(f"  Средняя длина кода Хаффмана L_ср = {total_len:.3f} бит")
    print(f"  Эффективность кода  = {efficiency*100:.1f}%")
    print(f"  Код Хаффмана обеспечивает сжатие на {100 - efficiency*100:.1f}%")
    print("  по сравнению с равномерным кодированием (2 бита на символ).")
    print("=" * 60)

if __name__ == "__main__":
    main()
