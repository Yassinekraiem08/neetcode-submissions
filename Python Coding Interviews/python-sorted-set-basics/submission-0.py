from typing import List
from sortedcontainers import SortedSet


def get_first_three(sorted_set: SortedSet[int], nums1: List[int], nums2: List[int]) -> List[int]:

    for num1 in nums1:
        if num1 not in sorted_set:
            sorted_set.add(num1)
        else:
            continue
    
    for num2 in nums2:
        if num2 in sorted_set:
            sorted_set.remove(num2)
        else:
            continue
    
    result = []

    for i in range(3):
        result.append(sorted_set[i])

    return result

# do not modify below this line
print(get_first_three(SortedSet(), [1, 2, 3], [4]))
print(get_first_three(SortedSet([1, 4, 7, 2, 8, 9]), [10], [1, 7, 2]))
print(get_first_three(SortedSet([1, 2, 3, 7]), [], [4, 5, 6]))
print(get_first_three(SortedSet([1, 2, 3, 4, 5, 6, 7, 8, 9]), [10, 11, 12], [1, 2, 3, 4, 5, 6, 7, 8, 9]))
