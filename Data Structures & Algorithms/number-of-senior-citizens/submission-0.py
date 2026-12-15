class Solution:
    def countSeniors(self, details: List[str]) -> int:
        boomers=0
        for potential_boomer in details:
            if int(potential_boomer[11:13])>60:
                boomers+=1
        return boomers