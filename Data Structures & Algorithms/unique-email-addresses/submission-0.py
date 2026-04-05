class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        san = set()
        for e in emails:
            [local, domain] = e.split("@")
            plus_list = local.split("+")
            local = plus_list[0]
            dot_list = local.split(".")
            local = "".join(dot_list)
            san.add((local, domain))
        return len(san)