from lab1_2_3 import calc_expression
from lab1_2_2 import calc_days

# Введення дійсного числа з перевіркою обмеження
def read_float(prompt, min_val=None):
    while True:
        try:
            value = float(input(prompt).replace(",", "."))
            if min_val is not None and value < min_val:
                print(f"Помилка: число має бути не меншим за {min_val}.")
                continue
            return value
        except ValueError:
            print("Помилка: введіть число.")

# Головне меню програми
while True:
    print("\n1 - Обчислити вираз (√x + y²) / 3")
    print("2 - Задача про спортсмена (50 км)")
    print("0 - Вихід")
    choice = input("Оберіть дію: ").strip()

    if choice == "1":
        x = read_float("Введіть x (>= 0): ", min_val=0)
        y = read_float("Введіть y: ")
        result = calc_expression(x, y)
        print(f"Результат: {result:.4f}")

    elif choice == "2":
        days, total, schedule = calc_days(10, 10, 50)
        print(f"\n{'День':>4} | {'За день (км)':>12} | {'Сумарно (км)':>12}")
        print("-" * 34)
        for d, daily, cum in schedule:
            print(f"{d:>4} | {daily:>12.2f} | {cum:>12.2f}")
        print(f"\nСпортсмен подолає 50 км за {days} дн. (сумарно {total:.2f} км).")

    elif choice == "0":
        print("Роботу завершено.")
        break

    else:
        print("Помилка: оберіть 1, 2 або 0.")