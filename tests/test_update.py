from utils.api_client import put_request
import pytest


def test_update_post(update_payload):
    

    response = put_request("/posts/5", update_payload)
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == update_payload["title"]
    assert data["body"] == update_payload["body"]
    assert data["userId"] == update_payload["userId"]
    assert data["id"] == update_payload["id"]