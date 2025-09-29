# Error Handling Class for Train Departure Display System
import sys

class ErrorHandler:
    """Handles all error types and provides user-friendly messages"""

    def __init__(self):
        self.error_messages = {
            # Yes, this is a dictionary mapping error types to user-friendly error messages.
            "data": "Can't access Data",
            "last_data": "Connection failed, showing last data",
            "no_departures": "Departures can not be found ",
            "json_error": "📄 JSON Error: Could not parse response data",
            "station": "Station can not be found",
            "connection": "❌ Connection Error: Could not reach the server",
            "timeout": "⏰ Timeout Error: Request took too long",
            "invalid_station": "🚫 Invalid Station: Station not found",
            "api_error": "�� API Error: Server returned an error",
            "network": "🌐 Network Error: Check your internet connection",
            "unknown": "💥 Unknown Error: Something went wrong",
            "max_errors_reached": "Check your connection and restart the program"
        }

    def print_error(self, error_type, details=""):
        """Print error message with optional details"""
        if error_type in self.error_messages:
            print(self.error_messages[error_type])
            if details:
                # Ensure details is a string
                details_str = str(details) if details else ""
                print(f"Details: {details_str}")
        else:
            print(self.error_messages["unknown"])
            print(f"Details: {str(error_type)}")

    def handle_json_error(self, error):
        """Handle Json parsing errors"""
        self.print_error("json_error", str(error))

    def handle_connection_error(self, error):
        """Handle connection-related errors"""
        # Safely convert error to string
        try:
            error_str = str(error)
        except Exception:
            error_str = repr(error)

        if "timeout" in error_str.lower():
            self.print_error("timeout")
        elif "connection" in error_str.lower():
            self.print_error("connection")
        elif "station" in error_str.lower():
            self.print_error("station")
        elif "data" in error_str.lower():
            self.print_error("data")
        else:
            self.print_error("network", error_str)

    def handle_api_error(self, status_code):
        """Handle API-related errors"""
        if status_code == 404:
            self.print_error("invalid_station")
        elif status_code >= 500:
            self.print_error("api_error", f"Server error: {str(status_code)}")
        else:
            self.print_error("api_error", f"HTTP {str(status_code)}")

    def handle_max_errors(self):
        """Handle too many consecutive errors"""
        self.print_error('max_errors_reached')
        print("Exit code: 2")
        sys.exit(2)
