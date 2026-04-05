class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        seen = {}  # num : indices
        for i in range(len(numbers)):
            num = numbers[i]
            if target-num in seen:
                return [seen[target-num], i+1]
            else:
                seen[num] = i+1
        return []



        