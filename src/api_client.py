# Train Departure Display System - API Client Module

"""
API Client Module for Train Departure Display System

This module handles all interactions with the VBB (Verkehrsverbund Berlin-Brandenburg) API.
It provides functions to search for stations, get station information, and fetch
departure data for specific stations.

Performance Characteristics:
- Time Complexity: O(n) for station search, O(1) for other operations
- Space Complexity: O(n) where n = number of departures
- Network Bound: All operations depend on API response times

Dependencies:
- requests: HTTP client library
- .error_handler: Centralized error handling
- .helpers: URL building and API call utilities
- .config: Configuration settings

Author: Train Departure Display Team
Version: 1.0.0
Last Updated: 2024
"""

from .error_handler import ErrorHandler
from .helpers import build_url, make_api_call
from .config import station_name, station_id

error_handler = ErrorHandler()


def search_station(query=station_name):
    """Search for stations by name using the VBB API.
    
    This function searches for stations matching the given query and returns
    the first station that contains the configured station name.
    
    Args:
        query (str, optional): Station name to search for. Defaults to 
                              station_name from config.
    
    Returns:
        dict: Station information dictionary containing:
            - type: Station type (e.g., "stop")
            - id: Unique station identifier
            - name: Station name
            - location: GPS coordinates
            - products: Available transport types
        Empty dict {} if no matching station found.
    
    Time Complexity: O(n) where n = number of stations returned
    Space Complexity: O(1) - constant space usage
    
    Example:
        >>> station = search_station("Neukölln")
        >>> print(station['name'])
        S+U Neukölln (Berlin)
    """
    station_url = build_url("locations", query=query)
    #print(f"DEBUG: URL = {station_url}")
    data = make_api_call(station_url)

    if not data:
        return {}

    # Your business logic here
    for station in data:
        if f"{station_name}" in station.get("name", ""):
            return station

    error_handler.print_error("invalid_station")
    return {}


def get_station_info(station_id=station_id):
    """Get detailed information about a specific station.
    
    Retrieves comprehensive information about a station using its unique ID.
    This includes location details, available transport types, and metadata.
    
    Args:
        station_id (str, optional): Unique station identifier. Defaults to 
                                   station_id from config.
    
    Returns:
        dict: Detailed station information dictionary containing:
            - Station metadata
            - Location information
            - Available transport products
            - Additional station details
        Empty dict {} if station not found or API error.
    
    Time Complexity: O(1) - single API call
    Space Complexity: O(1) - constant space usage
    
    Example:
        >>> info = get_station_info("900078201")
        >>> print(info['name'])
        S+U Neukölln (Berlin)
    """
    #print(f"Getting info for station: {station_id}")
    station_url = build_url(f"stops/{station_id}")
    data = make_api_call(station_url)

    if not data:
        return {}

    #print("DEBUG: Station info retrieved")
    return data  # ← Just return the data directly!


def fetch_train_data(station_id=station_id):
    """Fetch train departure data for a specific station.
    
    Retrieves real-time departure information including train lines, directions,
    delays, platforms, and departure times. This is the core function for
    getting live train data.
    
    Args:
        station_id (str, optional): Unique station identifier. Defaults to 
                                   station_id from config.
    
    Returns:
        dict: Departure data dictionary containing:
            - departures: List of departure objects
            - Each departure contains:
                - line: Train line information
                - direction: Destination
                - when: Scheduled departure time
                - delay: Delay in seconds
                - platform: Platform number
                - remarks: Status messages
        Empty dict {} if no departures or API error.
    
    Time Complexity: O(1) - single API call
    Space Complexity: O(n) where n = number of departures
    
    Example:
        >>> data = fetch_train_data()
        >>> print(f"Found {len(data['departures'])} departures")
        Found 15 departures
    """
    #print(f"station id: {station_id}")
    departures_url = build_url(f"stops/{station_id}/departures/")
    #print(f"DEBUG: URL = {departures_url}")
    data = make_api_call(departures_url)

    if not data or "departures" not in data:
        return {}
    if not data.get("departures"):
        error_handler.print_error("no_departures")
        return {}

    #print(f"DEBUG: Found {len(data['departures'])} departures")
    return data
