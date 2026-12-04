class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded=''
        for s in strs:
            encoded_str = str(len(s)) + '#' + s
            encoded+=encoded_str
        return encoded

    def decode(self, s: str) -> List[str]:
        decoded=[]
        i=0
        while i<len(s):
            length_in_str=''
            while s[i] !='#':
                length_in_str+=s[i]
                i+=1
            length=int(length_in_str)
            i+=1
            string=s[i:i+length]
            decoded.append(string)
            i+=length
        return decoded
            