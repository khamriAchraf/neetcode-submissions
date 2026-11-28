class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        def isPermutation(a,b):
            if len(a)!=len(b): return False
            mapA=defaultdict(int)
            mapB=defaultdict(int)
            for char in a:
                mapA[char]+=1
            for char in b:
                mapB[char]+=1
            return mapA==mapB

        for i in range(len(s2)-len(s1)+1):
            if s2[i] in s1:
                if isPermutation(s1,s2[i:i+len(s1)]):
                    return True
        return False