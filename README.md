# 🚂 Train Departure Display System

A Python application to display live train departure information for home use, optimized for Raspberry Pi deployment.

## 📋 Project Overview

This project creates a display system that shows real-time train departure information, similar to what you see at train stations. Perfect for checking train schedules before leaving home, especially for Berlin's S-Bahn and U-Bahn lines.

## ✨ Features

- ✅ **Live Data**: Fetch real-time train departure data from VBB API
- ✅ **Smart Filtering**: Display only relevant lines (S41, S42, U7)
- ✅ **Auto-Refresh**: Updates every 2 minutes automatically
- ✅ **Error Handling**: Graceful fallback to last known data
- ✅ **Performance Monitoring**: Built-in performance tracking
- ✅ **Raspberry Pi Ready**: Optimized for low-power hardware
- ✅ **Clean Interface**: Terminal-based display with clear formatting

## 🏗️ Project Structure

```
train-departure-display/
├── README.md                           # This file
├── requirements.txt                    # Python dependencies
├── PERFORMANCE_ANALYSIS.md            # Big O analysis and optimization guide
├── RASPBERRY_PI_DEPLOYMENT.md         # Hardware setup and deployment guide
├── LEARNING_PROTOCOL.md               # Learning progress tracking
├── PROJECT_UML_DIAGRAM.md            # System architecture diagram
├── HARDWARE_SETUP.md                  # LED matrix hardware guide
├── .env                               # Environment configuration
├── src/                               # Source code
│   ├── __init__.py
│   ├── main.py                       # Main application entry point
│   ├── api_client.py                 # VBB API integration
│   ├── helpers.py                    # Utility functions
│   ├── data_processor.py             # Data transformation
│   ├── display_departures.py         # Display formatting
│   ├── error_handler.py              # Centralized error handling
│   ├── config.py                     # Configuration management
│   └── performance_monitor.py        # Performance monitoring
├── tests/                             # Test suite
│   └── src/
│       ├── test_connection.py
│       └── test_config.py
└── data/                              # Data storage (future)
```

## 🚀 Getting Started

### Prerequisites

- **Python 3.11+** (recommended for performance)
- **Internet connection** (for VBB API access)
- **Raspberry Pi 3B+** or newer (for hardware deployment)

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd train-departure-display
   ```

2. **Create virtual environment**
   ```bash
   python3.11 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your preferred settings
   ```

5. **Run the application**
   ```bash
   python src/main.py
   ```

## ⚙️ Configuration

### Environment Variables (.env)

```bash
# Station Configuration
DEFAULT_STATION_NAME=S+U Neukölln (Berlin)
DEFAULT_STATION_ID=900078201

# Performance Settings
API_TIMEOUT=30
REFRESH_INTERVAL=120
MAX_ERRORS=20

# Target Lines
TARGET_LINES=S41,S42,U7,S45,S46,S47

# Display Settings
DISPLAY_MODE=terminal
```

### Station Configuration

The system is pre-configured for **S+U Neukölln (Berlin)** but can be easily adapted:

1. **Find your station ID**: Use the VBB API or station search
2. **Update .env file**: Change `DEFAULT_STATION_ID` and `DEFAULT_STATION_NAME`
3. **Customize target lines**: Modify `TARGET_LINES` for your needs

## 📊 Performance Characteristics

### Big O Complexity Analysis

| Function | Time Complexity | Space Complexity | Notes |
|----------|----------------|------------------|-------|
| `search_station()` | O(n) | O(1) | n = number of stations |
| `fetch_train_data()` | O(1) | O(n) | n = number of departures |
| `flatten_departures()` | O(n×m) | O(n) | **Critical path** - most expensive |
| `filter_target_lines()` | O(n) | O(k) | k = filtered departures |
| `display_departures()` | O(n log n) | O(n) | Due to sorting |

### Memory Usage

- **Typical usage**: 50-100MB per iteration
- **Raspberry Pi optimized**: <20MB steady state
- **Memory cleanup**: Automatic garbage collection

### API Performance

- **Response time**: 1-3 seconds typical
- **Timeout**: 30 seconds (configurable)
- **Error handling**: Graceful fallback to cached data

## 🍓 Raspberry Pi Deployment

### Hardware Requirements

- **Raspberry Pi 4B 4GB** (recommended)
- **32GB+ MicroSD Card** (Class 10)
- **5V/3A Power Supply**
- **WiFi Connection**
- **LED Matrix Display** (optional, Phase 4)

### Quick Setup

1. **Flash Raspberry Pi OS Lite**
2. **Enable SSH and WiFi**
3. **Clone and install**:
   ```bash
   git clone <your-repo-url>
   cd train-departure-display
   python3.11 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

4. **Configure auto-start**:
   ```bash
   sudo systemctl enable train-display
   sudo systemctl start train-display
   ```

See [RASPBERRY_PI_DEPLOYMENT.md](RASPBERRY_PI_DEPLOYMENT.md) for detailed instructions.

## 🧪 Testing and Monitoring

### Performance Testing

```bash
# Run performance tests
python src/performance_monitor.py

# Monitor in real-time
python -c "from src.performance_monitor import print_performance_report; print_performance_report()"
```

### Health Monitoring

```bash
# Check service status
sudo systemctl status train-display

# View logs
journalctl -u train-display -f

# Memory usage
free -h
```

## 🔧 Development

### Code Quality

- **PEP 8 compliant** Python code
- **Type hints** for better IDE support
- **Comprehensive docstrings** for all functions
- **Error handling** with centralized ErrorHandler
- **Performance monitoring** built-in

### Testing

```bash
# Run all tests
pytest tests/

# Run specific test
pytest tests/src/test_connection.py -v

# Run with coverage
pytest --cov=src tests/
```

### Performance Profiling

```bash
# Profile memory usage
python -m memory_profiler src/main.py

# Profile execution time
python -m cProfile src/main.py
```

## 📈 Optimization Opportunities

### Immediate Optimizations

1. **Remove DataFrame copying** in display functions
2. **Implement simple caching** for API responses
3. **Add memory cleanup** between iterations

### Medium-term Optimizations

1. **Use dictionaries** instead of DataFrames for small datasets
2. **Implement connection pooling** for API calls
3. **Add async/await** for non-blocking operations

### Long-term Optimizations

1. **Producer-consumer pattern** for data flow
2. **Background data fetching** with message queues
3. **Hardware-specific optimizations** for Raspberry Pi

## 🛠️ Troubleshooting

### Common Issues

1. **High Memory Usage**
   ```bash
   # Check memory
   free -h
   # Restart service
   sudo systemctl restart train-display
   ```

2. **API Connection Issues**
   ```bash
   # Test API
   curl -I https://v6.vbb.transport.rest/
   # Check logs
   journalctl -u train-display -f
   ```

3. **Performance Issues**
   ```bash
   # Run performance tests
   python src/performance_monitor.py
   # Check CPU usage
   htop
   ```

## 🎯 Future Enhancements

### Phase 1: Core System ✅
- [x] API integration
- [x] Data processing
- [x] Terminal display
- [x] Error handling

### Phase 2: Optimization ✅
- [x] Performance monitoring
- [x] Memory optimization
- [x] Raspberry Pi preparation

### Phase 3: Hardware Integration (Next)
- [ ] LED matrix display
- [ ] GPIO integration
- [ ] Hardware-specific optimizations

### Phase 4: Advanced Features
- [ ] Web interface
- [ ] Mobile app
- [ ] Multiple station support
- [ ] Historical data

### Phase 5: Production Deployment
- [ ] Docker containerization
- [ ] Database integration
- [ ] Cloud deployment
- [ ] Monitoring dashboard

## 📚 Learning Objectives

This project teaches:

- **Python Fundamentals**: Functions, modules, classes, error handling
- **API Integration**: REST APIs, HTTP requests, JSON parsing
- **Data Processing**: Pandas DataFrames, data transformation
- **Performance Optimization**: Big O analysis, memory management
- **Hardware Integration**: Raspberry Pi, GPIO, LED matrices
- **Professional Development**: Project organization, testing, documentation

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 📞 Support

- **Documentation**: Check the various .md files in the repository
- **Issues**: Create an issue on GitHub
- **Performance**: Run `python src/performance_monitor.py` for diagnostics

---

**Built with ❤️ for Berlin's public transportation system**

*Last Updated: 2024 - Session 6: Performance Optimization & Documentation*
