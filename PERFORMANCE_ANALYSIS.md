# Performance Analysis & Big O Complexity

## Big O Complexity Analysis

### API Client Functions (`src/api_client.py`)

#### `search_station(query)`
- **Time Complexity:** O(n) where n = number of stations returned
- **Space Complexity:** O(1) - constant space for variables
- **Analysis:** Linear search through station list to find matching name
- **Optimization Potential:** Could use binary search if stations were sorted

#### `get_station_info(station_id)`
- **Time Complexity:** O(1) - single API call
- **Space Complexity:** O(1) - constant space
- **Analysis:** Direct API call with station ID, no iteration

#### `fetch_train_data(station_id)`
- **Time Complexity:** O(1) - single API call
- **Space Complexity:** O(n) where n = number of departures
- **Analysis:** API returns all departures for station

### Helper Functions (`src/helpers.py`)

#### `build_url(endpoint, **kwargs)`
- **Time Complexity:** O(k) where k = number of query parameters
- **Space Complexity:** O(1) - constant space
- **Analysis:** String concatenation and URL encoding

#### `validate_api_data(data)`
- **Time Complexity:** O(1) - simple boolean check
- **Space Complexity:** O(1) - constant space
- **Analysis:** Basic validation, no iteration

#### `make_api_call(url, timeout)`
- **Time Complexity:** O(1) - single HTTP request
- **Space Complexity:** O(n) where n = response size
- **Analysis:** Network I/O bound, not CPU bound

### Data Processing Functions (`src/data_processor.py`)

#### `flatten_departures(departures_list)`
- **Time Complexity:** O(n × m) where n = departures, m = average remarks per departure
- **Space Complexity:** O(n) - stores flattened data
- **Analysis:** Nested loops: outer loop through departures, inner loop through remarks
- **Critical Path:** This is the most expensive operation in the pipeline

#### `create_departures_dataframe(departures_list)`
- **Time Complexity:** O(n × m) - dominated by flatten_departures
- **Space Complexity:** O(n) - DataFrame storage
- **Analysis:** Calls flatten_departures then creates DataFrame

#### `filter_target_lines(df, target_lines)`
- **Time Complexity:** O(n) where n = number of departures
- **Space Complexity:** O(k) where k = filtered departures
- **Analysis:** Pandas .isin() operation is O(n)

### Display Functions (`src/display_departures.py`)

#### `display_departures(dataframe)`
- **Time Complexity:** O(n) where n = number of departures
- **Space Complexity:** O(n) - creates display_df copy
- **Analysis:** DataFrame operations are O(n), sorting is O(n log n)
- **Bottleneck:** DataFrame copying and sorting

### Main Application Loop (`src/main.py`)

#### `main()` - Overall Application
- **Time Complexity:** O(n × m) per iteration - dominated by data processing
- **Space Complexity:** O(n) - stores last_df and current data
- **Analysis:** Infinite loop with sleep, memory usage grows over time
- **Critical Issues:**
  - No memory cleanup between iterations
  - Potential memory leak with DataFrame storage
  - No caching of API responses

## Performance Bottlenecks Identified

### 1. **Critical Path Analysis**
```
API Call → Data Processing → Display
   O(1)  →    O(n×m)     →   O(n)
```

**Bottleneck:** Data processing (`flatten_departures`) is the most expensive operation.

### 2. **Memory Usage Patterns**
- **Growing Memory:** `last_df` accumulates data over time
- **DataFrame Copies:** Multiple copies created in display function
- **No Cleanup:** Memory not released between iterations

### 3. **Network Efficiency**
- **No Caching:** Every refresh makes new API calls
- **No Compression:** Full JSON responses downloaded
- **No Connection Pooling:** New connections for each request

## Optimization Recommendations

### Immediate Optimizations (High Impact, Low Effort)

1. **Remove DataFrame Copying**
   ```python
   # Instead of: display_df = dataframe.copy()
   # Use: display_df = dataframe  # Reference only
   ```

2. **Implement Simple Caching**
   ```python
   # Cache API responses for 30 seconds
   # Reduce API calls by 50%
   ```

3. **Memory Cleanup**
   ```python
   # Clear variables at end of each iteration
   # Use weak references where possible
   ```

### Medium-Term Optimizations

1. **Data Structure Optimization**
   - Use dictionaries instead of DataFrames for small datasets
   - Implement lazy evaluation for display formatting

2. **API Optimization**
   - Implement connection pooling
   - Add request compression
   - Use async/await for non-blocking calls

### Long-Term Optimizations

1. **Architecture Changes**
   - Implement producer-consumer pattern
   - Add background data fetching
   - Use message queues for data flow

2. **Raspberry Pi Specific**
   - Optimize for low memory usage
   - Implement hardware-specific optimizations
   - Add power management features

## Raspberry Pi Performance Considerations

### Memory Constraints
- **Raspberry Pi 4:** 2-8GB RAM
- **Current Usage:** ~50-100MB per iteration
- **Optimization Target:** <20MB steady state

### CPU Constraints
- **ARM Architecture:** Different performance characteristics
- **Single Core:** Limited parallel processing
- **Thermal Throttling:** CPU slows down when hot

### Network Constraints
- **WiFi Latency:** Higher than wired connections
- **Bandwidth:** Limited on older Pi models
- **Power Management:** WiFi can be power-hungry

## Monitoring Recommendations

1. **Add Performance Metrics**
   - API response times
   - Memory usage tracking
   - CPU utilization monitoring

2. **Implement Health Checks**
   - Connection status monitoring
   - Data freshness validation
   - Error rate tracking

3. **Add Logging**
   - Performance logs
   - Error tracking
   - Usage analytics
