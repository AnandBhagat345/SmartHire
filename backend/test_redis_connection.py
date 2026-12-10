import asyncio
from app.redis import redis_client

async def main():
    try:
        response = await redis_client.ping()
        print("Upstash Redis connection:", response)

    except Exception as e:
        print("Redis connection failed:", str(e))

    finally:
        await redis_client.aclose()

asyncio.run(main())