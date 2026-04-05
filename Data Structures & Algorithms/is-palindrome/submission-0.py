class Solution:
    def isPalindrome(self, s: str) -> bool:
        # mod = s.lower().replace(" ", "")
        clean = "".join(char.lower() for char in s if char.isalnum() and char != " ")
        print(clean)
        return clean == clean[::-1]