#configure settings for time-depatures-display
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# Get environment variables
station_name = os.environ.get('DEFAULT_STATION_NAME', 'S+U Neukölln (Berlin)')
station_id = os.environ.get("DEFAULT_STATION_ID", "900078201")
timeout = int(os.environ.get('API_TIMEOUT', '5'))