"""
Завдання 2. Оптимізація черги 3D-принтера в університетській лабораторії

Розробляє програму для оптимізації черги завдань 3D-друку з урахуванням пріоритетів
та технічних обмежень принтера, використовуючи жадібний алгоритм.
"""
from typing import List, Dict
from dataclasses import dataclass


@dataclass
class PrintJob:
    id: str
    volume: float
    priority: int
    print_time: int


@dataclass
class PrinterConstraints:
    max_volume: float
    max_items: int


def optimize_printing(print_jobs: List[Dict], constraints: Dict) -> Dict:
    
    jobs = [PrintJob(**job) for job in print_jobs]
    printer_constraints = PrinterConstraints(**constraints)
    

    jobs.sort(key=lambda x: (x.priority, x.id))
    
    print_order = []
    total_time = 0
    remaining_jobs = jobs.copy()
    
    while remaining_jobs:
        current_group = []
        current_volume = 0
        
        i = 0
        while i < len(remaining_jobs):
            job = remaining_jobs[i]
            
            can_add = (len(current_group) < printer_constraints.max_items and 
                      current_volume + job.volume <= printer_constraints.max_volume)
            
            if can_add:
                current_group.append(job)
                current_volume += job.volume
                remaining_jobs.pop(i)

            else:
                i += 1
        
        if not current_group and remaining_jobs:
            current_group.append(remaining_jobs.pop(0))
        
        for job in current_group:
            print_order.append(job.id)
        
        if current_group:
            group_time = max(job.print_time for job in current_group)
            total_time += group_time
    
    return {
        "print_order": print_order,
        "total_time": total_time
    }


def test_printing_optimization():
    test1_jobs = [
        {"id": "M1", "volume": 100, "priority": 1, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 1, "print_time": 150}
    ]

    test2_jobs = [
        {"id": "M1", "volume": 100, "priority": 2, "print_time": 120}, 
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},  
        {"id": "M3", "volume": 120, "priority": 3, "print_time": 150}   
    ]


    test3_jobs = [
        {"id": "M1", "volume": 250, "priority": 1, "print_time": 180},
        {"id": "M2", "volume": 200, "priority": 1, "print_time": 150},
        {"id": "M3", "volume": 180, "priority": 2, "print_time": 120}
    ]

    constraints = {
        "max_volume": 300,
        "max_items": 2
    }

    print("Тест 1 (однаковий пріоритет):")
    result1 = optimize_printing(test1_jobs, constraints)
    print(f"Порядок друку: {result1['print_order']}")
    print(f"Загальний час: {result1['total_time']} хвилин")

    print("\nТест 2 (різні пріоритети):")
    result2 = optimize_printing(test2_jobs, constraints)
    print(f"Порядок друку: {result2['print_order']}")
    print(f"Загальний час: {result2['total_time']} хвилин")

    print("\nТест 3 (перевищення обмежень):")
    result3 = optimize_printing(test3_jobs, constraints)
    print(f"Порядок друку: {result3['print_order']}")
    print(f"Загальний час: {result3['total_time']} хвилин")


def demonstrate_algorithm_logic():
    print("\n" + "="*60)
    print("ДЕМОНСТРАЦІЯ РОБОТИ АЛГОРИТМУ")
    print("="*60)
    
    jobs = [
        {"id": "A", "volume": 80, "priority": 1, "print_time": 60},
        {"id": "B", "volume": 120, "priority": 2, "print_time": 90},
        {"id": "C", "volume": 100, "priority": 1, "print_time": 45},
        {"id": "D", "volume": 150, "priority": 3, "print_time": 120}
    ]
    
    constraints = {"max_volume": 200, "max_items": 2}
    
    print("Вхідні дані:")
    for job in jobs:
        print(f"  {job['id']}: об'єм={job['volume']}, пріоритет={job['priority']}, час={job['print_time']}")
    print(f"Обмеження: макс_об'єм={constraints['max_volume']}, макс_кількість={constraints['max_items']}")
    
    print("\nКроки алгоритму:")
    print("1. Сортування за пріоритетом (потім за часом):")
    sorted_jobs = sorted(jobs, key=lambda x: (x['priority'], x['print_time']))
    for job in sorted_jobs:
        print(f"   {job['id']} (пріоритет {job['priority']}, час {job['print_time']})")
    
    result = optimize_printing(jobs, constraints)
    print(f"\n2. Результат оптимізації:")
    print(f"   Порядок друку: {result['print_order']}")
    print(f"   Загальний час: {result['total_time']} хвилин")


if __name__ == "__main__":
    test_printing_optimization()
    demonstrate_algorithm_logic()