# Test Error Handler Class
import sys
import os
#Add project root to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))



from src.error_handler import ErrorHandler

def test_error_messages():
    """Test error message printing"""
    handler = ErrorHandler()
    
    # Test different error types
    handler.print_error('connection')
    handler.print_error('timeout')
    handler.print_error('invalid_station')

if __name__ == "__main__":
    test_error_messages()