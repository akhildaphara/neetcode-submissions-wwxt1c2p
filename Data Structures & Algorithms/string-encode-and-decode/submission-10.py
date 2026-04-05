class Solution:

    def encode(self, strs: List[str]) -> str:
        if not len(strs):
            return ""
        elif len(strs) == 1 and len(strs[0])==0:
            return "null%%"
            
        return "%%".join(strs)

    def decode(self, s: str) -> List[str]:
        if s == "null%%":
            return [""]
        if s == "":
            return []
        d = s.split("%%")
        return d
