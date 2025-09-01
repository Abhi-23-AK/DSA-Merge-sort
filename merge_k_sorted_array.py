def merge_two(arr1, arr2):
    result = []
    i = j = 0
    while i < len(arr1) and j < len(arr2):
        if arr1[i] < arr2[j]:
            result.append(arr1[i])
            i += 1
        else:
            result.append(arr2[j])
            j += 1
    result.extend(arr1[i:])
    result.extend(arr2[j:])
    return result

def merge_k_sorted(arrays):
    if not arrays:
        return []
    while len(arrays) > 1:
        merged_arrays = []
        for i in range(0, len(arrays), 2):
            arr1 = arrays[i]
            arr2 = arrays[i+1] if i+1 < len(arrays) else []
            merged_arrays.append(merge_two(arr1, arr2))
        arrays = merged_arrays
    return arrays[0]

# Example
arrays = [[1,4,5], [1,3,4], [2,6]]
print("Merged K sorted arrays:", merge_k_sorted(arrays))
