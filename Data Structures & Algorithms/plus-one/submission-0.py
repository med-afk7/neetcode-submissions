class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        s = ""
        for c in digits :
            s += str(c)
        ans = int(s) + 1

        l = []

        for a in str(ans):
            l.append(a)
        return l
