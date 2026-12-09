## ЛР9 — «База данных» на CSV: CRUD-функции и CLI

### **Запуск**

Все команды из корня репозитория.

```
python -m src.lab09.cli_students add --fio "Сидорова Анна" --birthdate 2007-09-20 --group БИВТ-26-6-1 --gpa 3.75
python -m src.lab09.cli_students list --sort gpa
python -m src.lab09.cli_students find --q иван
python -m src.lab09.cli_students update --fio "Иванов Иван" --gpa 4.9
python -m src.lab09.cli_students remove --fio "Петров Пётр"
python -m src.lab09.cli_students --help
```

У каждой команды есть `--db` (путь к хранилищу, по умолчанию `data/lab09/students.csv`).

### **Хранилище**

CSV с заголовком `fio,birthdate,group,gpa`, кодировка UTF-8. CSV не умеет менять одну строку на месте, поэтому каждая изменяющая операция (`add`, `remove`, `update`) устроена одинаково: загрузить весь файл в список словарей, изменить список в памяти, записать файл целиком заново. Читающие операции (`list`, `find`) файл не трогают. Путь к файлу все функции получают первым аргументом, это и есть общее состояние группы функций.

### **Функции (group.py)**

| Функция | Что делает |
|---|---|
| `ensure_storage(path)` | если файла нет, создаёт его с заголовком (и недостающие папки) |
| `load_students(path)` | читает CSV через `DictReader`, каждую строку проверяет через `student_from_dict` из ЛР8 |
| `save_students(path, students)` | проверяет все записи и перезаписывает файл через `DictWriter` (`newline=""`, UTF-8) |
| `add_student(path, student)` | проверяет запись (`validate_student`), дописывает в конец |
| `list_students(path, sort_by=None)` | все записи; `sort_by` равно `None`, `"fio"` или `"gpa"` (по возрастанию) |
| `find_students(path, substr)` | записи, где подстрока входит в `fio` без учёта регистра |
| `remove_student(path, fio)` | удаляет все записи с таким `fio`, возвращает сколько удалено |
| `update_student(path, fio, **fields)` | обновляет первую запись с таким `fio`, возвращает `True`, если нашли, иначе `False` |

### **Ошибки и допущения**

- Из CSV всё приходит строками. `gpa` приводится к float в `student_from_dict` (ЛР8), поэтому при сортировке по `gpa` сравниваются числа, а не строки: как строки `"4.3" > "10.0"`.
- `load_students`: нет файла `FileNotFoundError`; пустой файл (нет заголовка), заголовок не `fio,birthdate,group,gpa` (лишние или чужие колонки), строка не совпадает с заголовком по длине, неверная запись `ValueError` с номером строки данных. Файл с одним заголовком это пустая база, возвращается `[]`.
- Путь не строка `TypeError`, не `.csv` `ValueError`.
- `list_students`: неизвестный `sort_by` `ValueError`. `update_student`: неизвестное поле `KeyError`, результат не прошёл валидацию `ValueError`.
- Если запись неверная, файл не меняется: проверка идёт до записи.
- Дубликаты `fio` не запрещены, поэтому `remove_student` удаляет все совпадения, а `update_student` меняет только первое.
- CLI: ошибки данных, нет файла, студент не найден печатаются в stderr с кодом 1; ошибки argparse (неверные или пропущенные аргументы, `--sort age`, `update` без полей) дают код 2. `gpa` в CLI принимается как float, `--gpa 7` отвергает `make_student`.

### **Сценарий из команд**

Начальный `data/lab09/students.csv`:

```
fio,birthdate,group,gpa
Иванов Иван,2007-10-10,БИВТ-26-6-1,4.3
Петров Пётр,2006-11-02,БИВТ-26-6-2,4.8
```

```
> python -m src.lab09.cli_students add --fio "Сидорова Анна" --birthdate 2007-09-20 --group БИВТ-26-6-1 --gpa 3.75
Добавлен: Сидорова А. (БИВТ-26-6-1), 19 лет, GPA 3.75

> python -m src.lab09.cli_students list
Иванов И. (БИВТ-26-6-1), 19 лет, GPA 4.30
Петров П. (БИВТ-26-6-2), 20 лет, GPA 4.80
Сидорова А. (БИВТ-26-6-1), 19 лет, GPA 3.75

> python -m src.lab09.cli_students list --sort gpa
Сидорова А. (БИВТ-26-6-1), 19 лет, GPA 3.75
Иванов И. (БИВТ-26-6-1), 19 лет, GPA 4.30
Петров П. (БИВТ-26-6-2), 20 лет, GPA 4.80

> python -m src.lab09.cli_students find --q ИВАН
Иванов И. (БИВТ-26-6-1), 19 лет, GPA 4.30

> python -m src.lab09.cli_students update --fio "Иванов Иван" --gpa 4.9
Обновлено: Иванов Иван

> python -m src.lab09.cli_students remove --fio "Петров Пётр"
Удалено записей: 1

> python -m src.lab09.cli_students list
Иванов И. (БИВТ-26-6-1), 19 лет, GPA 4.90
Сидорова А. (БИВТ-26-6-1), 19 лет, GPA 3.75
```

Итоговый `data/lab09/students.csv`:

```
fio,birthdate,group,gpa
Иванов Иван,2007-10-10,БИВТ-26-6-1,4.9
Сидорова Анна,2007-09-20,БИВТ-26-6-1,3.75
```

### **Добавление, список и сортировка**

![alt text](../../images/lab09/img01.png)

### **Поиск, обновление, удаление**

![alt text](../../images/lab09/img02.png)

### **Ошибка: неверный gpa**

![alt text](../../images/lab09/img03.png)

### **Справка --help**

![alt text](../../images/lab09/img04.png)
