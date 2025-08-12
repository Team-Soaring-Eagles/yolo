import cv2
from ultralytics import YOLO
import sys

def main():
    # Load a pretrained YOLO model
    print("Loading YOLO model...")
    model = YOLO("yolov10n.pt")

    # Initialize camera
    print("Initializing camera...")
    cap = cv2.VideoCapture(0)  # 0 for default camera, change if needed

    if not cap.isOpened():
        print("Error: Could not open camera")
        sys.exit(1)

    # Set camera properties for better performance
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    cap.set(cv2.CAP_PROP_FPS, 30)

    print("Starting real-time detection. Press 'q' to quit...")

    try:
        while True:
            # Capture frame from camera
            ret, frame = cap.read()

            if not ret:
                print("Error: Could not read frame from camera")
                break

            # Run YOLO detection on the frame
            results = model(frame, verbose=False)

            # Draw the results on the frame
            annotated_frame = results[0].plot()

            # Display the frame with detections
            cv2.imshow('YOLO Real-time Detection', annotated_frame)

            # Break the loop if 'q' is pressed
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

    except KeyboardInterrupt:
        print("\nInterrupted by user")

    finally:
        # Clean up
        cap.release()
        cv2.destroyAllWindows()
        print("Camera released and windows closed")

if __name__ == "__main__":
    main()
