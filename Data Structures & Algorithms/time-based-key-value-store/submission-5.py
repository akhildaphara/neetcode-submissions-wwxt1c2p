from collections import defaultdict
class TimeMap:

    def __init__(self):
        self.data = defaultdict(dict)
        self.edits = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.edits[key] = self.edits[key] + [timestamp]
        print(self.edits[key])
        self.data[key][timestamp] = value
        
    def get(self, key: str, timestamp: int) -> str:
        if key in self.data:
            return self.findLastEdit(self.data[key], key, timestamp)
        else:
            return ""
    
    def findLastEdit(self, data, key, ct):
        edits = list(data.keys())
        edits.sort()
        # print(edits)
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
        return data[let]

        
