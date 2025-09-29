# test helper functions

import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), "..", ".."))

from src.config import station_name
from src.helpers import build_url, make_api_call

url = build_url("locations", query=station_name)
result = make_api_call(url)
print(f"Result: {result}")

