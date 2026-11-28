class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded=''
        for word in strs:
            encoded+=str(len(word))
            encoded+='#'
            encoded+=word
        print(encoded)
        return encoded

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
            for j in range(i, i+length):
                word+=s[j]
                i=j+1
            decoded.append(word)
            print(i,j, length, word)
        return decoded