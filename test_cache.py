import unittest
import time
from cache import CacheEngine

class TestCacheEngine(unittest.TestCase):
    def test_set_get(self):
        c = CacheEngine()
        c.set("foo", "bar")
        self.assertEqual(c.get("foo"), "bar")

    def test_ttl(self):
        c = CacheEngine()
        c.set("foo", "bar", ttl=0.1)
        self.assertEqual(c.get("foo"), "bar")
        time.sleep(0.2)
        self.assertIsNone(c.get("foo"))

    def test_delete(self):
        c = CacheEngine()
        c.set("foo", "bar")
        c.delete("foo")
        self.assertIsNone(c.get("foo"))

if __name__ == "__main__":
    unittest.main()
