# train departure live display
import sys
import os

# Add project root to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from tests.src.test_api import test_connection
from dotenv import load_dotenv

load_dotenv()


def main():
    """Main application entry point"""

    print("Train Departure Display System")
    print("=" * 40)

    # Health check before main functionality
    if test_connection():
        print("✅ API connection successful!")
        print("�� Proceeding with train departure data...")
        # Here you'll add your main train data functionality later
        print("📊 Train data functionality coming soon...")
    else:
        print("❌ API connection failed!")
        print("🚫 Cannot proceed with train data")
        print("�� Please check your internet connection and try again")


if __name__ == "__main__":
    main()
