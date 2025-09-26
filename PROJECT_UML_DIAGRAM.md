# Train Departure Display System - UML Class Diagram

## System Overview
This diagram shows the architecture and relationships between components in our train departure display system.

## UML Class Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                    Train Departure Display System                │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   ErrorHandler  │    │   ApiClient     │    │    Helpers      │
├─────────────────┤    ├─────────────────┤    ├─────────────────┤
│ - error_messages │    │ + search_station│    │ + build_url()  │
│ + print_error()  │    │ + get_station_  │    │ + format_data() │
│ + handle_*()     │    │   info()        │    │ + validate_id() │
└─────────────────┘    │ + fetch_train_   │    └─────────────────┘
                       │   data()        │
                       └─────────────────┘
                                │
                                ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│     Config      │    │   DataProcessor │    │   Main App      │
├─────────────────┤    ├─────────────────┤    ├─────────────────┤
│ - station_name   │    │ + flatten_      │    │ + main()        │
│ - station_id     │    │   departures()  │    │ + run_workflow  │
│ - timeout        │    │ + filter_lines  │    │ + display_data  │
│ - vbb_base_url   │    │ + create_df()   │    └─────────────────┘
└─────────────────┘    └─────────────────┘
                                │
                                ▼
                       ┌─────────────────┐
                       │   Pandas DF     │
                       ├─────────────────┤
                       │ - departures    │
                       │ - columns:      │
                       │   line_name     │
                       │   direction     │
                       │   platform     │
                       │   delay        │
                       │   when         │
                       │   status_text  │
                       └─────────────────┘
```

## Component Descriptions

### Core Components

#### ErrorHandler
- **Purpose**: Centralized error management and user-friendly error messages
- **Key Methods**:
  - `print_error()` - Display error messages
  - `handle_connection_error()` - Handle network issues
  - `handle_api_error()` - Handle API response errors
  - `handle_json_error()` - Handle JSON parsing errors

#### ApiClient
- **Purpose**: Interface with VBB public transport API
- **Key Methods**:
  - `search_station(query)` - Find stations by name
  - `get_station_info(station_id)` - Get detailed station information
  - `fetch_train_data(station_id)` - Get real-time departure data

#### Helpers
- **Purpose**: Utility functions for common operations
- **Key Methods**:
  - `build_url(endpoint, **kwargs)` - Construct API URLs
  - `format_data()` - Format data for processing
  - `validate_id()` - Validate station IDs

#### Config
- **Purpose**: Centralized configuration management
- **Key Properties**:
  - `station_name` - Default station name
  - `station_id` - Default station ID
  - `timeout` - API request timeout
  - `vbb_base_url` - VBB API base URL

### Data Processing Components

#### DataProcessor
- **Purpose**: Process and transform API data for display
- **Key Methods**:
  - `flatten_departures()` - Convert nested JSON to flat structure
  - `filter_lines()` - Filter for specific train lines (S41, S42, U7)
  - `create_df()` - Create Pandas DataFrame

#### Pandas DataFrame
- **Purpose**: Structured data representation for analysis and display
- **Key Columns**:
  - `line_name` - Train line (S41, S42, U7)
  - `direction` - Destination
  - `platform` - Platform number
  - `delay` - Delay in seconds
  - `when` - Actual departure time
  - `status_text` - Status messages

### Application Components

#### Main App
- **Purpose**: Orchestrate the complete workflow
- **Key Methods**:
  - `main()` - Application entry point
  - `run_workflow()` - Execute complete process
  - `display_data()` - Present data to user

## Data Flow

```
1. Config → Provides settings to ApiClient
2. ApiClient → Uses Helpers and ErrorHandler
3. ApiClient → Fetches data from VBB API
4. DataProcessor → Processes raw API data
5. Pandas DataFrame → Stores structured data
6. Main App → Orchestrates workflow and displays results
```

## Dependencies

- **ApiClient** depends on: ErrorHandler, Helpers, Config
- **DataProcessor** depends on: ApiClient output
- **Main App** depends on: All components
- **Helpers** is independent utility functions

## File Structure

```
src/
├── api_client.py      # ApiClient class
├── error_handler.py   # ErrorHandler class
├── helpers.py         # Helper functions
├── config.py          # Configuration management
├── data_processor.py  # DataProcessor class (to be created)
└── main.py           # Main application

tests/
├── src/
│   ├── test_api.py    # API testing
│   └── test_config.py # Config testing

data/                 # Data storage
.env                  # Environment variables
requirements.txt      # Dependencies
```

## Implementation Status

- ✅ ErrorHandler - Complete
- ✅ ApiClient - Complete (needs refactoring)
- ✅ Helpers - Complete
- ✅ Config - Complete
- ✅ DataProcessor - Complete
- ✅ Pandas Integration - Complete
- 🔄 Main App - Basic structure complete
- ⏳ Display System - Pending
- ⏳ Code Refactoring - In Progress

## Next Steps

1. Refactor ApiClient to remove duplicated code
2. Create generic make_api_call() function
3. Build main.py application workflow
4. Create user-friendly display system
5. Add comprehensive testing

---

*Created: Session 5 - Function Implementation & Data Processing*
*Last Updated: Session 5 - Data Processing Complete, Ready for Refactoring*
