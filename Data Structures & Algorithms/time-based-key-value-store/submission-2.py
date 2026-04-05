from collections import defaultdict
class TimeMap:

    def __init__(self):
        self.edits = defaultdict(dict)
        self.data = {}   

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.edits[key][timestamp] = value
        self.data[key] = value
        
    def get(self, key: str, timestamp: int) -> str:
        if key in self.data:
            print(self.edits[key])
            return self.findLastEdit(key, timestamp)
        else:
            return ""
        return ""
    
    def findLastEdit(self, key, ct):
        edits = list(self.edits[key].keys())
        edits.sort()
        print(edits)
        l = len(edits)
        if l == 0 or edits[0] > ct:
            return ""
        i, j = 0, len(edits) - 1
        let = edits[0]
        while i<=j:
            mid = (i+j)//2
            time = edits[mid]
            if time == ct:
                let = time
                break
            if time < ct:
                let = time
                i = mid + 1
            else:
                j = mid - 1
        return self.edits[key][let]

        
