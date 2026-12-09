import csv
import os
from pathlib import Path

from src.lab04.io_txt_csv import ensure_parent_dir
from src.lab08.models import STUDENT_FIELDS, student_from_dict, validate_student
from src.lib.io_helpers import check_path

HEADER = STUDENT_FIELDS


def ensure_storage(path: str) -> None:
    """Создаёт CSV с одним заголовком, если файла ещё нет (и каталоги к нему).

    TypeError: путь не строка. ValueError: не .csv.
    """
    check_path(path, ".csv")
    if Path(path).exists():
        return
    ensure_parent_dir(path)
    with open(path, "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow(HEADER)


def load_students(path: str) -> list[dict]:
    """Читает все записи из CSV, каждую строку проверяет через student_from_dict.

    TypeError: путь не строка. FileNotFoundError: нет файла. ValueError: не .csv,
    нет заголовка, заголовок не fio,birthdate,group,gpa, строка не совпадает
    с заголовком по длине или запись неверная (с номером строки данных).
    """
    check_path(path, ".csv")
    with open(path, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        fieldnames = reader.fieldnames

    if fieldnames is None:
        raise ValueError("в файле нет заголовка")
    if list(fieldnames) != list(HEADER):
        raise ValueError(f"заголовок должен быть {','.join(HEADER)}, а не {','.join(fieldnames)}")

    students = []
    for i, row in enumerate(rows, start=1):
        if None in row or None in row.values():
            raise ValueError(f"строка данных №{i}: не совпадает с заголовком по длине")
        try:
            students.append(student_from_dict(row))
        except ValueError as e:
            raise ValueError(f"строка данных №{i}: {e}")
    return students


def save_students(path: str, students: list[dict]) -> None:
    """Перезаписывает файл целиком: заголовок и все записи.

    ValueError: не .csv или запись неверная (с номером). Если запись неверная,
    файл не меняется.
    """
    check_path(path, ".csv")
    for i, rec in enumerate(students):
        try:
            validate_student(rec)
        except ValueError as e:
            raise ValueError(f"запись №{i}: {e}")

    ensure_parent_dir(path)
    tmp = path + ".tmp"  # пишем во временный файл рядом с базой
    try:
        with open(tmp, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=STUDENT_FIELDS)
            writer.writeheader()
            writer.writerows(students)
        os.replace(tmp, path)  # всё получилось: подменяем старый файл целиком
    except Exception:
        if os.path.exists(tmp):
            os.remove(tmp)  # не получилось: убираем временный, старый цел
        raise


def list_students(path: str, sort_by=None) -> list[dict]:
    """Все студенты. sort_by: None, "fio" или "gpa" (по возрастанию).

    ValueError: неизвестное значение sort_by.
    """
    if sort_by not in (None, "fio", "gpa"):
        raise ValueError(f"sort_by должен быть None, 'fio' или 'gpa', а не {sort_by!r}")
    students = load_students(path)
    if sort_by == "fio":
        return sorted(students, key=lambda s: s["fio"].lower())
    if sort_by == "gpa":
        return sorted(students, key=lambda s: s["gpa"])  # gpa уже float, не строка
    return students


def find_students(path: str, substr: str) -> list[dict]:
    """Записи, у которых substr входит в fio (регистр не важен)."""
    if type(substr) != str:
        raise ValueError("substr должна быть строкой")
    needle = substr.casefold()
    return [s for s in load_students(path) if needle in s["fio"].casefold()]


def add_student(path: str, student: dict) -> None:
    """Проверяет запись и дописывает её в конец (файл создаётся, если его нет).

    ValueError: запись неверная, файл не меняется.
    """
    validate_student(student)
    ensure_storage(path)
    students = load_students(path)
    students.append(student)
    save_students(path, students)


def remove_student(path: str, fio: str) -> int:
    """Удаляет ВСЕ записи с таким fio, возвращает сколько удалено."""
    students = load_students(path)
    kept = [s for s in students if s["fio"] != fio]
    removed = len(students) - len(kept)
    if removed > 0:
        save_students(path, kept)
    return removed


def update_student(path: str, fio: str, **fields) -> bool:
    """Обновляет поля ПЕРВОЙ записи с таким fio. True, если запись найдена.

    KeyError: неизвестное поле. ValueError: результат не прошёл validate_student
    (тогда файл не меняется).
    """
    unknown = [key for key in fields if key not in STUDENT_FIELDS]
    if unknown:
        raise KeyError(f"неизвестные поля {unknown}, допустимые: {list(STUDENT_FIELDS)}")
    students = load_students(path)
    for i, s in enumerate(students):
        if s["fio"] == fio:
            new = dict(s)
            new.update(fields)
            validate_student(new)
            students[i] = new
            save_students(path, students)
            return True
    return False
