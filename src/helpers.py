#create helpers for API functions
from config import timeout
from urllib.parse import urlencode
from error_handler import error_messages

# General URL constructor for API requests.
def build_url(endpoint, **kwargs):
    """
    Constructs a URL for the VBB API.

    Args:
        endpoint (str): The API endpoint (e.g., 'stops/900078201/departures/').
        **kwargs: Additional query parameters as key-value pairs.
            - '**kwargs' is Python syntax for "keyword arguments". It allows you to pass any number of named arguments to the function.
            - Inside the function, 'kwargs' is a dictionary containing all the extra named arguments you provided.
            - For example, calling build_url('stops', id='900078201', fuzzy='true') will result in kwargs = {'id': '900078201', 'fuzzy': 'true'}.

    Returns:
        str: The full URL with query parameters.
            - If any query parameters are provided via kwargs, they are appended to the endpoint after a '?'.
            - The '?' in a URL marks the start of the query string, which is used to pass parameters to the API.
            - For example: build_url('stops', id='900078201', fuzzy='true') 
              will produce: 'https://v6.vbb.transport.rest/stops?id=900078201&fuzzy=true'

    Notes:
        - The 'fuzzy' parameter is a query parameter supported by the VBB API.
        - When 'fuzzy=true', the API will perform a fuzzy search, meaning it will try to find results that are similar to the search term, not just exact matches.
        - This is useful when searching for stations or stops if you are unsure of the exact name or spelling.
        # Yes, both 'query' and 'fuzzy' are passed as keyword arguments (**kwargs) to the function.
        # In the example: build_url('stops', query='neukoelln', fuzzy='true')
        # both 'query' and 'fuzzy' become entries in the kwargs dictionary.
        # So, kwargs = {'query': 'neukoelln', 'fuzzy': 'true'}
        # The function then encodes these as query parameters in the URL.
    """
    base_url = "https://v6.vbb.transport.rest/"
    url = base_url + endpoint
    if kwargs:
        # 'urlencode' converts the kwargs dictionary into a URL-encoded query string.
        # The '?' marks the beginning of the query string in the URL.
        url += "?" + urlencode(kwargs)
    return url

def make_api_call(url, timeout=timeout, error_context=error_messages):
    """Generic function to make API calls with error handling"""

