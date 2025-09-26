import pandas as pd


def flatten_departures(departures_list):
    """Flatten departure data for Pandas DataFrame"""
    flattened_data = []

    for departure in departures_list:
        # Extract data from nested structure
        line_name = departure["line"]["name"]
        tripid = departure["tripId"]
        direction = departure["direction"]
        delay = departure["delay"]
        platform = departure["platform"]
        when = departure["when"]

        # Process remarks to get status messages
        status_remarks = []
        for remark in departure.get("remarks", []):
            if remark.get("type") == "status":
                status_remarks.append(remark.get("text"))
            print(f"Status: {status_remarks}")

        # Create dictionary for this departure
        departure_dict = {
            "line_name": line_name,
            "tripId": tripid,
            "direction": direction,
            "platform": platform,
            "when": when,
            "delay": delay,
            "status_text": "; ".join(status_remarks) if status_remarks else None,
        }
        # Add to flattened data
        flattened_data.append(departure_dict)
        print(f"Departure dictionary: {departure_dict}")

    # Return the flattened data
    return flattened_data


# Let's walk through these two functions step by step, with detailed comments to help you understand their purpose and how they work.


def create_departures_dataframe(departures_list):
    """
    Create a Pandas DataFrame from a list of departure dictionaries.

    Args:
        departures_list (list): A list of departure dictionaries, typically from the API.

    Returns:
        pd.DataFrame: A DataFrame where each row represents a train departure, with columns for line, direction, platform, etc.
    """
    # First, we flatten the nested departure data into a list of simple dictionaries.
    flattened_data = flatten_departures(departures_list)
    # Next, we convert this list of dictionaries into a Pandas DataFrame for easier data manipulation.
    df = pd.DataFrame(flattened_data)
    # The DataFrame can now be used for filtering, analysis, or display.
    return df


# Note: The print statement below was referencing 'df' outside the function scope, which would cause an error.
# If you want to see the DataFrame, you should print it after calling the function in your main workflow.


def filter_target_lines(df, target_lines=["S41", "S42", "U7"]):
    """
    Filter the DataFrame to include only departures for specific train lines.

    Args:
        df (pd.DataFrame): The DataFrame containing all departures.
        target_lines (list): A list of line names (e.g., ['S41', 'S42', 'U7']) to filter for.

    Returns:
        pd.DataFrame: A filtered DataFrame containing only the specified lines.
    """
    # We use the .isin() method to check if the 'line_name' column matches any of the target lines.
    # Before filtering, let's check if the 'line_name' column exists in the DataFrame.
    # If not, we should raise an informative error.
    if "line_name" not in df.columns:
        raise KeyError(
            "The DataFrame does not contain a 'line_name' column. Please check the input data structure."
        )
    filtered_df = df[df["line_name"].isin(target_lines)]
    return filtered_df


# Again, the print statement below was referencing variables out of scope and would cause an error.
# To see the filtered results, print them after calling this function in your main workflow.
