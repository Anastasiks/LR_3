import logging
from typing import List, Optional, Callable


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%H:%M:%S",
)
log = logging.getLogger("sorting")

StepCB = Optional[Callable[[List[int]], None]]

# 1) ПУЗЫРЬКОВАЯ СОРТИРОВКА
def bubble_sort(a: List[int], step: StepCB = None) -> None:
    log.info("Bubble sort: start")
    n = len(a)
    if n < 2:
        log.info("Bubble sort: done")
        return
    swapped = True
    while swapped:
        swapped = False
        for i in range(n - 1):
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                swapped = True
                if step:
                    step(a)
        n -= 1
    log.info("Bubble sort: done")


# 2) СОРТИРОВКА ВЫБОРОМ
def selection_sort(a: List[int], step: StepCB = None) -> None:
    log.info("Selection sort: start")
    n = len(a)
    for i in range(n):
        m = i
        for j in range(i + 1, n):
            if a[j] < a[m]:
                m = j
        if m != i:
            a[i], a[m] = a[m], a[i]
            if step:
                step(a)
    log.info("Selection sort: done")


# 3) СОРТИРОВКА ВСТАВКАМИ
def insertion_sort(a: List[int], step: StepCB = None) -> None:
    log.info("Insertion sort: start")
    for i in range(1, len(a)):
        x = a[i]
        j = i - 1
        while j >= 0 and a[j] > x:
            a[j + 1] = a[j]
            j -= 1
            if step:
                step(a)
        a[j + 1] = x
        if step:
            step(a)
    log.info("Insertion sort: done")



# 4) ПИРАМИДАЛЬНАЯ (КУЧА)
def _heapify(a: List[int], n: int, i: int, step: StepCB) -> None:
    largest = i
    l, r = 2 * i + 1, 2 * i + 2
    if l < n and a[l] > a[largest]:
        largest = l
    if r < n and a[r] > a[largest]:
        largest = r
    if largest != i:
        a[i], a[largest] = a[largest], a[i]
        if step:
            step(a)
        _heapify(a, n, largest, step)

def heap_sort(a: List[int], step: StepCB = None) -> None:
    log.info("Heap sort: start")
    n = len(a)

    for i in range(n // 2 - 1, -1, -1):
        _heapify(a, n, i, step)

    for i in range(n - 1, 0, -1):
        a[i], a[0] = a[0], a[i]
        if step:
            step(a)
        _heapify(a, i, 0, step)
    log.info("Heap sort: done")


# 5) СОРТИРОВКА СЛИЯНИЕМ
def _merge(L: List[int], R: List[int]) -> List[int]:
    """Сливает два отсортированных списка в новый отсортированный список."""
    res: List[int] = []
    i = j = 0
    while i < len(L) and j < len(R):
        if L[i] <= R[j]:
            res.append(L[i]); i += 1
        else:
            res.append(R[j]); j += 1
    if i < len(L):  res.extend(L[i:])
    if j < len(R):  res.extend(R[j:])
    return res

def merge_sort(a: List[int], step: StepCB = None) -> None:
    """
    In-place обёртка: заменяет содержимое 'a' отсортированной версией.
    """
    log.info("Merge sort: start")
    if len(a) < 2:
        log.info("Merge sort: done")
        return

    def _ms(lst: List[int]) -> List[int]:
        if len(lst) <= 1:
            return lst[:]
        mid = len(lst) // 2
        left = _ms(lst[:mid])
        right = _ms(lst[mid:])
        merged = _merge(left, right)
        if step:
            step(merged)
        return merged

    a[:] = _ms(a)
    log.info("Merge sort: done")


# 6) БЫСТРАЯ СОРТИРОВКА
def _partition(a: List[int], lo: int, hi: int, step: StepCB) -> int:
    pivot = a[(lo + hi) // 2]
    i, j = lo, hi
    while True:
        while a[i] < pivot: i += 1
        while a[j] > pivot: j -= 1
        if i >= j:
            return j
        a[i], a[j] = a[j], a[i]
        if step:
            step(a)
        i += 1
        j -= 1

def quick_sort(a: List[int], step: StepCB = None) -> None:
    log.info("Quick sort: start")
    if len(a) < 2:
        log.info("Quick sort: done")
        return

    def _qs(lo: int, hi: int) -> None:
        if lo < hi:
            p = _partition(a, lo, hi, step)
            _qs(lo, p)
            _qs(p + 1, hi)

    _qs(0, len(a) - 1)
    log.info("Quick sort: done")


# ---------------------------------
# ДЕМО-ЗАПУСК (покажем результат каждой сортировки)
# ---------------------------------
if __name__ == "__main__":
    samples = {
        "bubble":     [5, 2, 1, 8, 4],
        "selection":  [12, 8, 3, 20, 11],
        "insertion":  [9, 1, 15, 28, 6],
        "heap":       [35, 12, 43, 8, 51],
        "merge":      [120, 45, 68, 250, 176],
        "quick":      [22, 5, 1, 18, 99],
        "edge_empty": [],
        "edge_one":   [1],
        "edge_dup":   [3, 3, 2, 2, 1, 1],
    }


    arr = samples["bubble"][:]
    bubble_sort(arr);     print("bubble   ->", arr)

    arr = samples["selection"][:]
    selection_sort(arr);  print("selection->", arr)

    arr = samples["insertion"][:]
    insertion_sort(arr);  print("insertion->", arr)

    arr = samples["heap"][:]
    heap_sort(arr);       print("heap     ->", arr)

    arr = samples["merge"][:]
    merge_sort(arr);      print("merge    ->", arr)

    arr = samples["quick"][:]
    quick_sort(arr);      print("quick    ->", arr)

