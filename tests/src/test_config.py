# Create a simple test file
# test_config.py
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), "..", ".."))

from src.config import max_errors, station_name, station_id, timeout, refresh, target_lines

print(f"DEFAULT_STATION: {station_name}")
print(f"DEFAULT_ID: {station_id}")
print(f"API_TIMEOUT: {timeout}")
print(f"REFRESH_TIMEOUT: {refresh}")
print(f"TARGET_LINES: {target_lines}")
print(f"MAX_ERRORS: {max_errors}")