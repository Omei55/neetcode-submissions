class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.dict = {}
        

    def get(self, key: int) -> int:
        if key in self.dict.Keys():
            val = self.dict[key]
            del self.dict[key]
            self.dict[key] = val
            return val
        else:
            return -1
        

    def put(self, key: int, value: int) -> None:
        if key in self.dict.Keys():
            del self.dict[key]
            self.dict[key]= value
        else:
            if len(dict) < self.capacity:
                self.dict[key] = value
            else:
                del self.dict[List(self.dict)[0]]
                self.dict[key] = value
                

        
