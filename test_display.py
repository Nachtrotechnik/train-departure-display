#!/usr/bin/env python3
"""
Test script for display_departures function
"""
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '.'))

import pandas as pd
from src.display_departures import display_departures

# Create sample data
sample_data = {
    'line_name': ['S41', 'U7', 'S42'],
    'direction': ['Ringbahn S41 ⟳', 'Rudow', 'Ringbahn S42 ⟲'],
    'when': ['2025-09-28T18:32:00+02:00', '2025-09-28T18:34:00+02:00', '2025-09-28T18:38:00+02:00'],
    'delay': [240, 0, 60]
}

df = pd.DataFrame(sample_data)
print('✅ Sample data created!')
print('Testing display_departures function...')
display_departures(df)
