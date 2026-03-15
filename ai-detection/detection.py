# ================================
# AI Traffic Signal Violation Detection
# ================================

import cv2
from ultralytics import YOLO

# -------------------------------
# Load AI vehicle detection model
# -------------------------------
model = YOLO("yolov8n.pt")

# -------------------------------
# Start webcam
# -------------------------------
cap = cv2.VideoCapture(0)

# -------------------------------
# Zebra crossing area
# -------------------------------
zebra_y1 = 300
zebra_y2 = 400

print("Starting Vehicle Detection...")

# -------------------------------
# Detection loop
# -------------------------------
while True:

    ret, frame = cap.read()

    if not ret:
        break

    # --------------------------------
    # Draw zebra crossing detection box
    # --------------------------------
    cv2.rectangle(frame, (0, zebra_y1), (640, zebra_y2), (255,0,0), 2)
    cv2.putText(frame, "Zebra Crossing Zone", (10, zebra_y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255,0,0), 2)

    # --------------------------------
    # Run AI model
    # --------------------------------
    results = model(frame)

    for r in results:
        for box in r.boxes:

            cls = int(box.cls[0])
            label = model.names[cls]

            # Detect only vehicles
            if label in ["car", "motorcycle", "bus", "truck"]:

                x1, y1, x2, y2 = map(int, box.xyxy[0])

                # Draw vehicle bounding box
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0,255,0), 2)

                cv2.putText(frame, label, (x1, y1-10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,0), 2)

                # --------------------------------
                # Check zebra crossing violation
                # --------------------------------
                if y2 > zebra_y1 and y1 < zebra_y2:

                    cv2.putText(frame, "VIOLATION!", (x1, y1-30),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,0,255), 2)

                    # Capture vehicle image
                    vehicle_img = frame[y1:y2, x1:x2]

                    filename = "violation_vehicle.jpg"
                    cv2.imwrite(filename, vehicle_img)

                    print("Violation detected. Image saved.")

    # --------------------------------
    # Show video
    # --------------------------------
    cv2.imshow("Traffic Signal Detection", frame)

    # Press ESC to exit
    if cv2.waitKey(1) == 27:
        break


# -------------------------------
# Close camera
# -------------------------------
cap.release()
cv2.destroyAllWindows()