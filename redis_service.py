import redis

redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)

def publish_location(driver_id, location):

    redis_client.publish(
        "driver_locations",
        f"{driver_id}:{location}"
    )