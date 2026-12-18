class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        res = {}

        for n in nums: 
            res[n] = res.get(n,0) + 1 

        for count in res.values(): 
            if count > 1: 
                return True 

        return False 
            
        
                
            
                

            
