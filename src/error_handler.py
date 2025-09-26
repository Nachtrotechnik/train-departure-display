# Error Handling Class for Train Departure Display System

class ErrorHandler:
    """Handles all error types and provides user-friendly messages"""
    
    def __init__(self):
        self.error_messages = {
            # Yes, this is a dictionary mapping error types to user-friendly error messages.
            'data': "Can't access Data",
            'json_error': "📄 JSON Error: Could not parse response data",
            'station': "Station can not be found",
            'connection': "❌ Connection Error: Could not reach the server",
            'timeout': "⏰ Timeout Error: Request took too long",
            'invalid_station': "🚫 Invalid Station: Station not found",
            'api_error': "�� API Error: Server returned an error",
            'network': "🌐 Network Error: Check your internet connection",
            'unknown': "💥 Unknown Error: Something went wrong"
        }
    def print_error(self, error_type, details=""):
        """Print error message with optional details"""
        if error_type in self.error_messages:
            print(self.error_messages[error_type])
            if details:
                print(f"Details: {details}")
        else:
            print(self.error_messages['unknown'])
            print(f"Details: {error_type}")
    
    def handle_json_error(self,error):
        """Handle Json parsing errors"""
        self.print_error('json_error', str(error))
    
    def handle_connection_error(self, error):
        """Handle connection-related errors"""
        # str() is a built-in Python function that converts its argument to a string.
        # Here, we use str(error) to get the string representation of the error object,
        # so we can check if the word "timeout" appears in the error message (case-insensitive).
        if "timeout" in str(error).lower():
            self.print_error('timeout')
        elif "connection" in str(error).lower():
            self.print_error('connection')
        elif "station" in str(error).lower():
            self.print_error('station')
        elif "data" in str(error).lower():
            self.print_error('data')    
        else:
            self.print_error('network', str(error))
    
    def handle_api_error(self, status_code):
        """Handle API-related errors"""
        if status_code == 404:
            self.print_error('invalid_station')
        elif status_code >= 500:
            self.print_error('api_error', f"Server error: {status_code}")
        else:
            self.print_error('api_error', f"HTTP {status_code}")