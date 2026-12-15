class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        res = 0
        store = set(nums)


        for n in store:
            if n-1 not in store:
                streak = 1 
                while n+streak in store : 
                    streak+=1 
                res = max(res,streak)
                
        return res

        
         


        