# Create the display function: calling api data, filter and show data
import pandas as pd
from .config import station_name


def display_departures(dataframe):
    """Display train departures in a table format.
    
    Optimized for Raspberry Pi:
    - Avoids DataFrame copying to reduce memory usage
    - Uses in-place operations where possible
    - Time Complexity: O(n log n) due to sorting
    - Space Complexity: O(n) - minimal additional memory
    
    Args:
        dataframe (pd.DataFrame): DataFrame containing departure data
    """
    # Check if DataFrame is empty
    if dataframe.empty:
        print(f"\n🚂 Train Departures - {station_name}")
        print("=" * 50)
        print("No departures available")
        print("=" * 50)
        return

    # Optimize: Avoid copying DataFrame to reduce memory usage
    # Create new columns in-place instead of copying entire DataFrame
    display_df = dataframe.assign(
        departure_time=pd.to_datetime(dataframe["when"]).dt.strftime("%H:%M"),
        delay_status=dataframe["delay"].apply(
            lambda x: f"+{x // 60} min" if x > 0 else "On time"
        )
    )

    # Note: The formatting is now done above using .assign() for better memory efficiency

    # Select and rename columns for display
    display_columns = {
        "line_name": "Line",
        "direction": "Direction",
        "departure_time": "Time",
        "delay_status": "Status",
    }

    # Here, we are selecting only the columns specified in display_columns for display.
    # display_columns is a dictionary mapping the original column names to their display names.
    # .keys() returns a view of the dictionary's keys, i.e., the original column names we want to keep.
    # We convert this view to a list so we can use it to select columns from the DataFrame in the correct order.
    # After selecting these columns, we use .rename(columns=display_columns) to rename them for display.
    # For example, 'line_name' becomes 'Line', 'direction' becomes 'Direction', etc.
    display_df = display_df[list(display_columns.keys())].rename(
        columns=display_columns
    )

    # Good question! The correct method is 'sort_values', not 'sort_value'.
    # 'sort_values' is a method of the pandas DataFrame used to sort by one or more columns.
    # Here, we sort the DataFrame by the 'Time' column (which is the display name for departure time).
    display_df = display_df.sort_values("Time")

    # Display the table
    print(f"\n Train Departures - {station_name}")
    # The expression "=" * 50 creates a string with 50 equal signs, which is used to print a horizontal separator line for visual clarity in the console output.
    print("=" * 50)
    # The 'index=False' parameter in to_string() tells pandas NOT to print the DataFrame's row index.
    # By default, pandas includes the row numbers (0, 1, 2, ...) as the first column in the output.
    # For a cleaner display (like a table for users), we usually don't want to show these row numbers.
    # Try removing 'index=False' and see how the output changes!
    print(display_df.to_string(index=False))
    print("=" * 50)
