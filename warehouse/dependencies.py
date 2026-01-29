from app import redis_module
from app.conf import conf


def settings_dep():
    return conf


def redis_dep():
    return redis_module.get_connection()
