class Solution:
    def validWordAbbreviation(self, word: str, abbr: str) -> bool:
        if word == abbr:
            return True
        numbers=["0","1","2","3","4","5","6","7","8","9"]
        isParsingNum=False
        num=''
        reconstructed_word=''

        for i in range(len(abbr)):
            print(reconstructed_word)
            if abbr[i] in numbers:
                if not isParsingNum and abbr[i]=='0':
                    return False
                isParsingNum=True
                num+=abbr[i]
                if i==len(abbr)-1:
                    reconstructed_word+='#'*int(num)
                
            if abbr[i] not in numbers:
                if isParsingNum:
                    isParsingNum=False
                    reconstructed_word+='#'*int(num)
                    num=''
                reconstructed_word+=abbr[i]
        
        
        if len(reconstructed_word) != len(word): return False
        for i, char in enumerate(reconstructed_word):
            if char=='#':
                continue
            if char!=word[i]:
                return False
        return True
        