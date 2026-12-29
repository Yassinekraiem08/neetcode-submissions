from typing import List


def reverse_list(arr: List[int]) -> List[int]:
    reverse = []
    
    i = len(arr)
    while i > 0:
        reverse.append(arr[-1])
        arr.pop()
        i -= 1
    
    return reverse


# do not modify below this line
print(reverse_list([1, 2, 3]))
print(reverse_list([3, 2, 1, 4, 6, 2]))
print(reverse_list([1, 9, 7, 3, 2, 1, 4, 6, 2]))
