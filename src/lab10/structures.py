from collections import deque

PAIRS = {")": "(", "]": "[", "}": "{"}
OPENING = "([{"


def _check_stack(st) -> None:
    if type(st) != list:
        raise TypeError(f"st: ожидался list, получено {st!r}")


def _check_queue(q) -> None:
    if type(q) != deque:
        raise TypeError(f"q: ожидался deque, получено {q!r}")


def stack_push(st: list, item) -> None:
    """Кладёт item на вершину стека (в конец списка), O(1).

    Меняет st и возвращает None, как list.append.
    TypeError: st не list.
    """
    _check_stack(st)
    st.append(item)


def stack_pop(st: list):
    """Снимает верхний элемент и возвращает его, O(1).

    TypeError: st не list. IndexError: стек пуст.
    """
    _check_stack(st)
    if len(st) == 0:
        raise IndexError("стек пуст: нечего снимать")
    return st.pop()


def stack_peek(st: list):
    """Возвращает верхний элемент, не снимая его, O(1).

    Если стек пуст, возвращает None (поэтому None, положенный в стек,
    отличить от пустого стека нельзя: для этого есть stack_is_empty).
    TypeError: st не list.
    """
    _check_stack(st)
    if len(st) == 0:
        return None
    return st[-1]


def stack_is_empty(st: list) -> bool:
    """True, если в стеке нет элементов. TypeError: st не list."""
    _check_stack(st)
    return len(st) == 0


def queue_enqueue(q: deque, item) -> None:
    """Добавляет item в конец очереди, O(1). TypeError: q не deque."""
    _check_queue(q)
    q.append(item)


def queue_dequeue(q: deque):
    """Берёт элемент из начала очереди и возвращает его, O(1).

    TypeError: q не deque. IndexError: очередь пуста.
    """
    _check_queue(q)
    if len(q) == 0:
        raise IndexError("очередь пуста: некого брать")
    return q.popleft()


def queue_peek(q: deque):
    """Возвращает первый элемент, не забирая его, O(1).

    Если очередь пуста, возвращает None (как и stack_peek).
    TypeError: q не deque.
    """
    _check_queue(q)
    if len(q) == 0:
        return None
    return q[0]


def queue_is_empty(q: deque) -> bool:
    """True, если в очереди нет элементов. TypeError: q не deque."""
    _check_queue(q)
    return len(q) == 0


def is_balanced(s: str) -> bool:
    """Правильная ли скобочная последовательность для (), [], {}.

    Один проход со стеком, O(n). Остальные символы игнорируются.
    False в трёх случаях: закрывающая скобка при пустом стеке,
    вершина стека не её пара, в конце стек не пуст. Пустая строка даёт True.
    TypeError: s не строка.
    """
    if type(s) != str:
        raise TypeError(f"s: ожидалась строка, получено {s!r}")
    st = []
    for ch in s:
        if ch in OPENING:
            stack_push(st, ch)
        elif ch in PAIRS:
            if stack_is_empty(st) or stack_peek(st) != PAIRS[ch]:
                return False
            stack_pop(st)
    return stack_is_empty(st)


def show_error(func, *args) -> None:
    """Вызывает func(*args) и печатает результат или какая ошибка получилась."""
    try:
        print(func(*args))
    except (TypeError, ValueError, IndexError) as e:
        print(type(e).__name__ + ":", e)


if __name__ == "__main__":
    print("Стек")
    st = []
    for x in [1, 2, 3]:
        stack_push(st, x)
    print("после push 1, 2, 3:", st)
    print("peek:", stack_peek(st), "| pop:", stack_pop(st), "| pop:", stack_pop(st), "| осталось:", st)
    stack_pop(st)
    print("пустой стек: is_empty =", stack_is_empty(st), "| peek =", stack_peek(st))
    print("pop из пустого стека:", end=" ")
    show_error(stack_pop, st)

    print()
    print("Очередь")
    q = deque()
    for x in ["Аня", "Боря", "Вика"]:
        queue_enqueue(q, x)
    print("после enqueue:", list(q))
    print("peek:", queue_peek(q), "| dequeue:", queue_dequeue(q), "| осталось:", list(q))
    queue_dequeue(q)
    queue_dequeue(q)
    print("пустая очередь: is_empty =", queue_is_empty(q), "| peek =", queue_peek(q))
    print("dequeue из пустой очереди:", end=" ")
    show_error(queue_dequeue, q)

    print()
    print("is_balanced")
    for text in ["([]{})", "([)]", "((", "))", "", "a(b[c]d)e", "{[()]}"]:
        print(f"  {text!r:<12} -> {is_balanced(text)}")

    print()
    print("Ошибки")
    print("стек не list:", end=" ")
    show_error(stack_push, "abc", 1)
    print("очередь не deque:", end=" ")
    show_error(queue_enqueue, [], 1)
    print("is_balanced(5):", end=" ")
    show_error(is_balanced, 5)
