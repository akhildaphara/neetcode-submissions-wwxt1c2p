from collections import defaultdict
class TimeMap:

    def __init__(self):
        self.data = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        store = self.data[key]
        store = store.append([value, timestamp])
        
    def get(self, key: str, timestamp: int) -> str:
        store = self.data[key]
        print(store)
        if len(store) == 0:
            return ""
        res = ""
        i, j = 0, len(store)-1
        while i <= j:
            mid = (i+j)//2
            time = store[mid][1]
            if time <= timestamp:
                res = store[mid][0]
                i = mid + 1
            else:
                j = mid - 1
        return res


        
