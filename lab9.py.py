def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

def binary_search(element, arr):
    low = 0
    high = len(arr) - 1
    
    while low <= high:
        mid = (low + high) // 2
        guess = arr[mid]
        
        if guess == element:
            print(f"Элемент {element} найден на позиции {mid}")
            return
        if guess > element:
            high = mid - 1
        else:
            low = mid + 1
            
    print(f"Элемент {element} не найден в списке")


my_list = [64, 34, 25, 12, 22, 11, 90]
sorted_list = bubble_sort(my_list)
print("Отсортированный список:", sorted_list)


search_element = 22
binary_search(search_element, sorted_list)