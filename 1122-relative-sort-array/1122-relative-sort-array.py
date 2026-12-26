
class Solution:
    def relativeSortArray(self, arr1: List[int], arr2: List[int]) -> List[int]:
        count = [0] * 1001

        # Count frequency of elements in arr1
        for num in arr1:
            count[num] += 1

        result = []

        # Add elements according to arr2 order
        for num in arr2:
            result.extend([num] * count[num])
            count[num] = 0

        # Add remaining elements in ascending order
        for num in range(1001):
            result.extend([num] * count[num])

        return result
