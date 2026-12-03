class TimeMap:

    def __init__(self):
        self.dicta={}


    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.dicta:
            self.dicta[key]=[]
        
        self.dicta[key].append([timestamp,value])

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.dicta:
            return ""
        values=self.dicta[key]
        left=0
        right=len(values)-1
        result=""
        while left<=right:
            mid=(left+right)//2
            if values[mid][0]<=timestamp:
                result=values[mid][1]
                left=mid+1
            else:
                right=mid-1
        return result


# Your TimeMap object will be instantiated and called as such:
# obj = TimeMap()
# obj.set(key,value,timestamp)
# param_2 = obj.get(key,timestamp)