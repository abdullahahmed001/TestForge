from __future__ import annotations

from collections.abc import Sequence

from pydantic import BaseModel, ValidationError
from requests import Response


def assert_status_code(response: Response, expected_status: int) -> None:
    actual = response.status_code
    assert actual == expected_status, (
        f"Expected status code {expected_status}, but got {actual}. "
        f"Response body: {response.text}"
    )


def assert_json_has_keys(payload: dict, required_keys: Sequence[str]) -> None:
    missing = [key for key in required_keys if key not in payload]
    assert not missing, f"Missing keys in payload: {missing}. Payload: {payload}"


def validate_schema(data, schema: type[BaseModel]) -> BaseModel:
    try:
        return schema.model_validate(data)
    except ValidationError as exc:
        raise AssertionError(
            f"Schema validation failed for {schema.__name__}: {exc}"
        ) from exc


def validate_schema_list(data: list[dict], schema: type[BaseModel]) -> list[BaseModel]:
    return [validate_schema(item, schema) for item in data]

