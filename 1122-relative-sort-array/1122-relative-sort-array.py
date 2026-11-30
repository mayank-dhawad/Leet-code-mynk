class Solution:
    def relativeSortArray(self, arr1, arr2):
        count = {}
        for x in arr1:
            count[x] = count.get(x, 0) + 1

        result = []
        for x in arr2:
            result.extend([x] * count[x])
            count[x] = 0

        for x in sorted(count):
            result.extend([x] * count[x])
        return result