from redis import Redis

from asm_common.config import get_settings


def get_redis() -> Redis:
    return Redis.from_url(get_settings().redis_url, decode_responses=True)


def redis_healthcheck() -> bool:
    return bool(get_redis().ping())

