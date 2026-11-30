from redis import Redis
from redis.backoff import NoBackoff
from redis.retry import Retry

from demo_fastapi.constants.cache import REDIS_SOCKET_TIMEOUT
from demo_fastapi.core.config import REDIS_URL

redis_client = (
    Redis.from_url(
        REDIS_URL,
        decode_responses=True,
        socket_connect_timeout=REDIS_SOCKET_TIMEOUT,
        socket_timeout=REDIS_SOCKET_TIMEOUT,
        retry=Retry(NoBackoff(), 0),
    )
    if REDIS_URL
    else None
)


def get_redis() -> Redis | None:
    return redis_client
