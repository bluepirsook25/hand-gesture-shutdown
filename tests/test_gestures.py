"""Unit tests for gestures.is_thumb_up.

These tests build synthetic MediaPipe-style landmarks (simple objects with
a ``y`` attribute), so they run in CI without a webcam, OpenCV or MediaPipe.
Remember: in image coordinates y grows DOWNWARD, so smaller y = higher up.
"""

from dataclasses import dataclass

import pytest

from gestures import (
    is_thumb_up,
    THUMB_TIP, THUMB_IP,
    INDEX_TIP, INDEX_PIP,
    MIDDLE_TIP, MIDDLE_PIP,
    RING_TIP, RING_PIP,
    PINKY_TIP, PINKY_PIP,
)


@dataclass
class Landmark:
    """Minimal stand-in for a MediaPipe NormalizedLandmark."""
    y: float


def make_hand(**overrides):
    """Build 21 landmarks representing a thumbs-up by default.

    Defaults: thumb tip (0.30) above thumb IP (0.50); every other fingertip
    (0.80) below its PIP joint (0.60), i.e. fingers folded.
    Individual landmark y values can be overridden via ``idx_<n>=value``.
    """
    ys = {i: 0.55 for i in range(21)}          # neutral filler
    ys[THUMB_TIP], ys[THUMB_IP] = 0.30, 0.50   # thumb pointing up
    for tip, pip_ in [
        (INDEX_TIP, INDEX_PIP),
        (MIDDLE_TIP, MIDDLE_PIP),
        (RING_TIP, RING_PIP),
        (PINKY_TIP, PINKY_PIP),
    ]:
        ys[tip], ys[pip_] = 0.80, 0.60         # fingertip below joint = folded

    for key, value in overrides.items():
        ys[int(key.split("_")[1])] = value

    return [Landmark(y=ys[i]) for i in range(21)]


@pytest.fixture
def thumbs_up_hand():
    return make_hand()


class TestThumbsUpDetection:
    def test_detects_thumbs_up(self, thumbs_up_hand):
        assert is_thumb_up(thumbs_up_hand) is True

    def test_rejects_thumb_pointing_down(self):
        hand = make_hand(**{f"idx_{THUMB_TIP}": 0.70})  # tip below IP joint
        assert is_thumb_up(hand) is False

    @pytest.mark.parametrize(
        "finger_name,tip_index,pip_index",
        [
            ("index", INDEX_TIP, INDEX_PIP),
            ("middle", MIDDLE_TIP, MIDDLE_PIP),
            ("ring", RING_TIP, RING_PIP),
            ("pinky", PINKY_TIP, PINKY_PIP),
        ],
    )
    def test_rejects_when_one_finger_extended(
        self, finger_name, tip_index, pip_index
    ):
        # Extended finger: tip ABOVE the PIP joint (smaller y)
        hand = make_hand(**{f"idx_{tip_index}": 0.40})
        assert is_thumb_up(hand) is False, (
            f"Should reject thumbs-up when the {finger_name} finger is extended"
        )

    def test_rejects_open_hand(self):
        """All five fingers extended (e.g. a 'high five') is not a thumbs-up."""
        hand = make_hand(
            **{
                f"idx_{INDEX_TIP}": 0.40,
                f"idx_{MIDDLE_TIP}": 0.40,
                f"idx_{RING_TIP}": 0.40,
                f"idx_{PINKY_TIP}": 0.40,
            }
        )
        assert is_thumb_up(hand) is False


class TestEdgeCases:
    def test_thumb_tip_level_with_joint_is_not_up(self):
        """Strict comparison: equal y means the thumb is not clearly up."""
        hand = make_hand(**{f"idx_{THUMB_TIP}": 0.50, f"idx_{THUMB_IP}": 0.50})
        assert is_thumb_up(hand) is False

    def test_fingertip_level_with_joint_is_not_folded(self):
        """Strict comparison: a fingertip level with its joint isn't folded."""
        hand = make_hand(**{f"idx_{INDEX_TIP}": 0.60})  # equals INDEX_PIP
        assert is_thumb_up(hand) is False

    def test_barely_thumbs_up(self):
        """Tiny but valid margins should still count as a thumbs-up."""
        hand = make_hand(
            **{
                f"idx_{THUMB_TIP}": 0.499,   # just above the IP joint
                f"idx_{INDEX_TIP}": 0.601,   # just below the PIP joint
            }
        )
        assert is_thumb_up(hand) is True
