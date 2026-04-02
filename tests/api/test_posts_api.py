from __future__ import annotations

import pytest

from framework.api.schemas import PostSchema
from framework.utils import assert_json_has_keys, assert_status_code, validate_schema_list


@pytest.mark.api
@pytest.mark.smoke
def test_get_posts_returns_success(api_client):
    response = api_client.get("/posts")

    assert_status_code(response, 200)
    body = response.json()

    assert isinstance(body, list)
    assert len(body) > 0

    validated_posts = validate_schema_list(body, PostSchema)
    first_post = validated_posts[0]

    assert_json_has_keys(body[0], ["userId", "id", "title", "body"])
    assert first_post.id > 0
    assert first_post.title.strip() != ""
