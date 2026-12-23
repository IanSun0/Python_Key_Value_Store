import time 

class Store:
    def __init__(self, log_path=None):
        self.data = {}
        self.expires = {}
        self.log_path = log_path
        self.replay()

    def _write(self, line):
        if self.log_path is None:
            return
        with open(self.log_path, "a") as f:
            f.write(line + "\n")

    def set(self, key, value):
        self.data[key] = value
        self.expires.pop(key, None)
        self._write(f"SET {key} {value}")
        
    def get(self, key):
        if key in self.expires and time.time() >= self.expires[key]:
            self.delete(key)
            return None
        return self.data.get(key)

    def delete(self, key):
        self.expires.pop(key, None)
        self._write(f"DELETE {key}")
        return self.data.pop(key, None) is not None

    def expire(self, key, seconds):
        if key not in self.data:
            return False
        self.expires[key] = time.time() + seconds
        self._write(f"EXPIREAT {key} {self.expires[key]}")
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

    def replay(self):
        if self.log_path is None:
            return
        try:
            with open(self.log_path) as f:
                lines = f.readlines()
        except FileNotFoundError:
            return
        for line in lines:
            parts = line.split()
            if parts[0] == "SET":
                self.data[parts[1]] = parts[2]
                self.expires.pop(parts[1], None)
            elif parts[0] == "DELETE":
                self.data.pop(parts[1], None)
                self.expires.pop(parts[1], None)
            elif parts[0] == "EXPIREAT":
                self.expires[parts[1]] = float(parts[2])