def quickSort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[0]
    lower = []
    higher = []
    for item in arr[1:]:
        if item < pivot:
            lower.append(item)
        else:
            higher.append(item)
    return quickSort(lower) + [pivot] + quickSort(higher)

q1 = [5, 1, 3, 7, 2, 9, 8, 4, 5, 6]
print(quickSort(q1))