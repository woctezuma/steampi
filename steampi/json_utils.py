from __future__ import annotations

import json
import logging
from typing import Any

import requests

logger = logging.getLogger(__name__)


def get_data_path() -> str:
    return 'data/'


def download_json_data(url: str, verbose: bool = True) -> tuple[Any, int]:
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
    else:
        data = None
        if verbose:
            logger.warning(
                'Faulty response status code = %s for url = %s',
                response.status_code,
                url,
            )

    return data, response.status_code


def save_json_data(json_filename: str, json_data: Any) -> bool:
    json_as_str = json.dumps(json_data)

    with open(json_filename, 'w', encoding='utf8') as f:
        # Reference: https://stackoverflow.com/a/8710579/
        print(json_as_str, file=f)

    return True


def load_json_data(json_filename: str) -> Any:
    with open(json_filename, encoding='utf8') as f:
        data = json.load(f)

    return data
