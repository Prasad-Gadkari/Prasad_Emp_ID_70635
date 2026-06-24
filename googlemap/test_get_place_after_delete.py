from playwright.sync_api import APIRequestContext
import pytest
import json
filepath = r"C:\Users\PRASAD\OneDrive\Desktop\Playwright training June\global_gm.json"
@pytest.mark.order(6)
@pytest.mark.dependency(scope="session", depends=["delete_place"])def test_get_place_after_delete(before_each_test: APIRequestContext):
    with open(filepath, "r") as file:
        data = json.load(file)

    place_id = data["place_id"]
    key = data["key"]

    response = before_each_test.get(f"/maps/api/place/get/json?place_id={place_id}&key={key}")

    assert response.status == 400 or response.status == 404
    print(json.dumps(response.json(), indent=4))