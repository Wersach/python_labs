from src.lab10.structures import show_error


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def ll_from_list(values: list) -> Node | None:
    """Собирает список из обычного list, O(n). Пустой list даёт None.

    TypeError: values не list.
    """
    if type(values) != list:
        raise TypeError(f"values: ожидался list, получено {values!r}")
    head = None
    for value in reversed(values):
        head = Node(value, head)
    return head


def ll_to_list(head: Node | None) -> list:
    """Значения от головы к хвосту, O(n)."""
    result = []
    cur = head
    while cur is not None:
        result.append(cur.value)
        cur = cur.next
    return result


def ll_length(head: Node | None) -> int:
    """Количество узлов, проходом от головы, O(n)."""
    count = 0
    cur = head
    while cur is not None:
        count += 1
        cur = cur.next
    return count


def ll_prepend(head: Node | None, value) -> Node:
    """Добавляет value в начало за O(1). Возвращает НОВУЮ голову: head = ll_prepend(head, x)."""
    return Node(value, head)


def ll_append(head: Node | None, value) -> Node:
    """Добавляет value в конец, O(n) проходом от головы. Возвращает голову.

    Для пустого списка голова новая.
    """
    new = Node(value)
    if head is None:
        return new
    cur = head
    while cur.next is not None:
        cur = cur.next
    cur.next = new
    return head


def ll_insert(head: Node | None, idx: int, value) -> Node:
    """Вставляет value так, чтобы он оказался на позиции idx, O(idx). Возвращает голову.

    Можно вставить в начало (idx == 0) и в конец (idx == длина списка).
    TypeError: idx не int. IndexError: idx вне диапазона [0, длина].
    """
    if type(idx) != int:
        raise TypeError(f"idx: ожидалось целое, получено {idx!r}")
    if idx < 0:
        raise IndexError(f"idx: ожидалось от 0, получено {idx}")
    if idx == 0:
        return ll_prepend(head, value)
    cur = head
    for _ in range(idx - 1):
        if cur is None:
            raise IndexError(f"idx: {idx} больше длины списка")
        cur = cur.next
    if cur is None:
        raise IndexError(f"idx: {idx} больше длины списка")
    cur.next = Node(value, cur.next)
    return head


def ll_remove(head: Node | None, value) -> Node | None:
    """Удаляет первое вхождение value, O(n). Возвращает голову (она может смениться).

    ValueError: такого значения нет в списке (как у list.remove).
    """
    prev = None
    cur = head
    while cur is not None:
        if cur.value == value:
            if prev is None:
                return cur.next
            prev.next = cur.next
            return head
        prev = cur
        cur = cur.next
    raise ValueError(f"значения {value!r} нет в списке")


def ll_reverse(head: Node | None) -> Node | None:
    """Разворачивает список на месте тремя ссылками prev / cur / nxt, O(n), память O(1).

    Возвращает новую голову (бывший хвост): head = ll_reverse(head).
    """
    prev = None
    cur = head
    while cur is not None:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev


def ll_repr(head: Node | None) -> str:
    """Строка вида [1] -> [2] -> [3] -> None; пустой список даёт None."""
    parts = []
    cur = head
    while cur is not None:
        parts.append(f"[{cur.value}]")
        cur = cur.next
    parts.append("None")
    return " -> ".join(parts)


if __name__ == "__main__":
    print("Сборка и обход")
    head = ll_from_list([1, 2, 3])
    print("ll_from_list([1, 2, 3]):", ll_repr(head))
    print("ll_to_list:", ll_to_list(head), "| ll_length:", ll_length(head))
    print("пустой список:", ll_repr(ll_from_list([])))

    print()
    print("Добавление и удаление")
    head = ll_prepend(head, 0)
    print(f"{'ll_prepend(head, 0)':<24}", ll_repr(head))
    head = ll_append(head, 4)
    print(f"{'ll_append(head, 4)':<24}", ll_repr(head))
    head = ll_insert(head, 2, 99)
    print(f"{'ll_insert(head, 2, 99)':<24}", ll_repr(head))
    head = ll_remove(head, 99)
    print(f"{'ll_remove(head, 99)':<24}", ll_repr(head))
    head = ll_remove(head, 0)
    print(f"{'ll_remove(head, 0)':<24}", ll_repr(head), "(голова сменилась)")

    print()
    print("Разворот")
    print("до ll_reverse:   ", ll_repr(head))
    head = ll_reverse(head)
    print("после ll_reverse:", ll_repr(head))
    print("пустой список:   ", ll_repr(ll_reverse(None)))

    print()
    print("Ошибки")
    print("ll_insert(head, 10, 5):", end=" ")
    show_error(ll_insert, head, 10, 5)
    print("ll_insert(head, -1, 5):", end=" ")
    show_error(ll_insert, head, -1, 5)
    print("ll_insert(head, '1', 5):", end=" ")
    show_error(ll_insert, head, "1", 5)
    print("ll_remove(head, 42):", end=" ")
    show_error(ll_remove, head, 42)
    print("ll_from_list((1, 2)):", end=" ")
    show_error(ll_from_list, (1, 2))
