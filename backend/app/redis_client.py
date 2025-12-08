
import redis
import os
import json
from typing import Optional

REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379")

# Create Redis client
redis_client = redis.from_url(REDIS_URL, decode_responses=True)

def cache_url(short_code: str, original_url: str, expires: int = 3600):
    """Cache URL redirect (1 hour default)"""
    key = f"url:{short_code}"
    redis_client.setex(key, expires, original_url)

def get_cached_url(short_code: str) -> Optional[str]:
    """Get cached URL redirect"""
    key = f"url:{short_code}"
    return redis_client.get(key)

def cache_user_urls(user_id: int, urls: list, expires: int = 300):
    """Cache user's URL list (5 minutes default)"""
    key = f"user_urls:{user_id}"
    # Serialize URLs to JSON
    urls_json = json.dumps([{
        'id': url.id,
        'short_code': url.short_code,
        'original_url': url.original_url,
        'clicks': url.clicks,
        'created_at': url.created_at.isoformat(),
        'user_id': url.user_id
    } for url in urls], default=str)
    redis_client.setex(key, expires, urls_json)

def get_cached_user_urls(user_id: int) -> Optional[list]:
    """Get cached user URLs"""
    key = f"user_urls:{user_id}"
    cached = redis_client.get(key)
    if cached:
        return json.loads(cached)
    return None

def invalidate_user_cache(user_id: int):
    """Invalidate user's URL cache when new URL is created"""
    key = f"user_urls:{user_id}"
    redis_client.delete(key)

def increment_click(short_code: str):
    """Increment click count in Redis (real-time)"""
    key = f"clicks:{short_code}"
    return redis_client.incr(key)

def get_click_count(short_code: str) -> int:
    """Get current click count from Redis"""
    key = f"clicks:{short_code}"
    count = redis_client.get(key)
    return int(count) if count else 0

def sync_clicks_to_db(db, db_url, short_code: str):
    """Sync Redis clicks to database (batch operation)
    Note: db_url should be passed from calling function to avoid circular imports
    """
    redis_clicks = get_click_count(short_code)
    if db_url and redis_clicks > 0:
        db_url.clicks = redis_clicks
        db.commit()