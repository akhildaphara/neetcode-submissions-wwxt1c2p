class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for arr in matrix:
            if target >= arr[0] and target <= arr[-1]:
                return self.findInArr(arr, target)
        return False


    def findInArr(self, nums: List[int], target:int):
        l = len(nums)
        i, j = 0, l-1
        while i<=j:
            mid = (i+j)//2
            num = nums[mid]
            if num == target:
                return True
            elif num > target:
                j = mid -1
            else:
                i = mid+1
        return False

        