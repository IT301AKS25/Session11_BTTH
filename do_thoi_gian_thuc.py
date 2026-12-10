
import time
from statistics import median

from phong_thi import ExamRoom


def move_ai(room):
    """Cách làm ban đầu của AI."""
    queue = list(room.waiting)
    moved = []

    while queue:
        moved.append(queue.pop(0))

    room.waiting.clear()
    return moved


def move_fixed(room):
    """Cách đã sửa bằng deque.popleft()."""
    moved = []

    while room.waiting:
        moved.append(room.waiting.popleft())

    return moved


def measure(func, n):
    times = []

    for _ in range(5):
        room = ExamRoom(capacity=n + 1)
        room.waiting.extend(
            f"HV{i:04d}" for i in range(n)
        )

        start = time.perf_counter()
        func(room)
        elapsed = time.perf_counter() - start

        times.append(elapsed * 1000)

    return median(times)


if __name__ == "__main__":
    sizes = [25_000, 50_000, 100_000]

    previous_ai = None
    previous_fixed = None

    print(f"{'n':>10} | {'AI (ms)':>12} | {'Tỉ lệ':>8} | "
          f"{'Sửa (ms)':>12} | {'Tỉ lệ':>8}")

    for n in sizes:
        ai_time = measure(move_ai, n)
        fixed_time = measure(move_fixed, n)

        ai_ratio = (
            ai_time / previous_ai if previous_ai else 0
        )
        fixed_ratio = (
            fixed_time / previous_fixed if previous_fixed else 0
        )

        print(
            f"{n:>10,} | {ai_time:>12.3f} | "
            f"{ai_ratio:>8.2f} | {fixed_time:>12.3f} | "
            f"{fixed_ratio:>8.2f}"
        )

        previous_ai = ai_time
        previous_fixed = fixed_time
