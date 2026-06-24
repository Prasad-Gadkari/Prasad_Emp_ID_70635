from pathlib import Path
from playwright.sync_api import APIRequestContext
import pytest
import json

GM_FILE = Path(__file__).resolve().parents[1] / "global_gm.json"


@pytest.mark.order(4)
@pytest.mark.dependency(scope="session", depends=["update_place"])
def test_get_place_after_update(before_each_test: APIRequestContext):
    data = json.loads(GM_FILE.read_text())

    place_id = data.get("place_id")
    key = data.get("key")

    response = before_each_test.get(f"/maps/api/place/get/json?place_id={place_id}&key={key}")

    assert response.status == 200
    print(json.dumps(response.json(), indent=4))