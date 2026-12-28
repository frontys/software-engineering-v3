# Блок-схема (ISO 5807, Mermaid)

```mermaid
flowchart TD
    S([Початок isbn10_valid]) --> IN[/Вхід: isbn/]
    IN --> C1{isinstance isbn, str ?}
    C1 -- Ні --> ERR([Викинути TypeError])
    C1 -- Так --> L1{Є наступний символ ch у isbn ?}
    L1 -- Так --> C2{ch цифра 0..9 ?}
    C2 -- Так --> ADD[Додати int ch до values] --> L1
    C2 -- Ні --> C3{ch є 'X' або 'x' ?}
    C3 -- Так --> C4{len values == 9 ?}
    C4 -- Так --> ADDX[Додати 10 до values] --> L1
    C4 -- Ні --> RETF1[/Вивести: False/] --> E([Кінець])
    C3 -- Ні --> C5{ch є '-' або ' ' ?}
    C5 -- Так --> L1
    C5 -- Ні --> RETF1
    L1 -- Ні --> C6{len values == 10 ?}
    C6 -- Ні --> RETF2[/Вивести: False/] --> E
    C6 -- Так --> L2{Для idx, val у values}
    L2 -- Так --> SUM[total += val * 10 - idx] --> L2
    L2 -- Ні --> RET[/Вивести: total % 11 == 0/] --> E
```

| Ромб | Умова в коді (рядок `algo.py`) |
|---|---|
| `isinstance isbn, str ?` | `if not isinstance(isbn, str):` (рядок 15) |
| `Є наступний символ ch у isbn ?` | `for ch in isbn:` (рядок 19) |
| `ch цифра 0..9 ?` | `if "0" <= ch <= "9":` (рядок 20) |
| `ch є 'X' або 'x' ?` | `elif ch in ("X", "x"):` (рядок 22) |
| `len values == 9 ?` | `if len(values) != 9:` (рядок 23) |
| `ch є '-' або ' ' ?` | `elif ch in ("-", " "):` (рядок 26) |
| `len values == 10 ?` | `if len(values) != 10:` (рядок 31) |
| `Для idx, val у values` | `for idx, val in enumerate(values):` (рядок 35) |
