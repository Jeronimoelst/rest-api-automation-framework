import pytest

@pytest.fixture(scope="function")
def sample_fixture():
    print("Sample fixture setup")


@pytest.fixture(scope="module")
def module_fixture():
    print("Module fixture setup")

@pytest.fixture(scope="session")
def session_fixture():
    print("Session fixture setup")
'''
def test_one(sample_fixture, module_fixture, session_fixture):
    print("Ejecutando test_one")


def test_two(sample_fixture, module_fixture, session_fixture):
    print("Ejecutando test_two")
'''

@pytest.fixture
def base_url():
    return "https://jsonplaceholder.typicode.com"

@pytest.fixture
def api_config(base_url):
    return {
        "base_url": base_url,
        "timeout": 5
    }

def test_api_config(api_config):
    assert api_config["base_url"] == "https://jsonplaceholder.typicode.com"
    assert api_config["timeout"] == 5

@pytest.fixture
def test_environment():
    print("Setting up test environment")

    yield

    print("Tearing down test environment")

def test_environment_one(test_environment):
    print("Running test_environment_one"  )
    assert True

def test_environment_two(test_environment):
    print("Running test_environment_two")
    assert True