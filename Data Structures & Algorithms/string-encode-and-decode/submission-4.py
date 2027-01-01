class Solution:

    def encode(self, strs: List[str]) -> str:
        sent = ''

        for s in strs :
            sent += s
            sent +='#5'
        return sent

    def decode(self, s: str) -> List[str]:
        if len(s) == 0 : return []
        new = s[:-2]
        a = new.rsplit('#5')
        return a