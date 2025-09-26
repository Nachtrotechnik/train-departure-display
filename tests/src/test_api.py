# test api-client functions

import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), "..", ".."))

from src.config import station_id
from src.api_client import search_station, fetch_train_data, get_station_info
from src.data_processor import (
    flatten_departures,
    create_departures_dataframe,
    filter_target_lines,
)


if __name__ == "__main__":
    print("")
    print("Testing station_search()...")
    result_station = search_station()
    print(f"Result: {result_station}")
    print("")

    print("Testing get_station_info()...")
    result_info = get_station_info(station_id=station_id)
    print(f"Result: {result_info}")
    print("")

    print("Testing fetch_train_data()...")
    result_train = fetch_train_data(station_id=station_id)
    print(f"Result: {result_train}")
    print("")

    print("Get data from API")
    print("")
    data = fetch_train_data(station_id=station_id)
    print(f"API response: {data}")
    print("")

    print("Extract departures")
    departures = data.get("departures", [])
    print(f"Raw departures: {len(departures)} items")
    print("")

    print("Testing flatten_departures directly")
    print("")
    # Here, we use an empty list as a positional argument.
    flattened = flatten_departures(departures)
    print(f"Flattened {len(flattened)} items")
    print("")

    print("Create DataFrame")
    print("")
    df = create_departures_dataframe(departures)
    print(f"Departures dataframe shape: {df.shape}")
    print("")

    print("Check data structure")
    print("")
    print("Columns:", df.columns.tolist())
    print("")
    print("Number of rows:", len(df))
    print("Line names only:")
    print(df["line_name"])
    print("")

    print("Testing filter for target lines")
    print("")
    result_filter = filter_target_lines(
        df, target_lines=["S41", "S42", "U7", "S45", "S46", "S47"]
    )
    print(f"Filtered: {len(result_filter)} items")
    print("")
