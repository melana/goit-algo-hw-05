def binary_search_upper_bound(arr, x):
    low = 0
    high = len(arr) - 1
    mid = 0
    iterations = 0
    upper_bound = None
 
    while low <= high:
        iterations += 1
        mid = (high + low) // 2
        
        # якщо знайшли точне співпадіння
        if arr[mid] == x:
            return (iterations, x)
        
        # якщо x більше за значення посередині списку, ігноруємо ліву половину
        elif arr[mid] < x:
            low = mid + 1
        
        # якщо x менше за значення посередині списку, ігноруємо праву половину
        elif arr[mid] > x:
            # потенційна верхня межа
            if upper_bound is None or arr[mid] < upper_bound:
                upper_bound = arr[mid]
            high = mid - 1
    
    """ Після завершення циклу, якщо не знайшли точного співпадіння,
    але low вказує на дійсний елемент, це може бути верхня межа"""
    if upper_bound is None and low < len(arr):
        upper_bound = arr[low]
    
    return (iterations, upper_bound)

# Тестуємо
arr = [1.5, 2.8, 3.0, 4.2, 5.1, 6.5, 7.8, 10.6, 18.3, 22.5, 24.0, 24.2, 27.1, 29.4]

print(binary_search_upper_bound(arr, 5.1)) # (3, 5.1)
print(binary_search_upper_bound(arr, 23.2)) # (4, 24.0)


