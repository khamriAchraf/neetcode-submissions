class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        targetMap=defaultdict(int)
        for char in s1:
            targetMap[char]+=1
        windowMap=defaultdict(int)
        i=0
        j=len(s1)-1
        for char in s2[i:j+1]:
            windowMap[char]+=1
        while j<len(s2)-1:
            if windowMap==targetMap: return True
            windowMap[s2[i]]-=1
            if windowMap[s2[i]]==0:
                windowMap.pop(s2[i])
            i+=1
            j+=1
            windowMap[s2[j]]+=1
        return windowMap == targetMap