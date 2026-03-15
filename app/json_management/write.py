import json
from typing import Any

from common.exception import UnknownError


def write_json_file(file_name: str, data: dict[str, Any]) -> None:
    try:
        with open(file_name, "w") as file:
            json.dump(data, file, indent=2)
    except Exception as e:
        raise UnknownError(f"Couldn't write file {file_name}") from e
