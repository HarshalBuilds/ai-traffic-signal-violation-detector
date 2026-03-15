# Project Installation Commands

This document contains all the commands needed to set up and run the AI-Based Traffic Signal Rule Detector System on any device.

---

## Table of Contents
1. [Fresh Installation (New Device)](#fresh-installation-new-device)
2. [Partial Installation (Some Dependencies Already Installed)](#partial-installation-some-dependencies-already-installed)
3. [Verify Installation](#verify-installation)
4. [Running the Application](#running-the-application)
5. [Troubleshooting](#troubleshooting)
6. [Complete Setup Scripts](#complete-setup-scripts)

---

## Fresh Installation (New Device)

### Step 1: Check Python Installation

First, verify that Python is installed on your system:

```bash
# Check Python version
python --version

# Or alternatively
python3 --version
```

If Python is not installed, download and install it from: https://www.python.org/downloads/
- **Recommended**: Python 3.10 or higher
- **Minimum**: Python 3.8

### Step 2: Download the Project

Clone or download the project folder to your computer.

### Step 3: Navigate to Project Directory

```bash
# Open terminal/command prompt and navigate to project folder
cd path/to/sarthakpproject
```

### Step 4: Install Dependencies

#### Option A: Using requirements.txt (Recommended)

```bash
# Install all dependencies at once
pip install -r requirements.txt
```

#### Option B: Manual Installation

If you prefer to install packages one by one:

```bash
# Install Flask web framework
pip install flask>=2.3.0

# Install Flask CORS extension
pip install flask-cors>=4.0.0

# Install OpenCV for computer vision
pip install opencv-python>=4.8.0

# Install Ultralytics for YOLO AI model
pip install ultralytics>=8.0.0

# Install NumPy for numerical computing
pip install numpy>=1.24.0
```

### Step 5: Download YOLO Model

The YOLOv8 model will be automatically downloaded the first time you run the server. If you want to download it manually:

```bash
python -c "from ultralytics import YOLO; model = YOLO('yolov8n.pt')"
```

---

## Partial Installation (Some Dependencies Already Installed)

If you already have some dependencies installed and want to check what's missing:

### Step 1: Check Currently Installed Packages

```bash
# List all installed packages
pip list
```

### Step 2: Check Required Packages

Compare your installed packages with the requirements:

| Package | Required Version | Check Command |
|---------|-----------------|---------------|
| flask | >= 2.3.0 | `pip show flask` |
| flask-cors | >= 4.0.0 | `pip show flask-cors` |
| opencv-python | >= 4.8.0 | `pip show opencv-python` |
| ultralytics | >= 8.0.0 | `pip show ultralytics` |
| numpy | >= 1.24.0 | `pip show numpy` |

### Step 3: Install Only Missing Packages

#### If Flask is missing:
```bash
pip install flask>=2.3.0
```

#### If Flask-CORS is missing:
```bash
pip install flask-cors>=4.0.0
```

#### If OpenCV is missing:
```bash
pip install opencv-python>=4.8.0
```

#### If Ultralytics is missing:
```bash
pip install ultralytics>=8.0.0
```

#### If NumPy is missing:
```bash
pip install numpy>=1.24.0
```

### Step 4: Upgrade Outdated Packages

If packages are outdated:

```bash
# Upgrade all packages at once
pip install --upgrade -r requirements.txt

# Or upgrade specific package
pip install --upgrade flask
pip install --upgrade opencv-python
pip install --upgrade ultralytics
```

### Step 5: Verify Package Versions

```bash
# Check Flask
python -c "import flask; print('Flask version:', flask.__version__)"

# Check OpenCV
python -c "import cv2; print('OpenCV version:', cv2.__version__)"

# Check Ultralytics
python -c "import ultralytics; print('Ultralytics version:', ultralytics.__version__)"

# Check NumPy
python -c "import numpy; print('NumPy version:', numpy.__version__)"
```

---

## Verify Installation

### Complete Verification

Run this command to verify all dependencies are correctly installed:

```bash
python -c "
import flask
import cv2
import ultralytics
import numpy
print('✓ Flask:', flask.__version__)
print('✓ OpenCV:', cv2.__version__)
print('✓ Ultralytics:', ultralytics.__version__)
print('✓ NumPy:', numpy.__version__)
print('')
print('All dependencies installed successfully!')
"
```

### Check YOLO Model

```bash
# Verify YOLO model file exists
dir yolov8n.pt

# Or check in ai-detection folder
dir ai-detection\yolov8n.pt
```

---

## Running the Application

### Method 1: Standard Launch

```bash
# Navigate to project directory
cd path/to/sarthakpproject

# Navigate to ai-detection folder
cd ai-detection

# Start the Flask server
python server.py
```

Expected output:
```
Loading YOLOv8 model...
Model loaded successfully!
Initializing camera...
Camera opened successfully on index 0
 * Serving Flask app 'server.py'
 * Running on http://0.0.0.0:5000
```

### Method 2: Open Web Browser

After starting the server, open your web browser and go to:
```
http://127.0.0.1:5000
```

### Method 3: Standalone Detection (Without Web Interface)

```bash
# Navigate to project directory
cd path/to/sarthakpproject

# Run standalone detection
python vehicle_detection.py
```

---

## Troubleshooting

### Issue: "python is not recognized as an internal or external command"

**Solution:**
- Windows: Add Python to system PATH, or use full path like `C:\Python310\python.exe`
- Mac/Linux: Use `python3` instead of `python`

### Issue: "ModuleNotFoundError: No module named 'flask'"

**Solution:**
```bash
pip install flask
```

### Issue: "ImportError: libGL.so.1: cannot open shared object file"

**Solution (Linux):**
```bash
sudo apt-get install libgl1-mesa-glx
```

### Issue: "ImportError: DLL load failed" (Windows)

**Solution:**
```bash
pip uninstall opencv-python
pip install opencv-python-headless
```

### Issue: Camera not available

**Solution:**
1. Make sure webcam is connected
2. Close other apps using the webcam
3. Check camera index in server.py (try changing 0 to 1 or 2)

### Issue: Permission denied when installing

**Solution (Linux/Mac):**
```bash
sudo pip install -r requirements.txt
```

**Or use virtual environment:**
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

### Issue: Port 5000 already in use

**Solution:**
- Find and stop the process using port 5000
- Or change the port in server.py (line ~285): `app.run(host='0.0.0.0', port=5001, debug=True)`

---

## Complete Setup Scripts

### Windows Batch Script (setup.bat)

Save this as `setup.bat` in the project folder:

```batch
@echo off
echo ========================================
echo AI Traffic Signal Detection - Setup
echo ========================================
echo.

cd /d "%~dp0"

echo [Step 1] Checking Python...
python --version
if errorlevel 1 (
    echo ERROR: Python is not installed!
    echo Please install Python 3.8 or higher from https://www.python.org/
    pause
    exit /b 1
)

echo.
echo [Step 2] Installing dependencies...
pip install -r requirements.txt

echo.
echo [Step 3] Verifying installation...
python -c "import flask, cv2, ultralytics, numpy; print('All packages OK!')"

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo To run the application:
echo   1. cd ai-detection
echo   2. python server.py
echo.
echo Then open http://127.0.0.1:5000 in your browser
echo.

pause
```

### Linux/Mac Shell Script (setup.sh)

Save this as `setup.sh` and run with `bash setup.sh`:

```bash
#!/bin/bash

echo "========================================"
echo "AI Traffic Signal Detection - Setup"
echo "========================================"
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python is not installed!"
    echo "Please install Python 3.8 or higher"
    exit 1
fi

echo "[Step 1] Python version:"
python3 --version

echo ""
echo "[Step 2] Installing dependencies..."
pip3 install -r requirements.txt

echo ""
echo "[Step 3] Verifying installation..."
python3 -c "import flask, cv2, ultralytics, numpy; print('All packages OK!')"

echo ""
echo "========================================"
echo "Setup Complete!"
echo "========================================"
echo ""
echo "To run the application:"
echo "  1. cd ai-detection"
echo "  2. python3 server.py"
echo ""
echo "Then open http://127.0.0.1:5000 in your browser"
echo ""
```

### Quick Run Script (run.bat / run.sh)

**Windows (run.bat):**
```batch
@echo off
cd /d "%~dp0"
cd ai-detection
python server.py
pause
```

**Linux/Mac (run.sh):**
```bash
#!/bin/bash
cd "$(dirname "$0")/ai-detection"
python3 server.py
```

---

## Package Versions Summary

| Package | Minimum Version | Purpose |
|---------|-----------------|---------|
| flask | >= 2.3.0 | Web framework |
| flask-cors | >= 4.0.0 | Cross-origin requests |
| opencv-python | >= 4.8.0 | Computer vision |
| ultralytics | >= 8.0.0 | YOLO AI model |
| numpy | >= 1.24.0 | Numerical operations |

---

## System Requirements

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| OS | Windows 10, macOS 10.15, Ubuntu 18.04 | Windows 11, macOS 12+, Ubuntu 22.04 |
| Python | 3.8+ | 3.10+ |
| RAM | 4 GB | 8 GB+ |
| Storage | 2 GB free | 5 GB free |
| Webcam | Optional | Required for detection |

---

*Generated for AI-Based Traffic Signal Rule Detector System*
