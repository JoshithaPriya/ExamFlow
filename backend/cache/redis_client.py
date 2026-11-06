"""Provides Redis connection and JSON caching utilities."""

import json
import redis
from flask import current_app


def get_redis_client():
    """Returns the configured Redis client."""

    return redis.Redis.from_url(
        current_app.config.get("REDIS_URL", "redis://localhost:6379/0"),
        decode_responses=True,
    )


def get_cached_data(key):
    """Retrieves JSON data from Redis using the supplied key."""

    client = get_redis_client()
    cached_value = client.get(key)

    return json.loads(cached_value) if cached_value else None


def set_cached_data(key, data, expiry=300):
    """Stores JSON data in Redis with an expiry time in seconds."""

    client = get_redis_client()
    client.setex(key, expiry, json.dumps(data))


def delete_cached_data(key):
    """Deletes a cached Redis entry."""

    get_redis_client().delete(key)
