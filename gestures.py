"""Hand-gesture recognition logic.

This module contains only pure Python logic (no OpenCV / MediaPipe imports),
so it can be unit-tested in CI without a webcam or heavy dependencies.

MediaPipe hand landmark indices used:
    4  = thumb tip        3  = thumb IP joint
    8  = index tip        6  = index PIP joint
    12 = middle tip       10 = middle PIP joint
    16 = ring tip         14 = ring PIP joint
    20 = pinky tip        18 = pinky PIP joint

Note: in image coordinates the y-axis points DOWN, so "above" means a
smaller y value.
"""

# Landmark index constants (MediaPipe hand model)
THUMB_TIP, THUMB_IP = 4, 3
INDEX_TIP, INDEX_PIP = 8, 6
MIDDLE_TIP, MIDDLE_PIP = 12, 10
RING_TIP, RING_PIP = 16, 14
PINKY_TIP, PINKY_PIP = 20, 18


def is_thumb_up(landmarks):
    """Return True if the hand shows a 'thumbs up' gesture.

    A thumbs-up is defined as:
      * the thumb tip is above the thumb IP joint (thumb pointing up), and
      * all four other fingertips are below their PIP joints (fingers folded).

    Args:
        landmarks: a sequence of 21 landmark objects, each having a ``y``
            attribute (as produced by MediaPipe's ``hand_landmarks.landmark``).

    Returns:
        bool: True if the gesture is a thumbs-up, otherwise False.
    """
    thumb_up = landmarks[THUMB_TIP].y < landmarks[THUMB_IP].y

    fingers_folded = all([
        landmarks[INDEX_TIP].y > landmarks[INDEX_PIP].y,
        landmarks[MIDDLE_TIP].y > landmarks[MIDDLE_PIP].y,
        landmarks[RING_TIP].y > landmarks[RING_PIP].y,
        landmarks[PINKY_TIP].y > landmarks[PINKY_PIP].y,
    ])

    return thumb_up and fingers_folded
