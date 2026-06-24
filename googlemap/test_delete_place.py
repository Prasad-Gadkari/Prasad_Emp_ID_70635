from pathlib import Path
from playwright.sync_api import APIRequestContext
import pytest
import json

GM_FILE = Path(__file__).resolve().parents[1] / "global_gm.json"


@pytest.mark.order(5)
@pytest.mark.dependency(scope="session", depends=["add_place"], name="delete_place")
def test_delete_place(before_each_test: APIRequestContext):
    data = json.loads(GM_FILE.read_text())

    place_id = data.get("place_id")
    key = data.get("key")

    payload = {"place_id": place_id, "key": key}

    response = before_each_test.delete(f"/maps/api/place/delete/json?key={key}", data=json.dumps(payload), headers={"Content-Type": "application/json"})

    assert response.status == 200
    print(json.dumps(response.json(), indent=4))