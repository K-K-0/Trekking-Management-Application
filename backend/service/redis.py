import redis
import json
import os

redis_client = redis.Redis(
    host='localhost',
    port=6379,
    db=1,
    decode_responses=True
)
def get_cache(key):
    data = redis_client.get(key)
    if data:
        return json.loads(data)
    return None

def set_cache(key, value, ttl=300):
    redis_client.setex(key, ttl, json.dumps(value))

def delete_cache(key):
    redis_client.delete(key)