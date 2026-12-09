import argparse
import sys

from src.lab08.models import format_student, make_student
from src.lab09.group import (
    add_student, find_students, list_students, remove_student, update_student,
)

DEFAULT_DB = "data/lab09/students.csv"


def build_parser() -> argparse.ArgumentParser:
    """Описывает команды add, list, find, remove, update; у каждой есть --db."""
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--db", default=DEFAULT_DB, help="путь к CSV-хранилищу")

    parser = argparse.ArgumentParser(
        prog="python -m src.lab09.cli_students",
        description="База студентов на CSV: добавить, показать, найти, удалить, обновить",
    )
    sub = parser.add_subparsers(dest="command", required=True, metavar="команда")

    p = sub.add_parser("add", parents=[common], help="добавить студента")
    p.add_argument("--fio", required=True, help="ФИО")
    p.add_argument("--birthdate", required=True, help="дата рождения YYYY-MM-DD")
    p.add_argument("--group", required=True, help="группа")
    p.add_argument("--gpa", required=True, type=float, help="средний балл 0..5")

    p = sub.add_parser("list", parents=[common], help="показать всех студентов")
    p.add_argument("--sort", choices=["fio", "gpa"], help="сортировка")

    p = sub.add_parser("find", parents=[common], help="найти по подстроке в ФИО")
    p.add_argument("--q", required=True, help="подстрока (регистр не важен)")

    p = sub.add_parser("remove", parents=[common], help="удалить по ФИО")
    p.add_argument("--fio", required=True, help="ФИО (точно)")

    p = sub.add_parser("update", parents=[common], help="обновить поля студента")
    p.add_argument("--fio", required=True, help="ФИО (точно)")
    p.add_argument("--birthdate", help="новая дата рождения")
    p.add_argument("--group", help="новая группа")
    p.add_argument("--gpa", type=float, help="новый средний балл")
    return parser


def print_students(students: list[dict]) -> None:
    if len(students) == 0:
        print("Студентов нет")
    for s in students:
        print(format_student(s))


def main() -> None:
    """Разбирает аргументы и вызывает нужную функцию из group.py."""
    parser = build_parser()
    args = parser.parse_args()

    try:
        if args.command == "add":
            student = make_student(args.fio, args.birthdate, args.group, args.gpa)
            add_student(args.db, student)
            print("Добавлен:", format_student(student))
        elif args.command == "list":
            print_students(list_students(args.db, args.sort))
        elif args.command == "find":
            print_students(find_students(args.db, args.q))
        elif args.command == "remove":
            print("Удалено записей:", remove_student(args.db, args.fio))
        else:
            fields = {}
            for key in ("birthdate", "group", "gpa"):
                if getattr(args, key) is not None:
                    fields[key] = getattr(args, key)
            if len(fields) == 0:
                parser.error("update: укажите хотя бы одно из --birthdate, --group, --gpa")
            if update_student(args.db, args.fio, **fields):
                print("Обновлено:", args.fio)
            else:
                print(f"Ошибка: студент не найден: {args.fio}", file=sys.stderr)
                sys.exit(1)
    except FileNotFoundError:
        print(f"Ошибка: файл не найден: {args.db}", file=sys.stderr)
        sys.exit(1)
    except KeyError as e:
        print(f"Ошибка: {e.args[0]}", file=sys.stderr)
        sys.exit(1)
    except ValueError as e:
        print(f"Ошибка в данных: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
