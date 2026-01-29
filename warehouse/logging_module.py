import json
import sys
from typing import Any

import multipart
from loguru import logger

logger.remove()

__FORMAT = (
    "{time:YYYY-MM-DD HH:mm:ss.SSS} | "
    "{level} | "
    "{name}:{function}:{line} - "
    "{message} | "
    "{extra}"
)


def exclude_logfilter(record):
    filter_params = (
        "/openapi.json",
        "OPTIONS",
    )
    return not any(filter_param in str(record) for filter_param in filter_params)


logger.add(
    sys.stdout,
    format=__FORMAT,
    level="INFO",
    filter=exclude_logfilter,
    enqueue=True,
)


def body_to_dict(content_type: str, data: Any) -> dict:
    def urlencoded(raw: str) -> dict:
        body = {}
        elements = raw.split("&")
        for element in elements:
            key, value = element.split("=")
            body[key] = value
        return body

    def to_json(raw: str) -> dict:
        return json.loads(raw)

    if isinstance(data, bytes):
        try:
            data = data.decode("utf8")
        except UnicodeDecodeError:
            return {}
    if content_type == "application/json":
        try:
            return to_json(data)
        except Exception as exc:
            return {"exc": exc, "invalid_body": data}

    if content_type == "application/x-www-form-urlencoded":
        try:
            return urlencoded(data)
        except Exception as exc:
            return {"exc": exc, "invalid_body": data}
    return data


def censore_fields(data: dict) -> dict:
    fields = (
        "password",
        "image",
        "refresh_token",
        "access_token",
        "api_key",
    )

    def _mask_data(data_copy: dict) -> dict:
        if not isinstance(data_copy, dict):
            return data_copy
        for field in fields:
            if data_copy.get(field):
                data_copy[field] = "***"
        return data_copy

    if isinstance(data, dict):
        data_copy = data.copy()
        return _mask_data(data_copy)
    if isinstance(data, list):
        data_copy = data.copy()
        return [_mask_data(element) for element in data_copy]
    return data


def get_log_headers(headers: dict) -> dict:
    fields = (
        "user-agent",
        "content-type",
        "user-phone",
        "profiles",
    )
    log_headers = {}
    for field in fields:
        header = headers.get(field)
        log_headers[field] = header
    return log_headers
