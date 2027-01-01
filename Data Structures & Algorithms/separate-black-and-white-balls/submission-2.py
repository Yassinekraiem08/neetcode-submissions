class Solution:
    def minimumSteps(self, s: str) -> int:
        #optimal solution
        moves = 0
        ones = 0

        for i in s:
            if i == "1":
                ones += 1
            else:
                moves += ones
        
        return moves
