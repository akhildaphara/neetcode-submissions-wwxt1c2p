class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        req = []
        for l in matrix:
            if l[-1] < target:
                continue
            else:
                req = l
                break
        if target in set(req):
            return True 
        return False     