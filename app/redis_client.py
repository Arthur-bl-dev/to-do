import redis

def get_redis():
    try:
        client = redis.Redis(
            host="redis",  # nome do service no docker-compose
            port=6379,
            decode_responses=True
        )
        client.ping()
        return client
    except Exception as e:
        print("Redis error:", e)
        return None

redis_client = get_redis()
