# Train Departure Display System - Helper Functions Module

"""
Helper Functions Module for Train Departure Display System

This module provides utility functions for API interactions, URL construction,
and data validation. These functions are used across multiple modules to
ensure consistent behavior and reduce code duplication.

Key Functions:
- build_url(): Constructs API URLs with query parameters
- validate_api_data(): Validates API response data
- make_api_call(): Centralized API request handling with error management

Performance Characteristics:
- build_url(): O(k) where k = number of query parameters
- validate_api_data(): O(1) - constant time validation
- make_api_call(): O(1) - single HTTP request

Dependencies:
- requests: HTTP client library
- json: JSON parsing
- urllib.parse: URL encoding
- .error_handler: Centralized error handling
- .config: Configuration settings

Author: Train Departure Display Team
Version: 1.0.0
Last Updated: 2024
"""
import requests
import json
from .config import timeout
from urllib.parse import urlencode
from .error_handler import ErrorHandler

error_handler = ErrorHandler()


def build_url(endpoint, **kwargs):
    """Constructs a URL for the VBB API with optional query parameters.
    
    This function builds complete URLs for API endpoints, handling query
    parameter encoding automatically. It's the foundation for all API
    interactions in the system.
    
    Args:
        endpoint (str): The API endpoint path (e.g., 'locations', 
                        'stops/900078201/departures/').
        **kwargs: Additional query parameters as key-value pairs.
                 Common parameters:
                 - query: Search term for station names
                 - fuzzy: Enable fuzzy search (true/false)
                 - limit: Maximum number of results
    
    Returns:
        str: Complete URL with base URL, endpoint, and query parameters.
    
    Time Complexity: O(k) where k = number of query parameters
    Space Complexity: O(1) - constant space usage
    
    Examples:
        >>> build_url("locations", query="Neukölln")
        'https://v6.vbb.transport.rest/locations?query=Neuk%C3%B6lln'
        
        >>> build_url("stops/900078201/departures/")
        'https://v6.vbb.transport.rest/stops/900078201/departures/'
    
    Notes:
        - Base URL is hardcoded to VBB API v6
        - Query parameters are automatically URL-encoded
        - Empty kwargs result in no query string
    """
    base_url = "https://v6.vbb.transport.rest/"
    url = base_url + endpoint
    if kwargs:
        # 'urlencode' converts the kwargs dictionary into a URL-encoded query string.
        # The '?' marks the beginning of the query string in the URL.
        url += "?" + urlencode(kwargs)
    return url


def validate_api_data(data):
    """Validates API response data for basic integrity.
    
    Performs basic validation on API response data to ensure it's not empty
    or None. This is a lightweight check before processing data further.
    
    Args:
        data: API response data (dict, list, or None)
    
    Returns:
        bool: True if data is valid (not empty/None), False otherwise
    
    Time Complexity: O(1) - constant time validation
    Space Complexity: O(1) - constant space usage
    
    Examples:
        >>> validate_api_data({"departures": []})
        True
        
        >>> validate_api_data(None)
        False
        
        >>> validate_api_data([])
        False
    
    Notes:
        - Only checks for None/empty, not data structure validity
        - Prints error message via ErrorHandler if validation fails
        - Used as a first-line defense against malformed API responses
    """
    if not data:
        error_handler.print_error("data")
        return False
    return True


def make_api_call(url, timeout=timeout):
    """Makes HTTP GET requests to the VBB API with comprehensive error handling.
    
    This is the central function for all API interactions. It handles HTTP
    requests, response validation, and error management in a consistent way.
    All API calls in the system should use this function.
    
    Args:
        url (str): Complete URL for the API endpoint
        timeout (int, optional): Request timeout in seconds. Defaults to
                                timeout from config.
    
    Returns:
        dict or bool: API response data as dictionary if successful,
                     False if error occurred, empty dict {} if validation fails
    
    Time Complexity: O(1) - single HTTP request
    Space Complexity: O(n) where n = response size
    
    Error Handling:
        - TimeoutError: Request exceeds timeout limit
        - ConnectionError: Network connectivity issues
        - JSONDecodeError: Invalid JSON response
        - HTTP Status Codes: 404, 500+ handled appropriately
        - General Exceptions: Caught and logged
    
    Examples:
        >>> data = make_api_call("https://v6.vbb.transport.rest/locations?query=Neukölln")
        >>> print(len(data))
        10
        
        >>> result = make_api_call("https://invalid-url.com")
        >>> print(result)
        False
    
    Notes:
        - Prints "Connection established" on successful requests
        - Uses centralized ErrorHandler for consistent error messages
        - Returns different types based on error type for flexibility
    """
    try:
        response = requests.get(url, timeout=timeout)
        if response.status_code == 200:
            print("Connection established")
            data = response.json()
            if validate_api_data(data):
                return data
            else:
                return {}
        else:
            error_handler.handle_api_error(response.status_code)
            return {}
    except requests.exceptions.Timeout:
        error_handler.print_error("timeout")
        return False
    except requests.exceptions.ConnectionError:
        error_handler.print_error("connection")
        return False
    except json.JSONDecodeError as e:
        error_handler.handle_json_error(e)
        return {}
    except Exception as e:
        error_handler.handle_connection_error(e)
        return False
