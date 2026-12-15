class Solution:
    def appendCharacters(self, s: str, t: str) -> int:
        point_s=0
        point_t=0
        while point_s<len(s) and point_t<len(t):
            if s[point_s]==t[point_t]:
                point_t+=1
            point_s+=1
        
        return len(t)-point_t