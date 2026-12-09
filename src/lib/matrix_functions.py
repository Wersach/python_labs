def min_max(nums):
    """Возвращает кортеж (минимум, максимум). Пустой список вызывает ValueError."""
    if len(nums) == 0:
        raise ValueError("список пуст")
    minimum = nums[0]
    maximum = nums[0]
    for num in nums:
        if num < minimum:
            minimum = num
        if num > maximum:
            maximum = num
    return minimum, maximum


def unique_sorted(nums):
    """Возвращает уникальные значения списка по возрастанию."""
    unique = []
    for num in nums:
        if num not in unique:
            unique.append(num)
    n = len(unique)
    i = 0
    while i < n:
        j = 0
        while j < n - i - 1:
            if unique[j] > unique[j + 1]:
                unique[j], unique[j + 1] = unique[j + 1], unique[j]
            j += 1
        i += 1
    return unique


def flatten(mat):
    """Собирает список списков или кортежей в один список. Иначе TypeError."""
    result = []
    for row in mat:
        if type(row) != list and type(row) != tuple:
            raise TypeError("строка матрицы должна быть списком или кортежем")
        for x in row:
            result.append(x)
    return result

def check_rect(mat):
    """Проверяет, что все строки одной длины. Иначе ValueError."""
    for row in mat:
        if len(row) != len(mat[0]):
            raise ValueError("матрица рваная")


def transpose(mat):
    """Меняет строки и столбцы местами. Рваная матрица вызывает ValueError."""
    check_rect(mat)
    if len(mat) == 0:
        return []
    result = []
    for col in range(len(mat[0])):
        new_row = []
        for row in mat:
            new_row.append(row[col])
        result.append(new_row)
    return result


def row_sums(mat):
    """Сумма по каждой строке. Рваная матрица вызывает ValueError."""
    check_rect(mat)
    sums = []
    for row in mat:
        total = 0
        for x in row:
            total += x
        sums.append(total)
    return sums


def col_sums(mat):
    """Сумма по каждому столбцу. Рваная матрица вызывает ValueError."""
    return row_sums(transpose(mat))

def format_record(rec):
    """Возвращает строку вида: Иванов И.И., гр. BIVT-25, GPA 4.60.

    ValueError: в ФИО меньше двух слов, пустая группа, GPA не от 0 до 5.
    TypeError: GPA не число.
    """
    fio, group, gpa = rec
    words = fio.split()
    if len(words) < 2:
        raise ValueError("в ФИО должны быть фамилия и имя")
    if group.strip() == "":
        raise ValueError("пустая группа")
    if type(gpa) != int and type(gpa) != float:
        raise TypeError("GPA должен быть числом")
    if gpa < 0 or gpa > 5:
        raise ValueError("GPA должен быть от 0 до 5")

    initials = ""
    for word in words[1:3]:
        initials += word[0].upper() + "."
    return f"{words[0].capitalize()} {initials}, гр. {group.strip()}, GPA {gpa:.2f}"