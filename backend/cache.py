from functools import lru_cache

@lru_cache(maxsize=100)
def cache_result(key, result):
    return result
