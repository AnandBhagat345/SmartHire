
import os
import redis.asyncio as redis

from dotenv import load_dotenv
from urllib.parse import urlsplit, urlunsplit

load_dotenv()

REDIS_URL = os.getenv("REDIS_URL")

if not REDIS_URL:
    raise RuntimeError("REDIS_URL environment variable is not configured")

# Normalize Redis URL without duplicating the database path
parsed_url = urlsplit(REDIS_URL.strip())

if parsed_url.scheme not in ("redis", "rediss"):
    raise ValueError("REDIS_URL must use redis:// or rediss://")

if parsed_url.path in ("", "/"):
    parsed_url = parsed_url._replace(path="/0")

REDIS_URL = urlunsplit(parsed_url)

redis_client = redis.from_url(
    REDIS_URL,
    decode_responses=True,
    socket_connect_timeout=5,
    health_check_interval=30
)
