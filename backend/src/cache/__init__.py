"""
Simple caching implementation for the Todo Web Application.

This module provides basic caching functionality for frequently accessed data.
In a production environment, you would typically use Redis or another
dedicated caching solution.
"""

import time
from typing import Any, Optional
from threading import Lock


class SimpleCache:
    """
    A simple in-memory cache implementation.
    In production, consider using Redis or Memcached instead.
    """
    
    def __init__(self, default_ttl: int = 300):  # 5 minutes default TTL
        self._cache = {}
        self._ttl = {}  # Time-to-live for each key
        self._lock = Lock()
        self.default_ttl = default_ttl

    def set(self, key: str, value: Any, ttl: Optional[int] = None) -> None:
        """
        Set a value in the cache with an optional TTL.
        
        Args:
            key: Cache key
            value: Value to store
            ttl: Time-to-live in seconds (uses default if not specified)
        """
        ttl = ttl or self.default_ttl
        expiry_time = time.time() + ttl
        
        with self._lock:
            self._cache[key] = value
            self._ttl[key] = expiry_time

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
            
            # Check if the key has expired
            if time.time() > self._ttl[key]:
                del self._cache[key]
                del self._ttl[key]
                return None
            
            return self._cache[key]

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
                del self._ttl[key]
                return True
            return False

    def clear(self) -> None:
        """Clear all entries from the cache."""
        with self._lock:
            self._cache.clear()
            self._ttl.clear()

    def cleanup_expired(self) -> int:
        """
        Remove all expired entries from the cache.
        
        Returns:
            Number of expired entries removed
        """
        current_time = time.time()
        expired_keys = []
        
        with self._lock:
            for key, expiry_time in self._ttl.items():
                if current_time > expiry_time:
                    expired_keys.append(key)
            
            for key in expired_keys:
                del self._cache[key]
                del self._ttl[key]
        
        return len(expired_keys)


# Global cache instance
cache = SimpleCache()


def cached_function(ttl: int = 300):
    """
    Decorator to cache function results.
    
    Args:
        ttl: Time-to-live in seconds for cached results
    """
    def decorator(func):
        def wrapper(*args, **kwargs):
            # Create a cache key based on function name and arguments
            cache_key = f"{func.__name__}:{str(args)}:{str(sorted(kwargs.items()))}"
            
            # Try to get from cache first
            result = cache.get(cache_key)
            if result is not None:
                return result
            
            # If not in cache, call the function and cache the result
            result = func(*args, **kwargs)
            cache.set(cache_key, result, ttl)
            
            return result
        return wrapper
    return decorator


# Example usage:
# @cached_function(ttl=60)  # Cache for 60 seconds
# def get_user_todos(user_id: str):
#     # Expensive operation to fetch user's todos
#     pass