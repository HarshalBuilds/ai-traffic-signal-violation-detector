# AI-Based Traffic Signal Rule Detector System

Ensuring Pedestrian Safety Through Intelligent Traffic Monitoring

---

## 📋 Project Overview

This is an AI-powered traffic signal violation detection system that monitors zebra crossings and detects vehicles that stop on pedestrian crossings during red signals. The system uses computer vision and deep learning to identify traffic violations in real-time.

### Purpose
The system aims to enhance pedestrian safety by automatically detecting and recording traffic violations at zebra crossings, providing law enforcement with automated evidence capture.

### Developers
- **Ajinkya Bawaskar**
- **Sarthak Phoke**
- **Sanskruti Katole**

### Department
AI & ML, CSMSS

---

## 🛠️ Technology Stack

### Backend
| Technology | Purpose | Version |
|------------|---------|---------|
| **Flask** | Web framework for REST API | >= 2.3.0 |
| **Flask-CORS** | Cross-origin resource sharing | >= 4.0.0 |
| **OpenCV** | Computer vision & image processing | >= 4.8.0 |
| **Ultralytics** | YOLO AI model integration | >= 8.0.0 |
| **NumPy** | Numerical computing | >= 1.24.0 |

### Frontend
| Technology | Purpose |
|------------|---------|
| **HTML5** | Page structure |
| **CSS3** | Styling & responsive design |
| **JavaScript** | Client-side logic & API communication |

### AI/ML
| Component | Description |
|-----------|-------------|
| **YOLOv8 Nano** | Object detection model (yolov8n.pt) |
| **COCO Dataset** | Pre-trained model trained on 80 object classes |

---

## 📁 Project Structure

```
sarthakpproject/
├── index.html              # Main web interface
├── script.js               # Frontend JavaScript logic
├── style.css               # UI styling
├── requirements.txt        # Python dependencies
├── violations.json         # Violation records storage
├── vehicle_detection.py   # Standalone detection script
├── yolov8n.pt             # YOLO model weights
├── launch.json            # VS Code debug configuration
│
├── ai-detection/
│   ├── server.py          # Flask backend server
│   ├── detection.py       # Core detection algorithm
│   ├── yolov8n.pt         # Copy of YOLO model
│   ├── violations.json    # Violation records
│   └── static/
│       └── violations/    # Captured violation images
│
└── static/                 # Static files directory
    └── violations/        # Additional violation storage
```

---

## ⚙️ Configuration & Specification

### Camera Configuration
- **Default Camera Index**: 0 (primary webcam)
- **Supported Indices**: 0, 1, 2 (tries multiple indices)
- **Resolution**: Native webcam resolution (typically 640x480 or higher)
- **Frame Rate**: Dependent on webcam capabilities

### Detection Zones
| Parameter | Value | Description |
|-----------|-------|-------------|
| `zebra_y1` | 300 | Top Y coordinate of zebra crossing zone |
| `zebra_y2` | 400 | Bottom Y coordinate of zebra crossing zone |

### Vehicle Detection Classes
The system detects the following vehicle types:
- **Car** (class ID: 2)
- **Motorcycle** (class ID: 3)
- **Bus** (class ID: 5)
- **Truck** (class ID: 7)

### Violation Criteria
A violation is recorded when:
1. A vehicle (car/motorcycle/bus/truck) is detected
2. The vehicle's bounding box overlaps with the zebra crossing zone
3. The vehicle's bottom Y (`y2`) > `zebra_y1` AND top Y (`y1`) < `zebra_y2`

---

## 🔄 System Workflow

### 1. Server Startup
```
server.py execution
    ↓
Load YOLOv8 model (yolov8n.pt)
    ↓
Initialize camera (try indices 0, 1, 2)
    ↓
Start Flask web server on port 5000
    ↓
Serve frontend (index.html)
```

### 2. Frontend Initialization
```
index.html loads
    ↓
script.js initializes
    ↓
Fetch violations from /api/violations
    ↓
Start camera status polling (every 10 seconds)
    ↓
Start violation list refresh (every 5 seconds)
```

### 3. Live Camera Feed Flow
```
Browser requests /video endpoint
    ↓
Flask generates MJPEG stream
    ↓
For each frame:
    a. Capture frame from webcam
    b. Draw zebra crossing zone (blue rectangle)
    c. Run YOLO detection
    d. For each detected vehicle:
        - Draw bounding box (green)
        - Check if in zebra zone
        - If violation: save image + record
    e. Add timestamp overlay
    f. Encode as JPEG and stream
```

### 4. Violation Detection Flow
```
Vehicle detected in zebra zone
    ↓
Generate unique violation ID (8 chars UUID)
    ↓
Crop vehicle image from frame
    ↓
Save image to static/violations/
    ↓
Create violation record:
    {
        id: "abc12345",
        timestamp: "2024-01-15 14:30:25",
        vehicle_type: "car",
        image: "/static/violations/violation_abc12345.jpg",
        number_plate: "Pending Detection"
    }
    ↓
Append to violations.json
    ↓
Frontend auto-updates violation list
```

---

## 🔌 Backend API Endpoints

### Video Stream
| Endpoint | Method | Description |
|----------|--------|-------------|
| `/video` | GET | MJPEG video stream with AI detection overlay |

### Violation Management
| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/violations` | GET | Get all violation records |
| `/api/violations` | POST | Manually add a violation |
| `/api/violations/<id>` | DELETE | Delete specific violation |
| `/api/violations/clear` | POST | Clear all violations |

### Statistics
| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/stats` | GET | Get violation statistics by vehicle type |
| `/api/camera-status` | GET | Get camera availability status |

### Static Files
| Endpoint | Description |
|----------|-------------|
| `/` | Serve main HTML page |
| `/static/violations/<filename>` | Serve violation images |

---

## 🎯 Key Functions

### server.py - Main Functions

| Function | Purpose |
|----------|---------|
| `init_camera()` | Initialize webcam, tries indices 0-2 |
| `create_test_frame()` | Generate placeholder frame when no camera |
| `generate_frames()` | Main video streaming generator with AI detection |
| `save_violation()` | Save violation image and record to JSON |
| `load_violations()` | Read violations from JSON file |
| `save_violations()` | Write violations to JSON file |
| `add_cors_headers()` | Add CORS headers to API responses |

### Frontend Functions

| Function | Purpose |
|----------|---------|
| `fetchViolations()` | Fetch violations from API |
| `updateViolationList()` | Update UI with latest violations |
| `checkCameraStatus()` | Monitor camera connection status |
| `clearViolations()` | Clear all violation records |
| `exportData()` | Export violations as JSON file |
| `refreshViolations()` | Manual refresh of violation list |

---

## 🚀 How to Run the Project

### Prerequisites
1. **Python 3.8 or higher**
2. **Webcam** (built-in or external)
3. **Modern web browser** (Chrome, Firefox, Edge)

### Installation Steps

#### 1. Navigate to Project Directory
```bash
cd sarthakpproject
```

#### 2. Install Python Dependencies
```bash
pip install -r requirements.txt
```

#### 3. Start the Flask Server
```bash
cd ai-detection
python server.py
```

#### 4. Access the Web Interface
Open your browser and navigate to:
```
http://127.0.0.1:5000
```

### Alternative: Standalone Detection Script
For testing without the web interface:
```bash
python vehicle_detection.py
```
This opens a window showing live detection with OpenCV.

---

## 📖 User Interface Guide

### Status Cards
| Card | Description |
|------|-------------|
| **Status** | System running status (Active/Inactive) |
| **Today** | Number of violations detected today |
| **Camera** | Live camera feed status (Live/Offline) |

### Controls
| Button | Function |
|--------|----------|
| **Start Detection** | Activates AI detection mode |
| **Refresh Records** | Manually refresh violation list |
| **Clear Records** | Delete all stored violations |
| **About System** | Show system information |
| **Export Data** | Download violations as JSON |

### Camera View
- **Live Feed**: Real-time camera with AI detection overlay
- **Zebra Zone**: Blue rectangle showing detection area
- **Vehicle Labels**: Green bounding boxes with vehicle type
- **Violation Alerts**: Red "VIOLATION!" text when detected

---

## 🔧 Troubleshooting

### Camera Not Available
- **Check**: Ensure webcam is connected and not in use by another app
- **Fix**: Try different camera index in server.py (line ~54)
- **Status**: Camera status shows "No Camera" or "Offline"

### Black Screen on Camera Feed
- **Cause**: No camera detected or camera access denied
- **Solution**: 
  1. Check webcam is working in other apps
  2. Restart the Flask server
  3. Check console for error messages

### Violations Not Saving
- **Check**: Ensure static/violations/ directory exists and is writable
- **Check**: violations.json file permissions

### CORS Errors
- **Check**: Ensure Flask-CORS is installed
- **Fix**: Server adds CORS headers automatically

---

## 📝 Credits & Acknowledgments

### Model Credits
- **YOLOv8** by Ultralytics (https://ultralytics.com)
- Pre-trained on COCO dataset

### Libraries Used
- Flask - Micro web framework
- OpenCV - Computer vision library
- Ultralytics - YOLO implementation
- NumPy - Numerical computing

---

## 📅 Work Done

### Original Project Development
This project was originally developed by:
- **Ajinkya Bawaskar**
- **Sarthak Phoke** 
- **Sanskruti Katole**

From the **AI & ML Department, CSMSS**

### Modifications Made
The following improvements were made to fix the live camera view black screen issue:

1. **Enhanced Camera Detection** (`ai-detection/server.py`):
   - Improved camera initialization with detailed logging
   - Added automatic camera reconnection logic
   - Added test frame display when no camera is connected

2. **New Camera Status API** (`/api/camera-status`):
   - Added endpoint to check camera availability
   - Returns camera index and connection status

3. **Improved Frontend Error Handling** (`script.js`):
   - Added camera overlay for better error messages
   - Improved camera status checking with API polling
   - Shows specific error messages when camera unavailable

4. **UI Enhancements**:
   - Added camera overlay element in HTML
   - Added CSS styles for overlay messages

### File Modifications Summary
| File | Changes |
|------|---------|
| `ai-detection/server.py` | Camera detection, test frame, status API |
| `script.js` | Status checking, error handling, overlay control |
| `index.html` | Camera overlay element |
| `style.css` | Overlay styling |

---

## 📄 License

This project is developed for educational purposes.

---

*Version: 1.0.0*  
*Last Updated: 2024*
