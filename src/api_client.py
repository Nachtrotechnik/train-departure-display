# all train data related functions

import json
import requests

from .error_handler import ErrorHandler
from .helpers import build_url
from .config import station_name, station_id, timeout

error_handler = ErrorHandler()


# Find stations by name
def search_station(query=station_name):
    station_url = build_url("locations", query=query)
    print(f"DEBUG: URL = {station_url}")
    try:
        response = requests.get(url=station_url, timeout=timeout)
        if response.status_code == 200:
            print("Connection established")
            data = response.json()
            if not data:
                error_handler.print_error("data")
                return {}

            # Add filtering logic here
            for station in data:
                if "S+U Neukölln" in station.get("name", ""):
                    return station

            # if not found
            error_handler.print_error(
                "invalid_station", "station not found, choose another one"
            )
            return {}
        else:
            error_handler.handle_api_error(response.status_code)
            return False
    except requests.exceptions.Timeout:
        error_handler.print_error("timeout")
        return False
    except requests.exceptions.ConnectionError:
        error_handler.print_error("connection")
        return False
    except json.JSONDecodeError as e:
        error_handler.handle_json_error(e)
        return {}  # empty dictionary
    except Exception as e:
        error_handler.handle_connection_error(e)
        return False


# Get station info for specific station id
def get_station_info(station_id=station_id):
    """Get detailed information about a specific station"""
    print(f"Getting info for station: {station_id}")
    station_url = build_url(f"stops/{station_id}")
    print(f"DEBUG: URL = {station_url}")

    try:
        response = requests.get(url=station_url, timeout=timeout)
        if response.status_code == 200:
            print("Connection established")
            data = response.json()

            # Data validation
            if not data:
                error_handler.print_error("data")
                return {}

            print("DEBUG: Station info retrieved")
            return data
        else:
            error_handler.handle_api_error(response.status_code)
            return {}
    except requests.exceptions.Timeout:
        error_handler.print_error("timeout")
        return {}
    except requests.exceptions.ConnectionError:
        error_handler.print_error("connection")
        return {}
    except json.JSONDecodeError as e:
        error_handler.handle_json_error(e)
        return {}
    except Exception as e:
        error_handler.handle_connection_error(e)
        return {}


# Get departures for station
def fetch_train_data(station_id=station_id):
    """Fetch train departure data for a specific station"""
    print(f"station id: {station_id}")
    departures_url = build_url(f"stops/{station_id}/departures/")
    print(f"DEBUG: URL = {departures_url}")

    try:
        response = requests.get(url=departures_url, timeout=timeout)
        if response.status_code == 200:
            print("Connection established")
            data = response.json()

            # Data validation
            if not data or "departures" not in data:
                error_handler.print_error("data_missing")
                return {}

            if not data.get("departures"):
                error_handler.print_error("no_departures")
                return {}

            # 'len' is a built-in Python function that returns the number of items in an object.
            print(f"DEBUG: Found {len(data['departures'])} departures")
            return data
        else:
            error_handler.handle_api_error(response.status_code)
            return {}
    except requests.exceptions.Timeout:
        error_handler.print_error("timeout")
        return {}
    except requests.exceptions.ConnectionError:
        error_handler.print_error("connection")
        return {}
    except json.JSONDecodeError as e:
        error_handler.handle_json_error(e)
        return {}
    except Exception as e:
        error_handler.handle_connection_error(e)
        return {}
