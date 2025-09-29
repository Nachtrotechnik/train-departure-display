# train departure live display

import sys
import os
import time

# Add project root to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from tests.src.test_connection import test_connection
from src.api_client import fetch_train_data
from src.data_processor import create_departures_dataframe, filter_target_lines
from src.display_departures import display_departures
from src.error_handler import ErrorHandler
from src.config import refresh, max_errors

from dotenv import load_dotenv

load_dotenv()
error_handler = ErrorHandler()


def main():
    if test_connection():
        last_df = None
        error_count = 0
        last_update_time = None

        print("✅ API connection successful!")
        print("🚂 Proceeding with train departure data...")

        while True:
            os.system("clear")
            try:
                # Step 1: Fetch train data from API
                data = fetch_train_data()

                if not data or "departures" not in data:
                    error_handler.print_error("departures")
                    return None

                # Step 2: Process raw data into DataFrame
                df = create_departures_dataframe(data["departures"])

                # Step 3: Filter for target lines
                filtered_df = filter_target_lines(df)

                # Step 4: Display formatted table
                display_departures(filtered_df)
                
                # Step 6: Store last data
                last_df = filtered_df

                # Step 7: Reset error count
                error_count = 0
                
                # Step 8: Wait before next refresh
                time.sleep(refresh)

            except Exception as e:
                os.system("clear")
                print(f"❌ Error in main workflow: {e}")

                # Display the last known departures and show error message
                display_departures(last_df)
                error_handler.print_error("last_data")
                print(f"Next refresh in {refresh} seconds")
                # Wait for the refresh interval, increment error count, and check for max errors
                time.sleep(refresh)
                error_count += 1
                if error_count >= max_errors:
                    error_handler.handle_max_errors()
    else:
        error_handler.print_error("api_error")
        print("🌐 Please check your internet connection and try again")


if __name__ == "__main__":
    main()
