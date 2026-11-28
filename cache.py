import time
import threading

class CacheEngine:
    def __init__(self):
        self._store = {}
        self._lock = threading.Lock()

    def set(self, key, value, ttl=None):
        with self._lock:
            expires_at = time.time() + ttl if ttl else None
            self._store[key] = (value, expires_at)

    def get(self, key):
        with self._lock:
            if key not in self._store:
                return None
            value, expires_at = self._store[key]
            if expires_at and time.time() > expires_at:
                del self._store[key]
                return None
            return value

    def delete(self, key):
        with self._lock:
            if key in self._store:
                del self._store[key]
