import subprocess
import sys
import os

print("Local Skilled Services Platform")
print("=" * 40)

# Install dependencies
print("Installing dependencies...")
try:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
    print("Dependencies installed successfully!")
except Exception as e:
    print(f"Error installing dependencies: {e}")

# Start the application
print("\nStarting the application...")
print("Open your browser and go to: http://localhost:5000")
print("Admin credentials: admin / admin123")

try:
    subprocess.call([sys.executable, "app.py"])
except KeyboardInterrupt:
    print("\nApplication stopped.")
except Exception as e:
    print(f"Error starting application: {e}")

input("Press Enter to exit...")
