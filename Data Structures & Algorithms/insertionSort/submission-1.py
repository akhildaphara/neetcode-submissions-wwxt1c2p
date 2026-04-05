# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value

# 4,2,5,4
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        l = len(pairs)
        ans = []
        for i in range(0,l):
            j = i-1
            while j>=0 and pairs[j].key>pairs[j+1].key:
                pairs[j], pairs[j+1] = pairs[j+1], pairs[j]
                j -= 1
            ans.append(pairs[:])
        return ans



        