import random
import time


# Часть 0. Данные из задания (порядок строк не менять!)
def make_data():
    random.seed(42)
    base = [random.randint(0, 9999) for _ in range(5000)]
    data = {
        "A_random": base,
        "B_sorted": sorted(base),
        "C_reverse": sorted(base, reverse=True),
        "D_nearly": None,
        "E_dups": [random.randint(0, 49) for _ in range(5000)],
    }
    d = sorted(base)
    for _ in range(50):
        i = random.randint(0, len(d) - 2)
        d[i], d[i + 1] = d[i + 1], d[i]
    data["D_nearly"] = d
    return data


# Часть 1. Базовая сортировка
def bubble_sort(a):
    a = a.copy()
    cmp_count = 0
    swap_count = 0
    for end in range(len(a) - 1, 0, -1):
        for j in range(end):
            cmp_count += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swap_count += 1
    return a, cmp_count, swap_count


# Модификация 1: флаг раннего выхода
def bubble_flag(a):
    a = a.copy()
    cmp_count = 0
    swap_count = 0
    for end in range(len(a) - 1, 0, -1):
        swapped = False
        for j in range(end):
            cmp_count += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swap_count += 1
                swapped = True
        if not swapped:
            break
    return a, cmp_count, swap_count


# Модификация 2: граница последнего обмена
def bubble_border(a):
    a = a.copy()
    cmp_count = 0
    swap_count = 0
    end = len(a) - 1
    while end > 0:
        last = 0
        for j in range(end):
            cmp_count += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swap_count += 1
                last = j
        end = last
    return a, cmp_count, swap_count


def run(sort, values):
    start = time.perf_counter()
    result, cmp_count, swap_count = sort(values)
    seconds = time.perf_counter() - start
    assert result == sorted(values), "Ошибка сортировки"
    return cmp_count, swap_count, seconds


def main():
    data = make_data()
    n = 5000
    print("Ожидаемое число сравнений:", n * (n - 1) // 2)
    for sort in (bubble_sort, bubble_flag, bubble_border):
        print("\n" + sort.__name__)
        print(f"{'набор':10} {'сравнения':>10} {'обмены':>10} {'время, с':>9}  проверка")
        for name, values in data.items():
            c, s, t = run(sort, values)
            print(f"{name:10} {c:10} {s:10} {t:9.4f}  OK")


if __name__ == "__main__":
    main()