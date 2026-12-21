class TimeMap:

    def __init__(self):
        self.store = {} 

        

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.store.setdefault(key,[]).append((timestamp,value))
        

    def get(self, key: str, timestamp: int) -> str:
        items = self.store.get(key,[])
        ans= -1 
        lo, hi = 0, len(items) - 1 
        while lo<=hi: 
            mid = (lo+hi)//2 
            if items[mid][0] <= timestamp:
                ans = mid 
                lo = mid + 1
            else: 
                hi = mid -1 
            
        if ans == -1: 
            return ""
        else:
             return items[ans][1]

                 
        
