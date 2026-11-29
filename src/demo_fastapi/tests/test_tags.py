from unittest.mock import Mock

from fastapi.testclient import TestClient
from redis.exceptions import RedisError
from sqlalchemy.orm import Session

from demo_fastapi.dependencies.cache import get_redis
from demo_fastapi.main import app
from demo_fastapi.models import Tag


def test_list_tags_empty_returns_empty_list(client: TestClient) -> None:
    response = client.get("/api/tags")

    assert response.status_code == 200
    assert response.json() == []


def test_list_tags_returns_all_tags(client: TestClient, db_session: Session) -> None:
    db_session.add_all([Tag(name="bug"), Tag(name="feature")])
    db_session.commit()

    response = client.get("/api/tags")

    assert response.status_code == 200
    assert len(response.json()) == 2


def use_cache(cache: Mock) -> None:
    app.dependency_overrides[get_redis] = lambda: cache


def test_list_tags_cache_hit_returns_cached_tags(client: TestClient) -> None:
    cache = Mock()
    cache.get.return_value = (
        '[{"id": "00000000-0000-0000-0000-000000000001", "name": "cached"}]'
    )
    use_cache(cache)

    response = client.get("/api/tags")

    assert response.status_code == 200
    assert [tag["name"] for tag in response.json()] == ["cached"]
    cache.set.assert_not_called()


def test_list_tags_cache_miss_saves_tags_to_cache(
    client: TestClient, db_session: Session
) -> None:
    db_session.add(Tag(name="bug"))
    db_session.commit()
    cache = Mock()
    cache.get.return_value = None
    use_cache(cache)

    response = client.get("/api/tags")

    assert response.status_code == 200
    assert [tag["name"] for tag in response.json()] == ["bug"]
    cache.set.assert_called_once()


def test_list_tags_redis_error_falls_back_to_db(
    client: TestClient, db_session: Session
) -> None:
    db_session.add(Tag(name="bug"))
    db_session.commit()
    cache = Mock()
    cache.get.side_effect = RedisError
    cache.set.side_effect = RedisError
    use_cache(cache)

    response = client.get("/api/tags")

    assert response.status_code == 200
    assert [tag["name"] for tag in response.json()] == ["bug"]
