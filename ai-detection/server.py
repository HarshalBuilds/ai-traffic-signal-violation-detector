from flask import Flask, Response, jsonify, request, send_from_directory
import os
import json
import uuid
from datetime import datetime
import cv2
import numpy as np
from ultralytics import YOLO

# Serve static files from parent directory
app = Flask(__name__, static_folder='static', static_url_path='/static')

# Create uploads directory for violation images
UPLOAD_FOLDER = 'static/violations'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Violations data file
VIOLATIONS_FILE = 'violations.json'

# Load existing violations
def load_violations():
    if os.path.exists(VIOLATIONS_FILE):
        with open(VIOLATIONS_FILE, 'r') as f:
            return json.load(f)
    return []

# Save violations to file
def save_violations(violations):
    with open(VIOLATIONS_FILE, 'w') as f:
        json.dump(violations, f, indent=4)

# Initialize violations file if not exists
if not os.path.exists(VIOLATIONS_FILE):
    save_violations([])

# CORS headers helper
def add_cors_headers(response):
    response.headers['Access-Control-Allow-Origin'] = '*'
    response.headers['Access-Control-Allow-Methods'] = 'GET, POST, DELETE, OPTIONS'
    response.headers['Access-Control-Allow-Headers'] = 'Content-Type'
    return response

# Handle OPTIONS requests
@app.route('/', methods=['OPTIONS'])
def options_root():
    return '', 204

print("Loading YOLOv8 model...")
model = YOLO("yolov8n.pt")
print("Model loaded successfully!")

# Global camera variable
camera = None
camera_index = 0  # Default camera index

# Try to open camera at startup
def init_camera():
    global camera, camera_index
    print("Initializing camera...")
    
    # Try camera indices 0, 1, 2 (commonly used for webcams)
    for index in range(3):
        try:
            print(f"Trying camera index {index}...")
            temp_cap = cv2.VideoCapture(index)
            if temp_cap.isOpened():
                # Test if we can read a frame
                ret, frame = temp_cap.read()
                if ret and frame is not None:
                    camera = temp_cap
                    camera_index = index
                    print(f"Camera opened successfully on index {index}")
                    return True
                temp_cap.release()
        except Exception as e:
            print(f"Error trying camera index {index}: {e}")
    
    print("Warning: No camera accessible - using test mode")
    return False

# Initialize camera on startup
camera_available = init_camera()

zebra_y1 = 300
zebra_y2 = 400


def create_test_frame():
    """Create a test frame when no camera is available"""
    frame = np.zeros((480, 640, 3), dtype=np.uint8)
    # Dark gray background
    frame[:] = (30, 30, 30)
    
    # Add instructional text
    cv2.putText(frame, "NO CAMERA DETECTED", (120, 180), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 100, 100), 2)
    cv2.putText(frame, "Please connect a webcam", (180, 220), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200, 200, 200), 1)
    cv2.putText(frame, "Or use a video file for testing", (170, 250), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200, 200, 200), 1)
    
    # Draw sample zebra crossing zone
    cv2.rectangle(frame, (0, zebra_y1), (frame.shape[1], zebra_y2), (255, 0, 0), 2)
    cv2.putText(frame, "Zebra Crossing Zone (Demo)", (10, zebra_y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 0), 2)
    
    return frame


def generate_frames():
    """Generate video frames with AI detection"""
    
    # Try to use the existing camera if available
    cap = None
    
    if camera is not None and camera.isOpened():
        cap = camera
        print("Using pre-initialized camera")
    else:
        # Try to initialize camera
        for index in range(3):
            try:
                temp_cap = cv2.VideoCapture(index)
                if temp_cap.isOpened():
                    ret, frame = temp_cap.read()
                    if ret and frame is not None:
                        cap = temp_cap
                        print(f"Opened camera on index {index}")
                        break
                    temp_cap.release()
            except Exception as e:
                print(f"Error opening camera {index}: {e}")
    
    if cap is None:
        # Return test frame if no camera
        print("No camera available - returning test frame")
        test_frame = create_test_frame()
        
        # Add timestamp
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cv2.putText(test_frame, f"Time: {timestamp}", (10, test_frame.shape[0] - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
        
        ret, buffer = cv2.imencode('.jpg', test_frame)
        frame = buffer.tobytes()
        
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')
        
        # Keep yielding the test frame
        while True:
            test_frame = create_test_frame()
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            cv2.putText(test_frame, f"Time: {timestamp}", (10, test_frame.shape[0] - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
            ret, buffer = cv2.imencode('.jpg', test_frame)
            frame = buffer.tobytes()
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')
        return

    print("Starting video stream...")
    
    while True:
        success, frame = cap.read()
        
        if not success or frame is None:
            print("Failed to read frame, attempting to reconnect...")
            # Try to reinitialize camera
            cap.release()
            for index in range(3):
                try:
                    cap = cv2.VideoCapture(index)
                    if cap.isOpened():
                        success, frame = cap.read()
                        if success and frame is not None:
                            print(f"Reconnected to camera index {index}")
                            break
                except Exception as e:
                    print(f"Error reconnecting: {e}")
            
            if not success or frame is None:
                # Send error frame
                error_frame = np.zeros((480, 640, 3), dtype=np.uint8)
                error_frame[:] = (50, 0, 0)  # Dark blue background
                cv2.putText(error_frame, "Camera Disconnected", (150, 220), 
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
                cv2.putText(error_frame, "Please check camera connection", (140, 260), 
                            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200, 200, 200), 1)
                
                ret, buffer = cv2.imencode('.jpg', error_frame)
                frame = buffer.tobytes()
                yield (b'--frame\r\n'
                       b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')
                continue

        # Draw zebra crossing zone
        cv2.rectangle(frame, (0, zebra_y1), (frame.shape[1], zebra_y2), (255, 0, 0), 2)
        cv2.putText(frame, "Zebra Crossing Zone", (10, zebra_y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 0), 2)

        # Run AI model
        try:
            results = model(frame)
        except Exception as e:
            print(f"Error running AI model: {e}")
            results = []

        violation_detected = False

        for r in results:
            for box in r.boxes:
                cls = int(box.cls[0])
                label = model.names[cls]

                # Detect only vehicles
                if label in ["car", "motorcycle", "bus", "truck"]:
                    x1, y1, x2, y2 = map(int, box.xyxy[0])

                    # Draw vehicle bounding box
                    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                    cv2.putText(frame, label, (x1, y1 - 10),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

                    # Check zebra crossing violation
                    if y2 > zebra_y1 and y1 < zebra_y2:
                        cv2.putText(frame, "VIOLATION!", (x1, y1 - 30),
                                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
                        violation_detected = True
                        
                        # Save violation
                        save_violation(frame, x1, y1, x2, y2, label)

        # Add timestamp overlay
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cv2.putText(frame, timestamp, (10, frame.shape[0] - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)

        ret, buffer = cv2.imencode('.jpg', frame)
        frame = buffer.tobytes()

        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')


def save_violation(frame, x1, y1, x2, y2, vehicle_type):
    """Save violation details and image"""
    try:
        # Generate unique ID
        violation_id = str(uuid.uuid4())[:8]
        
        # Crop vehicle image
        vehicle_img = frame[y1:y2, x1:x2]
        
        if vehicle_img.size > 0:
            # Save image
            filename = f"violation_{violation_id}.jpg"
            filepath = os.path.join(UPLOAD_FOLDER, filename)
            cv2.imwrite(filepath, vehicle_img)
            
            # Get current time
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            # Load existing violations
            violations = load_violations()
            
            # Add new violation
            violation_data = {
                "id": violation_id,
                "timestamp": timestamp,
                "vehicle_type": vehicle_type,
                "image": f"/static/violations/{filename}",
                "number_plate": "Pending Detection"
            }
            
            violations.append(violation_data)
            save_violations(violations)
            print(f"Violation saved: {violation_id}")
    except Exception as e:
        print(f"Error saving violation: {e}")


@app.route('/video')
def video():
    """Video streaming endpoint"""
    return Response(generate_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')


@app.route('/api/violations', methods=['GET', 'OPTIONS'])
def get_violations():
    """Get all violations"""
    violations = load_violations()
    # Return most recent first
    response = jsonify(list(reversed(violations)))
    return add_cors_headers(response)


@app.route('/api/violations', methods=['POST', 'OPTIONS'])
def add_violation():
    """Manually add a violation"""
    data = request.json
    violations = load_violations()
    
    violation_id = str(uuid.uuid4())[:8]
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    new_violation = {
        "id": violation_id,
        "timestamp": timestamp,
        "vehicle_type": data.get('vehicle_type', 'Unknown'),
        "image": data.get('image', ''),
        "number_plate": data.get('number_plate', 'Pending Detection')
    }
    
    violations.append(new_violation)
    save_violations(violations)
    
    response = jsonify({"success": True, "violation": new_violation})
    return add_cors_headers(response)


@app.route('/api/violations/<violation_id>', methods=['DELETE', 'OPTIONS'])
def delete_violation(violation_id):
    """Delete a violation"""
    violations = load_violations()
    violations = [v for v in violations if v['id'] != violation_id]
    save_violations(violations)
    response = jsonify({"success": True})
    return add_cors_headers(response)


@app.route('/api/violations/clear', methods=['POST', 'OPTIONS'])
def clear_violations():
    """Clear all violations"""
    save_violations([])
    response = jsonify({"success": True})
    return add_cors_headers(response)


@app.route('/api/stats', methods=['GET', 'OPTIONS'])
def get_stats():
    """Get violation statistics"""
    violations = load_violations()
    
    # Count by vehicle type
    vehicle_counts = {}
    for v in violations:
        vt = v.get('vehicle_type', 'Unknown')
        vehicle_counts[vt] = vehicle_counts.get(vt, 0) + 1
    
    response = jsonify({
        "total": len(violations),
        "by_vehicle_type": vehicle_counts
    })
    return add_cors_headers(response)


@app.route('/api/camera-status', methods=['GET', 'OPTIONS'])
def get_camera_status():
    """Get camera status"""
    global camera, camera_available
    
    status = {
        "available": camera_available,
        "camera_index": camera_index if camera_available else None,
        "is_opened": camera is not None and camera.isOpened() if camera else False
    }
    
    response = jsonify(status)
    return add_cors_headers(response)


@app.route('/')
def index():
    """Serve the main HTML page"""
    return send_from_directory('../', 'index.html')


@app.route('/<path:filename>')
def serve_static(filename):
    """Serve static files from parent directory"""
    return send_from_directory('../', filename)


if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)
