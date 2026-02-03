import redis.asyncio as redis

r = redis.Redis(host="localhost", port=6379, decode_responses=True)

async def push_queue(name, data):
    await r.lpush(name, str(data))

async def pop_queue(name):
    return await r.brpop(name)
