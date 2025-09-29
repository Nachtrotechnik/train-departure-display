# configure settings for time-departures-display
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# Get environment variables
station_name = os.environ.get("DEFAULT_STATION_NAME", "S+U Neukölln (Berlin)")
# Let's review each line and add comments to clarify what's happening.
# This will help you understand if it's "right" and what could be improved.

# Get the station ID from environment variables, or use the default for S+U Neukölln (Berlin)
station_id = os.environ.get("DEFAULT_STATION_ID", "900078201")

# Get the API timeout (in seconds) from environment variables, default to 5 seconds
# We convert it to an integer because environment variables are always strings
timeout = int(os.environ.get("API_TIMEOUT", "60"))

# Get the target train lines from environment variables, or use the default list
# The default here is a string, not a Python list. This could cause issues if you expect a list elsewhere.
# Let's parse it into a Python list for safer downstream use.
target_lines_str = os.environ.get("TARGET_LINES", "S41,S42,U7,S45,S46,S47")
# Split the string by commas and strip whitespace to get a list of line names
target_lines = [line.strip() for line in target_lines_str.split(",")]

refresh = int(os.environ.get("REFRESH_INTERVAL", "120"))

# Get the maximum errors before exit from environment variables
max_errors = int(os.environ.get("MAX_ERRORS", "10"))
