"""Лабораторна робота 1. Варіант 3: Перевірка контрольної цифри ISBN-10."""


def isbn10_valid(isbn: str) -> bool:
    """Перевірити контрольну цифру 10-значного ISBN; контрольний символ може бути X.

    Передумови:
        - isbn має бути рядком (str).
    Постумови:
        - Повертається True, якщо рядок містить лише цифри 0–9 (або 'X'/'x' на 10-й позиції),
          дефіси та пробіли, має рівно 10 знаків ISBN і зважена сума кратна 11.
        - Інакше повертається False.
    """
    if not isinstance(isbn, str):
        raise TypeError("Вхідний аргумент isbn має бути рядком (str).")

    values: list[int] = []
    for ch in isbn:
        if "0" <= ch <= "9":
            values.append(int(ch))
        elif ch in ("X", "x"):
            if len(values) != 9:
                return False
            values.append(10)
        elif ch in ("-", " "):
            continue
        else:
            return False

    if len(values) != 10:
        return False

    total = 0
    for idx, val in enumerate(values):
        total += val * (10 - idx)

    return total % 11 == 0


def isbn10_valid_counted(isbn: str) -> tuple[bool, int]:
    """Варіант isbn10_valid з підрахунком кроків (перевірок символів та обчислень)."""
    steps = 1  # перевірка isinstance
    if not isinstance(isbn, str):
        raise TypeError("Вхідний аргумент isbn має бути рядком (str).")

    values: list[int] = []
    for ch in isbn:
        steps += 1  # перевірка символу
        if "0" <= ch <= "9":
            values.append(int(ch))
        elif ch in ("X", "x"):
            steps += 1
            if len(values) != 9:
                return False, steps
            values.append(10)
        elif ch in ("-", " "):
            continue
        else:
            return False, steps

    steps += 1  # перевірка len(values) == 10
    if len(values) != 10:
        return False, steps

    total = 0
    for idx, val in enumerate(values):
        steps += 1  # множення на вагу 10 - idx
        total += val * (10 - idx)

    steps += 1  # перевірка % 11 == 0
    return total % 11 == 0, steps


def _run_tests() -> None:
    # 1. Контрольний приклад з варіанта 3
    assert isbn10_valid("0-306-40615-2") is True
    # 2. Без дефісів
    assert isbn10_valid("0306406152") is True
    # 3. З пробілами
    assert isbn10_valid("0 306 40615 2") is True
    # 4. Контрольний символ X (велика та мала літера)
    assert isbn10_valid("0-8044-2957-X") is True
    assert isbn10_valid("0-8044-2957-x") is True
    # 5. Помилкова контрольна цифра
    assert isbn10_valid("0-306-40615-3") is False
    # 6. X не на останній позиції (порушення правила)
    assert isbn10_valid("X-306-40615-2") is False
    assert isbn10_valid("0-8044-295X-0") is False
    # 7. Порожній рядок (граничний)
    assert isbn10_valid("") is False
    # 8. Лише дефіси та пробіли
    assert isbn10_valid("---   ---") is False
    # 9. Коротший (9 цифр) і довший (11 цифр)
    assert isbn10_valid("0-306-40615") is False
    assert isbn10_valid("0-306-40615-20") is False
    # 10. Недопустимий символ
    assert isbn10_valid("0-306-40615-A") is False

    # 11–14. Недопустимий тип входу
    for bad in (None, 306406152, ["0306406152"], b"0306406152"):
        try:
            isbn10_valid(bad)  # type: ignore[arg-type]
        except TypeError:
            pass
        else:
            raise AssertionError(f"Очікувався TypeError для {bad!r}")


if __name__ == "__main__":
    _run_tests()
    print("усі тести пройдено")

    sample_isbn = "0-306-40615-2"
    for count in (1, 100, 10_000):
        total_steps = 0
        for _ in range(count):
            ok, st = isbn10_valid_counted(sample_isbn)
            assert ok is True
            total_steps += st
        print(f"count={count}: total_steps={total_steps}")
