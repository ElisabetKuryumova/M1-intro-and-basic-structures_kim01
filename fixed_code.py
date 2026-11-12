import random

def quicksort(data: list[int]) -> list[int]:
    if len(data) <= 1:
        return list(data)
    
    pivot = random.choice(data) 
    
    smaller = [x for x in data if x < pivot]
    equal = [x for x in data if x == pivot]
    larger = [x for x in data if x > pivot]
    
    return quicksort(smaller) + equal + quicksort(larger)