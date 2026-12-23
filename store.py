import time 

class Store:
    def __init__(self):
        self.data = {}
        self.expires = {}

    def set(self, key, value):
        self.data[key] = value
        self.expires.pop(key, None)
        
    def get(self, key):
        if key in self.expires and time.time() >= self.expires[key]:
            self.delete(key)
            return None
        return self.data.get(key)

    def delete(self, key):
        self.expires.pop(key, None)
        return self.data.pop(key, None) is not None

    def expire(self, key, seconds):
        if key not in self.data:
            return False
        self.expires[key] = time.time() + seconds
        return True

    #time to live

    def ttl(self, key):
        if self.get(key) is None:
            return -2 
        if key not in self.expires:
            return -1 
        return int(self.expires[key] - time.time())

    #removes expired keys

    def cleanup(self):
        now = time.time()
        for key in list(self.expires):
            if self.expires[key] <= now:
                self.delete(key)
        