class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        def canSave(boats):
            boatsLeft=boats
            l,r = 0, len(people) - 1
            while l<=r:
                if people[l]+people[r]<=limit:
                    r-=1
                    l+=1
                else:
                    r-=1
                boatsLeft-=1
            return boatsLeft>=0
        
        people.sort()
        l,r=1, len(people)
        while l<r:
            c=(l+r)//2
            if canSave(c):
                r=c
            else:
                l=c+1
        return l