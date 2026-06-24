from pathlib import Path
from playwright.sync_api import APIRequestContext
import pytest
import json

GM_FILE = Path(__file__).resolve().parents[1] / "global_gm.json"


@pytest.mark.order(1)
@pytest.mark.dependency(scope="session", name="add_place")
def test_add_place(before_each_test: APIRequestContext):
  # Load the global gm file
  data = {}
  if GM_FILE.exists():
    data = json.loads(GM_FILE.read_text())

  key = data.get("key", "qaclick123")

  payload = {
    "location": {"lat": -38.383494, "lng": 33.427362},
    "accuracy": 50,
    "name": "BajajFinSer",
    "phone_number": "(+91) 983 893 3937",
    "address": "29, side layout, cohen 09",
    "types": ["shoe park", "shop"],
    "website": "http://google.com",
    "language": "French-IN",
  }

  # Send the POST request to add a place (serialize body)
  response = before_each_test.post(f"/maps/api/place/add/json?key={key}", data=json.dumps(payload), headers={"Content-Type": "application/json"})

  assert response.status == 200
  body = response.json()
  print(json.dumps(body, indent=4))

  # persist place_id and key back to project-level global_gm.json
  data["place_id"] = body.get("place_id")
  data["key"] = key
  GM_FILE.write_text(json.dumps(data, indent=2))