class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        req = []
        for l in matrix:
            if l[-1] < target:
                continue
            else:
                req = l
                break
        print(req)
        if len(req) == 0:
            return False
        l=0
        r = len(req)
        while l<=r:
            mid = (l+r)//2
            if req[mid] == target:
                return True
            if req[mid]>target:
                r = mid - 1
            else:
                l = mid + 1
        return False     