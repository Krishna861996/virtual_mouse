import cv2
import mediapipe as mp
import pyautogui

# Open webcam
capture = cv2.VideoCapture(0)

# Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

mp_draw = mp.solutions.drawing_utils

# Get screen size
screen_width, screen_height = pyautogui.size()

while True:
    success, frame = capture.read()

    if not success:
        break

    # Flip the frame horizontally
    frame = cv2.flip(frame, 1)

    # Convert to RGB
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Process hand landmarks
    output = hands.process(rgb_frame)

    frame_height, frame_width, _ = frame.shape

    if output.multi_hand_landmarks:

        for hand_landmarks in output.multi_hand_landmarks:

            # Draw hand landmarks
            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            # Index finger tip
            index_finger = hand_landmarks.landmark[8]

            x = int(index_finger.x * frame_width)
            y = int(index_finger.y * frame_height)

            # Map webcam coordinates to screen coordinates
            screen_x = int(index_finger.x * screen_width)
            screen_y = int(index_finger.y * screen_height)

            pyautogui.moveTo(screen_x, screen_y)

            cv2.circle(frame, (x, y), 10, (0, 255, 0), -1)

            # Thumb tip
            thumb = hand_landmarks.landmark[4]

            thumb_x = int(thumb.x * frame_width)
            thumb_y = int(thumb.y * frame_height)

            cv2.circle(frame, (thumb_x, thumb_y), 10, (255, 0, 0), -1)

            # Click when thumb and index finger are close
            if abs(x - thumb_x) < 20 and abs(y - thumb_y) < 20:
                pyautogui.click()
                pyautogui.sleep(0.3)

    # Show webcam feed
    cv2.imshow("Virtual Mouse", frame)

    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release resources
capture.release()
cv2.destroyAllWindows()
