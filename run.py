#!/usr/bin/env python3
"""
Quick Setup & Run Script
Installs dependencies and runs the application
"""

import sys
import subprocess
import os
import platform

def run_command(command, description):
    """Run a shell command with error handling"""
    print(f"\n▶ {description}...")
    try:
        result = subprocess.run(command, shell=True, capture_output=False)
        if result.returncode == 0:
            print(f"✓ {description} completed")
            return True
        else:
            print(f"✗ {description} failed")
            return False
    except Exception as e:
        print(f"✗ Error: {e}")
        return False

def main():
    """Main setup function"""
    print("="*60)
    print("PRICE SCRAPER & CURRENCY CONVERTER - SETUP")
    print("="*60)
    
    # Check Python version
    if sys.version_info < (3, 8):
        print(f"✗ Python 3.8+ required. You have {sys.version_info.major}.{sys.version_info.minor}")
        sys.exit(1)
    else:
        print(f"✓ Python version: {sys.version_info.major}.{sys.version_info.minor}")
    
    # Detect OS
    os_type = platform.system()
    print(f"✓ Operating System: {os_type}")
    
    # Check if virtual environment exists
    venv_path = ".venv" if os_type != "Windows" else ".venv"
    if not os.path.exists(venv_path):
        print("\n[1/3] Creating virtual environment...")
        if run_command(f"{sys.executable} -m venv .venv", "Virtual environment creation"):
            print("✓ Virtual environment created")
        else:
            print("⚠ Virtual environment creation failed (continuing)")
    else:
        print("✓ Virtual environment already exists")
    
    # Determine pip command
    if os_type == "Windows":
        pip_cmd = r".venv\Scripts\pip"
        python_cmd = r".venv\Scripts\python"
    else:
        pip_cmd = ".venv/bin/pip"
        python_cmd = ".venv/bin/python"
    
    # Install dependencies
    print("\n[2/3] Installing dependencies...")
    if run_command(f"{pip_cmd} install -r requirements.txt", "Dependency installation"):
        print("✓ Dependencies installed")
    else:
        print("✗ Dependency installation failed")
        sys.exit(1)
    
    # Run the application
    print("\n[3/3] Starting application...")
    print("="*60)
    
    try:
        if os_type == "Windows":
            subprocess.run(f"{python_cmd} main.py")
        else:
            subprocess.run([python_cmd, "main.py"])
    except KeyboardInterrupt:
        print("\n\nApplication terminated by user")
    except Exception as e:
        print(f"\nError running application: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
