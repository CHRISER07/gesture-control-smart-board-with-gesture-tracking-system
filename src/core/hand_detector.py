"""
Hand detector wrapper providing unified interface for MediaPipe and CVZone.
"""

import cv2
import mediapipe as mp
from cvzone.HandTrackingModule import HandDetector as CVZoneDetector
from typing import Optional, Tuple, List, Dict, Any
from config.settings import Settings
from src.utils.logger import setup_logger

logger = setup_logger(__name__)


class HandDetector:
    """Unified hand detection interface supporting both MediaPipe and CVZone."""
    
    def __init__(self, detector_type: str = 'mediapipe', max_hands: int = 1):
        """
        Initialize hand detector.
        
        Args:
            detector_type: 'mediapipe' or 'cvzone'
            max_hands: Maximum number of hands to detect
        """
        self.detector_type = detector_type.lower()
        self.max_hands = max_hands
        
        if self.detector_type == 'mediapipe':
            self._init_mediapipe()
        elif self.detector_type == 'cvzone':
            self._init_cvzone()
        else:
            raise ValueError(f"Unknown detector type: {detector_type}")
        
        logger.info(f"Initialized {detector_type} hand detector with max_hands={max_hands}")
    
    def _init_mediapipe(self):
        """Initialize MediaPipe hand detector."""
        self.mp_hands = mp.solutions.hands
        self.mp_drawing = mp.solutions.drawing_utils
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            model_complexity=Settings.MEDIAPIPE_MODEL_COMPLEXITY,
            min_detection_confidence=Settings.MEDIAPIPE_MIN_DETECTION_CONFIDENCE,
            min_tracking_confidence=Settings.MEDIAPIPE_MIN_TRACKING_CONFIDENCE,
            max_num_hands=self.max_hands
        )
    
    def _init_cvzone(self):
        """Initialize CVZone hand detector."""
        self.detector = CVZoneDetector(
            staticMode=False,
            maxHands=self.max_hands,
            modelComplexity=1,
            detectionCon=Settings.CVZONE_DETECTION_CONFIDENCE,
            minTrackCon=Settings.CVZONE_MIN_TRACKING_CONFIDENCE
        )
    
    def find_hands(self, frame: Any, draw: bool = True) -> Tuple[Optional[List], Any]:
        """
        Detect hands in frame.
        
        Args:
            frame: Input image (BGR format)
            draw: Whether to draw landmarks on the frame
        
        Returns:
            Tuple of (hands_data, annotated_frame)
            hands_data format depends on detector type
        """
        try:
            if self.detector_type == 'mediapipe':
                return self._find_hands_mediapipe(frame, draw)
            else:
                return self._find_hands_cvzone(frame, draw)
        except Exception as e:
            logger.error(f"Error detecting hands: {e}")
            return None, frame
    
    def _find_hands_mediapipe(self, frame: Any, draw: bool) -> Tuple[Optional[List], Any]:
        """Detect hands using MediaPipe."""
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(rgb_frame)
        
        hands_data = []
        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                # Extract landmark list
                lm_list = [(lm.x, lm.y) for lm in hand_landmarks.landmark]
                hands_data.append({
                    'lmList': lm_list,
                    'landmarks': hand_landmarks
                })
                
                # Draw landmarks if requested
                if draw:
                    self.mp_drawing.draw_landmarks(
                        frame, hand_landmarks, self.mp_hands.HAND_CONNECTIONS
                    )
        
        return hands_data if hands_data else None, frame
    
    def _find_hands_cvzone(self, frame: Any, draw: bool) -> Tuple[Optional[List], Any]:
        """Detect hands using CVZone."""
        hands, frame = self.detector.findHands(frame, draw=draw, flipType=True)
        return hands if hands else None, frame
    
    def get_landmark_list(self, hand_data: Dict) -> List[Tuple[float, float]]:
        """
        Extract landmark list from hand data.
        
        Args:
            hand_data: Hand data from find_hands()
        
        Returns:
            List of (x, y) tuples for each landmark
        """
        if self.detector_type == 'mediapipe':
            return hand_data['lmList']
        else:
            return hand_data['lmList']
    
    def close(self):
        """Release resources."""
        if self.detector_type == 'mediapipe':
            self.hands.close()
        logger.info("Hand detector closed")
