from utils.api_client import patch_request

def test_patch_post(patch_payload):

    response = patch_request("/posts/5", patch_payload)
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == patch_payload["title"]
    
