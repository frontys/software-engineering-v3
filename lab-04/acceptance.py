"""Виконувана приймальна модель для варіанта 3: Майстер-клас."""
from collections import defaultdict
from dataclasses import dataclass, field


@dataclass(frozen=True)
class WorkshopRequest:
    id: str
    invite_code: str
    start: int         # хвилини [0, 90)
    end: int           # хвилини (0, 90]
    participants: int  # >= 1


@dataclass
class WorkshopDesk:
    capacity: int = 12
    assistants: int = 0
    valid_codes: set[str] = field(default_factory=lambda: {"INV-01", "INV-02", "INV-03", "INV-04"})
    accepted: dict[str, WorkshopRequest] = field(default_factory=dict)
    audit_log: list[str] = field(default_factory=list)

    def peak_load(self, extra: WorkshopRequest | None = None) -> int:
        changes: dict[int, int] = defaultdict(int)
        items = list(self.accepted.values()) + ([extra] if extra is not None else [])
        for r in items:
            changes[r.start] += r.participants
            changes[r.end] -= r.participants
        occupied = self.assistants
        peak = occupied
        for t in sorted(changes):
            occupied += changes[t]
            if occupied > peak:
                peak = occupied
        return peak

    def decide(self, req: WorkshopRequest) -> str:
        if not isinstance(req.id, str) or not req.id.strip():
            return "invalid-id"
        if not isinstance(req.invite_code, str) or req.invite_code not in self.valid_codes:
            return "invalid-invite"
        if (
            isinstance(req.start, bool)
            or isinstance(req.end, bool)
            or not isinstance(req.start, int)
            or not isinstance(req.end, int)
            or not (0 <= req.start < req.end <= 90)
        ):
            return "invalid-time"
        if isinstance(req.participants, bool) or not isinstance(req.participants, int) or req.participants < 1:
            return "invalid-participants"
        if req.id in self.accepted:
            return "duplicate-retry" if self.accepted[req.id] == req else "id-conflict"
        if self.peak_load(req) > self.capacity:
            return "room-full"
        return "accepted"

    def submit(self, req: WorkshopRequest) -> str:
        decision = self.decide(req)
        if decision == "accepted":
            self.accepted[req.id] = req
        self.audit_log.append(f"{req.id}:{req.invite_code}:[{req.start},{req.end})x{req.participants}->{decision}")
        return decision


def scenarios():
    # Контрольний сценарій: місткість 12; запрошення з валідним кодом; є 9 учасників [0,90)
    desk = WorkshopDesk(capacity=12, assistants=0)
    yield "T01", "R1", desk.submit(WorkshopRequest("X1", "BAD-CODE", 0, 30, 1)), "invalid-invite"
    yield "T02", "R1", desk.submit(WorkshopRequest("X2", "INV-01", 30, 30, 1)), "invalid-time"
    yield "T03", "R1", desk.submit(WorkshopRequest("X3", "INV-01", 0, 30, 0)), "invalid-participants"

    base9 = WorkshopRequest("BASE9", "INV-01", 0, 90, 9)
    yield "T04", "R2", desk.submit(base9), "accepted"
    # 4 учасники [30,50) конфліктують (9 + 4 = 13 > 12)
    yield "T05", "R2", desk.submit(WorkshopRequest("G4", "INV-02", 30, 50, 4)), "room-full"
    # 3 учасники [30,50) поміщаються (9 + 3 = 12 <= 12)
    yield "T06", "R2", desk.submit(WorkshopRequest("G3", "INV-02", 30, 50, 3)), "accepted"

    # Повтор і конфлікт ID + незмінність журналу
    yield "T07", "R3", desk.submit(base9), "duplicate-retry"
    yield "T08", "R3", desk.submit(WorkshopRequest("BASE9", "INV-01", 0, 90, 5)), "id-conflict"
    yield "T09", "R3", len(desk.accepted), 2

    # Обов'язковий експеримент: додати 2 асистентів, які теж займають місця (2 з 12)
    exp_desk = WorkshopDesk(capacity=12, assistants=2)
    assert exp_desk.submit(base9) == "accepted"  # 9 + 2 = 11 <= 12
    # Тепер 3 учасники [30,50) вже не поміщаються (9 + 3 + 2 = 14 > 12)
    yield "T10", "R4", exp_desk.submit(WorkshopRequest("G3", "INV-02", 30, 50, 3)), "room-full"
    # Поміщається лише 1 учасник (9 + 1 + 2 = 12 <= 12)
    yield "T11", "R4", exp_desk.submit(WorkshopRequest("G1", "INV-03", 30, 50, 1)), "accepted"
    yield "T12", "R5", len(desk.audit_log) == 8, True


def trace(requirements: set[str], tests: list[tuple[str, str, object, object]]) -> dict[str, list[str]]:
    edges: dict[str, set[str]] = defaultdict(set)
    for test_id, targets, *_ in tests:
        for key in targets.split(","):
            if key not in requirements:
                raise ValueError(f"{test_id}: невідома вимога {key}")
            edges[key].add(test_id)
    return {r: sorted(edges[r]) for r in sorted(requirements)}


if __name__ == "__main__":
    cases = list(scenarios())
    for test_id, req, got, expected in cases:
        print(f"{test_id} | {req} | {got} | {expected}")
        assert got == expected, f"{test_id}: очікувалось {expected!r}, отримано {got!r}"
    coverage = trace({"R1", "R2", "R3", "R4", "R5"}, cases)
    assert all(coverage.values()), "Не всі вимоги покрито тестами"
    print("Trace:", coverage)
    print("усі приймальні перевірки пройдено")
