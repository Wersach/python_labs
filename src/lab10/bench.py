import timeit
from collections import deque

from src.lab04.io_txt_csv import write_csv
from src.lab10.linked_list import ll_prepend
from src.lab10.structures import queue_dequeue, queue_enqueue

SIZES = [10_000, 100_000]


def measure(stmt: str, setup: str, n: int, repeat: int = 3) -> float:
    """Лучшее время одного запуска stmt в секундах (минимум из repeat повторов).

    setup выполняется перед каждым повтором и в замер не входит.
    """
    env = {"n": n, "deque": deque, "ll_prepend": ll_prepend,
           "queue_enqueue": queue_enqueue, "queue_dequeue": queue_dequeue}
    times = timeit.repeat(stmt, setup=setup, globals=env, number=1, repeat=repeat)
    return round(min(times), 6)


def bench_queue(n: int) -> tuple:
    """n раз list.pop(0) против n раз deque.popleft() на очереди из n элементов."""
    t_list = measure("for _ in range(n): lst.pop(0)", "lst = list(range(n))", n)
    t_deque = measure("for _ in range(n): dq.popleft()", "dq = deque(range(n))", n)
    return ("очередь: pop(0) / popleft()", n, t_list, t_deque)


def bench_prepend(n: int) -> tuple:
    """n раз list.insert(0, x) против n раз head = ll_prepend(head, x) с пустого списка."""
    t_list = measure("for i in range(n): lst.insert(0, i)", "lst = []", n)
    t_ll = measure("for i in range(n): head = ll_prepend(head, i)", "head = None", n)
    return ("вставка в начало: insert(0) / ll_prepend", n, t_list, t_ll)


def print_table(rows: list[tuple]) -> None:
    """Печатает замеры таблицей: операция, n, list, deque/ll, во сколько раз."""
    print(f"{'операция':<42} {'n':>8} {'list, с':>12} {'deque/ll, с':>12} {'раз':>8}")
    print("-" * 86)
    for operation, n, t_list, t_other in rows:
        print(f"{operation:<42} {n:>8} {t_list:>12.6f} {t_other:>12.6f} {t_list / t_other:>8.1f}")


if __name__ == "__main__":
    rows = []
    for n in SIZES:
        rows.append(bench_queue(n))
    for n in SIZES:
        rows.append(bench_prepend(n))

    print_table(rows)
    csv_rows = []
    for operation, n, t_list, t_other in rows:
        csv_rows.append((operation, n, f"{t_list:.6f}", f"{t_other:.6f}", f"{t_list / t_other:.1f}"))
    write_csv(csv_rows, "data/lab10/bench.csv",
              header=("operation", "n", "list_seconds", "deque_or_ll_seconds", "ratio"))
    print()
    print("Записано в data/lab10/bench.csv")
