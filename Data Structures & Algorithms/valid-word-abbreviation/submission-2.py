class Solution:
    def validWordAbbreviation(self, word: str, abbr: str) -> bool:
        digits=['0',"1","2","3","4","5","6","7","8","9"]
        unabbr=""
        i=0
        while i<len(abbr):
            if abbr[i] not in digits:
                unabbr+=abbr[i]
                i+=1
            else:
                number=""
                while i<len(abbr) and abbr[i] in digits:
                    number+=abbr[i]
                    if number=="0": return False
                    i+=1
                number=int(number)
                unabbr+='*'*number
        if len(unabbr)!=len(word): return False
        for i in range(len(word)):
            if unabbr[i]=='*':
                continue
            if unabbr[i]!=word[i]: return False
        return True