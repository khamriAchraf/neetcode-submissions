class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        mapS1=defaultdict(int)
        for char in s1:
            mapS1[char]+=1
        def isPermutation(a, mapS1):
            mapA=defaultdict(int)
            for char in a:
                mapA[char]+=1
            return mapA==mapS1

        for i in range(len(s2)-len(s1)+1):
            if s2[i] in s1:
                if isPermutation(s2[i:i+len(s1)], mapS1):
                    return True
        return False