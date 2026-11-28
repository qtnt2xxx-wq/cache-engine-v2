# Cache Engine v2

A thread-safe in-memory cache engine with TTL support built in Python.

## Usage

```python
from cache import CacheEngine

cache = CacheEngine()
cache.set("key", "value", ttl=60)
val = cache.get("key")
print(val)
```
