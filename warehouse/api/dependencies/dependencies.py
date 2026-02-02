from api.core.conf import conf
from api.db import redis

# TODO: ПРИМЕР, можно удалить потом


def settings_dep():
    return conf


def redis_dep():
    return redis.get_connection()
