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
│ + print_error()  │    │ + get_station_  │    │ + make_api_call│
│ + handle_*()     │    │   info()        │    │ + validate_    │
│ + handle_max_    │    │ + fetch_train_   │    │   api_data()   │
│   errors()       │    │   data()        │    └─────────────────┘
└─────────────────┘    └─────────────────┘
                                │
                                ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│     Config      │    │   DataProcessor │    │ DisplayDepartures│
├─────────────────┤    ├─────────────────┤    ├─────────────────┤
│ - station_name   │    │ + flatten_      │    │ + display_      │
│ - station_id     │    │   departures()  │    │   departures()  │
│ - timeout        │    │ + create_       │    │ + format_table  │
│ - target_lines   │    │   departures_   │    │ + sort_by_time  │
│ - refresh        │    │   dataframe()   │    └─────────────────┘
│ - max_errors     │    │ + filter_target │
└─────────────────┘    │   _lines()      │
                       └─────────────────┘
                                │
                                ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Main App      │    │ PerformanceMonitor│    │   Pandas DF     │
├─────────────────┤    ├─────────────────┤    ├─────────────────┤
│ + main()         │    │ + log_api_call() │    │ - departures    │
│ + run_workflow() │    │ + log_memory()   │    │ - columns:      │
│ + handle_errors │    │ + log_cpu()      │    │   line_name     │
│ + memory_cleanup│    │ + profile_func()  │    │   direction     │
│ + auto_refresh   │    │ + get_summary()  │    │   platform     │
└─────────────────┘    └─────────────────┘    │   delay        │
                                │              │   when         │
                                ▼              │   status_text  │
                       ┌─────────────────┐    └─────────────────┘
                       │   Raspberry Pi   │
                       │   Deployment     │
                       ├─────────────────┤
                       │ + systemd       │
                       │ + health_check  │
                       │ + auto_start    │
                       │ + monitoring    │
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
  - `make_api_call(url)` - Generic API calling with error handling
  - `validate_api_data(data)` - Basic data validation
  - `handle_api_errors()` - Decorator for error handling (planned)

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

- ✅ ErrorHandler - Complete with max_errors handling
- ✅ ApiClient - Complete and optimized
- ✅ Helpers - Complete with make_api_call and validation
- ✅ Config - Complete with all settings
- ✅ DataProcessor - Complete with DataFrame operations
- ✅ DisplayDepartures - Complete with optimized formatting
- ✅ Main App - Complete with auto-refresh and error handling
- ✅ PerformanceMonitor - Complete with comprehensive monitoring
- ✅ Raspberry Pi Deployment - Complete with systemd and monitoring
- ✅ Documentation - Complete with comprehensive docs

## Performance Characteristics

### Big O Complexity Analysis
- **search_station()**: O(n) - linear search through stations
- **fetch_train_data()**: O(1) - single API call
- **flatten_departures()**: O(n×m) - **Critical path** (n=departures, m=remarks)
- **filter_target_lines()**: O(n) - pandas .isin() operation
- **display_departures()**: O(n log n) - due to sorting

### Memory Optimization
- **DataFrame copying eliminated** in display functions
- **Garbage collection** added to main loop
- **Memory monitoring** with automatic cleanup
- **Raspberry Pi optimized** for <20MB steady state

## Next Steps

1. ✅ Complete performance analysis and optimization
2. ✅ Prepare Raspberry Pi deployment
3. ✅ Add comprehensive documentation
4. 🔄 Test optimized application with real data
5. ⏳ Deploy to Raspberry Pi hardware
6. ⏳ Begin Phase 3: LED matrix integration

---

*Created: Session 5 - Function Implementation & Data Processing*
*Last Updated: Session 6 - Performance Optimization & Documentation Complete*
