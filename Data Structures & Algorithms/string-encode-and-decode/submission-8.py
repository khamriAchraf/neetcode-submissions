class Solution:

    def encode(self, strs: List[str]) -> str:
        return ''.join(str(len(word)) + '#' + word for word in strs)

    def decode(self, s: str) -> List[str]:
        decoded=[]
        i,j = 0, 0
        while i < len(s):
            length=''
            while not s[i]=='#':
                length+=s[i]
                i+=1
            length=int(length)
            i += 1
            word=''
            word=s[i:i+length]
            i+=length
            decoded.append(word)
        return decoded