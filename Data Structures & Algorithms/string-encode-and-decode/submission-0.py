class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded=""
        for word in strs:
            encoded+=word+'£'
        return encoded
    def decode(self, s: str) -> List[str]:
        decoded=[]
        word=""
        for char in s:
            if char!='£':
                word+=char
            else:
                decoded.append(word)
                word=""
        return decoded