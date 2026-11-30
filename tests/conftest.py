import pytest



@pytest.fixture
def payload():
        return {
        "title": "Mi primer test API",
        "body": "Prueba automatizada con Pytest",
        "userId": 1
    }

@pytest.fixture
def patch_payload():
    return {
        "title": "Título modificado mediante PATCH"
    }


@pytest.fixture
def update_payload():
    return{
        "id": 5,
        "title": "Post actualizado",
        "body": "Actualización mediante PUT",
        "userId": 1
    }