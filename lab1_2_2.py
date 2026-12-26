# Підрахунок днів до досягнення цільової сумарної дистанції
def calc_days(first_day=10, percent=10, target=50):
    day = 1
    daily = first_day
    total = first_day
    schedule = [(day, daily, total)]

    while total < target:
        day += 1
        daily *= 1 + percent / 100
        total += daily
        schedule.append((day, daily, total))

    return day, total, schedule