# Raspberry Pi Deployment Guide

## Hardware Requirements

### Minimum Requirements
- **Raspberry Pi 3B+** or newer (recommended: Pi 4B with 4GB+ RAM)
- **MicroSD Card:** 32GB+ Class 10 (or USB stick alternative)
- **Power Supply:** 5V/3A USB-C (Pi 4) or Micro-USB (Pi 3)
- **WiFi Connection:** Built-in WiFi or USB adapter
- **LED Matrix Display:** 128x64 pixels (optional for Phase 4)

### Recommended Setup
- **Raspberry Pi 4B 4GB** - Best performance/price ratio
- **SanDisk Ultra 64GB MicroSD** - Reliable storage
- **Official Raspberry Pi Power Supply** - Stable power delivery
- **Heat Sinks + Fan** - Prevent thermal throttling
- **Case with GPIO Access** - For LED matrix connection

## Software Setup

### 1. Install Raspberry Pi OS
```bash
# Download Raspberry Pi Imager
# Flash Raspberry Pi OS Lite (64-bit) to SD card
# Enable SSH and WiFi during setup
```

### 2. System Optimization for Train Display
```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Python 3.11+ and pip
sudo apt install python3.11 python3.11-pip python3.11-venv -y

# Install system dependencies
sudo apt install git curl wget htop -y

# Configure for headless operation
sudo raspi-config
# - Enable SSH
# - Set GPU memory split to 16MB
# - Disable desktop environment
```

### 3. Python Environment Setup
```bash
# Create project directory
mkdir -p ~/train-display
cd ~/train-display

# Clone repository
git clone <your-repo-url> .

# Create virtual environment
python3.11 -m venv venv
source venv/bin/activate

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Environment Configuration
```bash
# Create .env file for Raspberry Pi
cat > .env << EOF
# Station Configuration
DEFAULT_STATION_NAME=S+U Neukölln (Berlin)
DEFAULT_STATION_ID=900078201

# Performance Settings for Raspberry Pi
API_TIMEOUT=45
REFRESH_INTERVAL=180
MAX_ERRORS=15

# Target Lines
TARGET_LINES=S41,S42,U7

# Raspberry Pi Specific
DISPLAY_MODE=terminal
MEMORY_LIMIT_MB=100
EOF
```

## Performance Optimizations

### 1. Memory Management
```python
# Add to main.py
import gc
import psutil

def monitor_memory():
    """Monitor memory usage for Raspberry Pi"""
    memory = psutil.virtual_memory()
    if memory.percent > 80:
        print(f"⚠️ High memory usage: {memory.percent}%")
        gc.collect()
```

### 2. Network Optimization
```python
# Add to helpers.py
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

def create_optimized_session():
    """Create optimized requests session for Raspberry Pi"""
    session = requests.Session()
    
    # Configure retry strategy
    retry_strategy = Retry(
        total=3,
        backoff_factor=1,
        status_forcelist=[429, 500, 502, 503, 504],
    )
    
    adapter = HTTPAdapter(max_retries=retry_strategy)
    session.mount("http://", adapter)
    session.mount("https://", adapter)
    
    return session
```

### 3. Power Management
```bash
# Configure power management
sudo nano /boot/config.txt

# Add these lines:
# Disable HDMI to save power
hdmi_blanking=1
hdmi_force_hotplug=0

# Reduce GPU memory
gpu_mem=16

# Enable power management
dtparam=audio=off
```

## Deployment Scripts

### 1. Auto-start Script
```bash
# Create systemd service
sudo nano /etc/systemd/system/train-display.service
```

```ini
[Unit]
Description=Train Departure Display
After=network.target

[Service]
Type=simple
User=pi
WorkingDirectory=/home/pi/train-display
Environment=PATH=/home/pi/train-display/venv/bin
ExecStart=/home/pi/train-display/venv/bin/python src/main.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

```bash
# Enable and start service
sudo systemctl daemon-reload
sudo systemctl enable train-display
sudo systemctl start train-display
```

### 2. Health Check Script
```bash
# Create health check script
cat > health_check.sh << 'EOF'
#!/bin/bash

# Check if service is running
if ! systemctl is-active --quiet train-display; then
    echo "Service not running, restarting..."
    sudo systemctl restart train-display
fi

# Check memory usage
MEMORY_USAGE=$(free | grep Mem | awk '{printf "%.0f", $3/$2 * 100.0}')
if [ $MEMORY_USAGE -gt 85 ]; then
    echo "High memory usage: ${MEMORY_USAGE}%"
    sudo systemctl restart train-display
fi

# Check disk space
DISK_USAGE=$(df / | tail -1 | awk '{print $5}' | sed 's/%//')
if [ $DISK_USAGE -gt 90 ]; then
    echo "High disk usage: ${DISK_USAGE}%"
fi
EOF

chmod +x health_check.sh

# Add to crontab for automatic health checks
(crontab -l 2>/dev/null; echo "*/5 * * * * /home/pi/train-display/health_check.sh") | crontab -
```

## LED Matrix Integration (Future Phase)

### Hardware Setup
- **LED Matrix:** 128x64 RGB LED panel
- **HAT:** RGB Matrix HAT or GPIO breakout
- **Power:** 5V/10A power supply for LED matrix

### Software Integration
```python
# Add to requirements.txt for LED matrix
# rgbmatrix>=5.0.0
# Pillow>=9.0.0

# LED display module (future implementation)
class LEDDisplay:
    def __init__(self, width=128, height=64):
        self.width = width
        self.height = height
        # Initialize RGB matrix here
    
    def display_departures(self, dataframe):
        # Convert DataFrame to LED matrix format
        pass
```

## Monitoring and Logging

### 1. Log Configuration
```python
# Add to main.py
import logging
from datetime import datetime

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('/home/pi/train-display/logs/train-display.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)
```

### 2. Performance Monitoring
```python
# Add performance monitoring
def log_performance_metrics():
    """Log system performance metrics"""
    memory = psutil.virtual_memory()
    cpu = psutil.cpu_percent()
    
    logger.info(f"Memory: {memory.percent}%, CPU: {cpu}%")
```

## Troubleshooting

### Common Issues

1. **High Memory Usage**
   ```bash
   # Check memory usage
   free -h
   
   # Restart service
   sudo systemctl restart train-display
   ```

2. **Network Connectivity**
   ```bash
   # Test API connection
   curl -I https://v6.vbb.transport.rest/
   
   # Check WiFi status
   iwconfig
   ```

3. **Service Not Starting**
   ```bash
   # Check service status
   sudo systemctl status train-display
   
   # View logs
   journalctl -u train-display -f
   ```

### Performance Tuning

1. **Reduce Refresh Rate**
   ```bash
   # Edit .env file
   REFRESH_INTERVAL=300  # 5 minutes instead of 3
   ```

2. **Limit Target Lines**
   ```bash
   # Edit .env file
   TARGET_LINES=S41,S42  # Only essential lines
   ```

3. **Increase Timeout**
   ```bash
   # Edit .env file
   API_TIMEOUT=60  # Longer timeout for slow connections
   ```

## Security Considerations

### 1. SSH Security
```bash
# Disable password authentication
sudo nano /etc/ssh/sshd_config
# Set: PasswordAuthentication no

# Use SSH keys only
ssh-keygen -t ed25519 -C "your-email@example.com"
```

### 2. Firewall Configuration
```bash
# Enable UFW firewall
sudo ufw enable
sudo ufw allow ssh
sudo ufw allow out 443  # HTTPS for API calls
```

## Backup and Recovery

### 1. Configuration Backup
```bash
# Backup configuration
tar -czf train-display-backup-$(date +%Y%m%d).tar.gz \
    .env \
    src/ \
    requirements.txt \
    logs/
```

### 2. SD Card Backup
```bash
# Create full SD card backup
sudo dd if=/dev/mmcblk0 of=raspberry-pi-backup.img bs=4M
```

## Next Steps

1. **Phase 1:** Deploy basic terminal display
2. **Phase 2:** Add LED matrix support
3. **Phase 3:** Implement web interface
4. **Phase 4:** Add multiple station support
5. **Phase 5:** Mobile app integration

---

*This guide ensures your train departure display runs efficiently on Raspberry Pi hardware with proper monitoring and maintenance procedures.*
