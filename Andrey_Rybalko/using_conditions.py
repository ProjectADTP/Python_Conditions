def get_sum_even():
    return sum(range(2, 101, 2))


def get_list_odd_squares():
    return [n**2 for n in range(1, 11)]


def get_count_of_entered_numbers():
    numbers = []

    while True:
        try:
            number = int(input("Введите целое число:"))
            if number < 0:
                break
            numbers.append(number)
        except ValueError:
            print("Ошибка! Ожидается ввод целого числа!")

    return len(numbers)

print(get_sum_even())
print(get_list_odd_squares())
print("Количество введённых чисел:", get_count_of_entered_numbers())