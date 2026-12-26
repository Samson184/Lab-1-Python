# Обчислення значення X залежно від a та b
def calculate_x(a, b):
    if a > b:
        return a * b - 1
    elif a == b:
        return 255
    else:
        return (a - 5) / b


# Побудова піраміди з цілих чисел
def build_pyramid(n):
    width = len(str(n))
    for i in range(1, n + 1):
        num = n - i + 1
        row = []
        for j in range(n, 0, -1):
            if j > i:
                row.append(" " * width)
            else:
                row.append(f"{num:>{width}}")
        print(" ".join(row)[width - 1:])


# Введення та перевірка числа a
while True:
    try:
        a = float(input("Введіть a (> 0): ").replace(",", "."))
        if a > 0:
            break
        print("Помилка: число має бути додатним.")
    except ValueError:
        print("Помилка: введіть число.")

# Введення та перевірка числа b
while True:
    try:
        b = float(input("Введіть b (> 0): ").replace(",", "."))
        if b > 0:
            break
        print("Помилка: число має бути додатним.")
    except ValueError:
        print("Помилка: введіть число.")

# Обчислення і виведення X
print(f"X = {calculate_x(a, b):g}")

# Введення та перевірка числа N
while True:
    try:
        n = int(input("Введіть N (від 1 до 10): "))
        if 1 <= n <= 10:
            break
        print("Помилка: N має бути від 1 до 10.")
    except ValueError:
        print("Помилка: введіть ціле число.")

# Виведення піраміди
build_pyramid(n)