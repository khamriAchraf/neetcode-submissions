class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False
        letters_dict= {}
        for i in s:
            if i not in letters_dict.keys():
                letters_dict[i]=1
            else:
                letters_dict[i]+=1

        for j in t:
            if j in letters_dict.keys():
                letters_dict[j]-=1
            else:
                return False
        
        if all(i==0 for i in letters_dict.values())  : return True
        return False