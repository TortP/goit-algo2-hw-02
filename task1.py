"""
Завдання 1. Пошук максимального та мінімального елементів
Реалізує функцію, яка знаходить максимальний та мінімальний елементи в масиві,
використовуючи метод «розділяй і володарюй».
"""
from typing import Tuple, List


def find_min_max(arr: List[int]) -> Tuple[int, int]:

    if not arr:
        raise ValueError("Масив не може бути порожнім")
    
    return _find_min_max_recursive(arr, 0, len(arr) - 1)


def _find_min_max_recursive(arr: List[int], low: int, high: int) -> Tuple[int, int]:
   
    if low == high:
        return arr[low], arr[low]
    
    if high == low + 1:
        if arr[low] < arr[high]:
            return arr[low], arr[high]
        else:
            return arr[high], arr[low]
    
    mid = (low + high) // 2
    
    left_min, left_max = _find_min_max_recursive(arr, low, mid)
    right_min, right_max = _find_min_max_recursive(arr, mid + 1, high)
    
    overall_min = min(left_min, right_min)
    overall_max = max(left_max, right_max)
    
    return overall_min, overall_max


def test_min_max():
    test_cases = [
        ([1, 2, 3, 4, 5], (1, 5)),
        ([5, 4, 3, 2, 1], (1, 5)),
        ([3, 7, 1, 9, 2, 8], (1, 9)),
        ([42], (42, 42)),
        ([-5, -2, -10, -1], (-10, -1)),
        ([0, 0, 0, 0], (0, 0)),
        ([100, 50, 75, 25, 90], (25, 100)),
        ([-3, 8, -1, 4, -7, 12], (-7, 12))
    ]
    
    print("Тестування функції find_min_max:")
    print("=" * 40)
    
    for i, (test_array, expected) in enumerate(test_cases, 1):
        result = find_min_max(test_array)
        status = "✓" if result == expected else "✗"
        print(f"Тест {i}: {status}")
        print(f"  Масив: {test_array}")
        print(f"  Очікуваний результат: {expected}")
        print(f"  Отриманий результат: {result}")
        print()


if __name__ == "__main__":
    test_min_max()