import json
import pytest

from json_management.write import write_json_file
from json_management.open import read_json_file


def test_write_json_file_round_trip(tmp_path):
    file = tmp_path / "test.json"
    data = {"total": 1, "safe": [{"id": 1}], "risky": [], "empty": [{}]}
    write_json_file(str(file), data)
    result = read_json_file(str(file))
    assert result == data


def test_write_json_file_creates_file(tmp_path):
    file = tmp_path / "new.json"
    assert not file.exists()
    write_json_file(str(file), {"total": 0})
    assert file.exists()


def test_write_json_file_uses_indent(tmp_path):
    file = tmp_path / "indented.json"
    write_json_file(str(file), {"key": "value"})
    content = file.read_text()
    assert "\n" in content


def test_write_json_file_invalid_path_raises():
    from common.exception import UnknownError
    with pytest.raises(UnknownError):
        write_json_file("/nonexistent/path/file.json", {"key": "value"})
