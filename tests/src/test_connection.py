# teseting request vbb api connection

import requests
import json
import time
import datetime
import sys
import os

#Add project root to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from src import error_handler
from src.error_handler import ErrorHandler

vbb_url = "https://v6.vbb.transport.rest/"
station_ID = 900000078201
timeout = 5 

#Initialize error handler
error_handler = ErrorHandler()

def test_connection():
    """Test API connection with professional error handling"""
    try:
        # Make the request with timeout
        response = requests.head(vbb_url, timeout=timeout)
        
        # Check if request was successful
        if response.status_code == 200:
            print("Connection established")
            return True
        else:
            error_handler.handle_api_error(response.status_code)
            return False
            
    except requests.exceptions.Timeout:
        error_handler.print_error('timeout')
        return False
        
    except requests.exceptions.ConnectionError:
        error_handler.print_error('connection')
        return False
        
    except Exception as e:
        error_handler.handle_connection_error(e)
        return False

if __name__ == "__main__":
    test_connection()
