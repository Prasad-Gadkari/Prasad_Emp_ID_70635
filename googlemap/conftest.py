import json
import pytest
from pathlib import Path

# Resolve project root relative to this file
GM_FILE = Path(__file__).resolve().parents[1] / "global_gm.json"
if GM_FILE.exists():
    with GM_FILE.open("r", encoding="utf-8") as f:
        data = json.load(f)
else:
    data = {"base_url": "https://rahulshettyacademy.com"}


@pytest.fixture(scope="function")
def before_each_test(playwright):
    request = playwright.request.new_context(base_url=data.get("base_url"))
    yield request
    request.dispose()