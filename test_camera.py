import cv2
import sys

def test_camera():
    """Test camera access and basic functionality"""
    print("Testing camera access...")

    # Try to initialize camera
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("❌ Error: Could not open camera")
        print("Make sure your camera is connected and not being used by another application")
        return False

    print("✅ Camera opened successfully")

    # Test frame capture
    ret, frame = cap.read()

    if not ret:
        print("❌ Error: Could not capture frame from camera")
        cap.release()
        return False

    print("✅ Frame captured successfully")
    print(f"Frame dimensions: {frame.shape[1]}x{frame.shape[0]}")

    # Test a few more frames
    for i in range(5):
        ret, frame = cap.read()
        if not ret:
            print(f"❌ Error: Failed to capture frame {i+1}")
            cap.release()
            return False
        print(f"✅ Frame {i+1} captured")

    # Clean up
    cap.release()
    print("✅ Camera test completed successfully")
    print("\nYour camera is working properly and ready for detection!")
    return True

if __name__ == "__main__":
    success = test_camera()
    sys.exit(0 if success else 1)
