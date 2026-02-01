from typing import Any, Optional
import time
from threading import Lock

class SimpleCache:
    """
    A simple in-memory cache implementation for storing frequently accessed data.
    This is a basic implementation; in production, you might use Redis or similar.
    """
    
    def __init__(self):
        self._cache = {}
        self._locks = {}  # Per-key locks for thread safety
        self._lock = Lock()  # Global lock for cache operations
    
    def get(self, key: str) -> Optional[Any]:
        """
        Get a value from the cache.
        
        Args:
            key: Cache key
            
        Returns:
            Cached value or None if not found/expired
        """
        with self._lock:
            if key not in self._cache:
                return None
                
            entry = self._cache[key]
            if time.time() > entry['expires_at']:
                # Entry has expired, remove it
                del self._cache[key]
                return None
                
            return entry['value']
    
    def set(self, key: str, value: Any, ttl: int = 300) -> None:
        """
        Set a value in the cache with a TTL (time-to-live).
        
        Args:
            key: Cache key
            value: Value to cache
            ttl: Time to live in seconds (default: 5 minutes)
        """
        with self._lock:
            self._cache[key] = {
                'value': value,
                'expires_at': time.time() + ttl
            }
    
    def delete(self, key: str) -> bool:
        """
        Delete a key from the cache.
        
        Args:
            key: Cache key to delete
            
        Returns:
            True if key existed and was deleted, False otherwise
        """
        with self._lock:
            if key in self._cache:
                del self._cache[key]
                return True
            return False
    
    def clear(self) -> None:
        """Clear all entries from the cache."""
        with self._lock:
            self._cache.clear()

# Global cache instance
cache = SimpleCache()

def get_from_cache(key: str) -> Optional[Any]:
    """Get a value from the cache."""
    return cache.get(key)

def set_in_cache(key: str, value: Any, ttl: int = 300) -> None:
    """Set a value in the cache with TTL."""
    cache.set(key, value, ttl)

def delete_from_cache(key: str) -> bool:
    """Delete a key from the cache."""
    return cache.delete(key)