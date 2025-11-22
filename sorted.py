def smallest_element(arr, start_index):
    smallest_index = start_index
    for i in range(start_index, len(arr)):
        if arr[smallest_index] > arr[i]:
            smallest_index = i 
    return smallest_index

def selection_sort(arr):
    for i in range(len(arr) - 1):
        smallest_index = smallest_element(arr, i)
        arr[i], arr[smallest_index] = 
            arr[smallest_index], arr[i]
        