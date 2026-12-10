
from celery import Celery
from dotenv import load_dotenv
from urllib.parse import urlsplit
import os
import ssl

load_dotenv()

REDIS_URL = os.getenv(
    "REDIS_URL",
    "redis://localhost:6379"
).strip()

parsed_url = urlsplit(REDIS_URL)

if parsed_url.scheme == "rediss":
    REDIS_SSL = {
        "ssl_cert_reqs": ssl.CERT_REQUIRED
    }
    REDIS_URL = REDIS_URL.rstrip("/")
else:
    REDIS_SSL = {}

celery_app = Celery(
    "smarthire",
    broker=f"{REDIS_URL}/1",
    backend=f"{REDIS_URL}/1",
    include=["app.tasks.resume_tasks"]
)

celery_app.conf.update(
    task_track_started=True,
    broker_use_ssl=REDIS_SSL,
    redis_backend_use_ssl=REDIS_SSL
)
