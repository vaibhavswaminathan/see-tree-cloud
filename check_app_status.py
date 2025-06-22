#!/usr/bin/env python3
"""
Script to check if the Forest Tree 3D Visualizer app is running
"""

import requests
import time
import sys

def check_app_status():
    """Check if the app is running and accessible"""
    url = "http://localhost:8501"
    
    print("🔍 Checking Forest Tree 3D Visualizer status...")
    print(f"   URL: {url}")
    
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            print("✅ App is running and accessible!")
            print("🌐 Open your browser and go to: http://localhost:8501")
            return True
        else:
            print(f"❌ App returned status code: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to app. It may not be running.")
        print("💡 Try running: ./run_app.sh")
        return False
    except requests.exceptions.Timeout:
        print("❌ Connection timeout. App may be starting up.")
        return False
    except Exception as e:
        print(f"❌ Error checking app: {e}")
        return False

def main():
    """Main function"""
    print("🌳 Forest Tree 3D Visualizer - Status Check")
    print("=" * 50)
    
    # Try a few times in case app is starting up
    for attempt in range(3):
        if attempt > 0:
            print(f"\n🔄 Retry attempt {attempt + 1}/3...")
            time.sleep(2)
        
        if check_app_status():
            print("\n🎉 App is ready to use!")
            print("📱 Open http://localhost:8501 in your browser")
            sys.exit(0)
    
    print("\n❌ App is not accessible after multiple attempts.")
    print("🔧 Troubleshooting steps:")
    print("   1. Make sure conda environment is activated: conda activate forest-visualizer")
    print("   2. Try running: ./run_app.sh")
    print("   3. Check if port 8501 is available")
    print("   4. Look for any error messages in the terminal")
    sys.exit(1)

if __name__ == "__main__":
    main() 