class TimeMap:
    def __init__(self):
        self.store = {}
    def set(self, key, value, timestamp):
        self.store.setdefault(key, []).append((timestamp, value))
    def get(self, key, timestamp):
        items = self.store.get(key, [])
        lo, hi = 0, len(items) - 1
        ans = ""
        while lo <= hi:
            mid = (lo + hi) // 2
            if items[mid][0] <= timestamp:
                lo = mid + 1
                ans = items[mid][1]
            else:
                hi = mid - 1
        return ans