"""
Gesture recognition logic for hand gestures.
Provides centralized gesture detection with configurable thresholds.
"""

import time
from typing import List, Tuple, Optional, Dict
from src.utils.geometry import get_angle, get_distance
from config.settings import Settings
from src.utils.logger import setup_logger

logger = setup_logger(__name__)


class GestureRecognizer:
    """Centralized gesture recognition with debouncing and history tracking."""
    
    def __init__(self):
        """Initialize gesture recognizer."""
        self.last_gesture_time: Dict[str, float] = {}
        self.gesture_cooldown = Settings.GESTURE_COOLDOWN
        logger.info("Gesture recognizer initialized")
    
    def _can_trigger_gesture(self, gesture_name: str) -> bool:
        """
        Check if enough time has passed since last gesture trigger.
        
        Args:
            gesture_name: Name of the gesture
        
        Returns:
            True if gesture can be triggered
        """
        current_time = time.time()
        last_time = self.last_gesture_time.get(gesture_name, 0)
        
        if current_time - last_time >= self.gesture_cooldown:
            self.last_gesture_time[gesture_name] = current_time
            return True
        return False
    
    # PPT Controller Gestures
    
    def is_previous_slide(self, landmark_list: List[Tuple[float, float]]) -> bool:
        """
        Detect previous slide gesture (index finger extended, thumb extended).
        
        Args:
            landmark_list: List of 21 hand landmarks
        
        Returns:
            True if gesture is detected
        """
        if len(landmark_list) < 21:
            return False
        
        try:
            thumb_index_dist = get_distance([landmark_list[4], landmark_list[5]])
            
            # Index finger extended, middle finger closed, thumb extended
            index_extended = get_angle(landmark_list[5], landmark_list[6], landmark_list[8]) < Settings.FINGER_EXTENDED_ANGLE
            middle_closed = get_angle(landmark_list[9], landmark_list[10], landmark_list[12]) > Settings.FINGER_CLOSED_ANGLE
            thumb_ok = thumb_index_dist > Settings.THUMB_INDEX_DISTANCE_MIN
            
            if index_extended and middle_closed and thumb_ok:
                return self._can_trigger_gesture('previous_slide')
            return False
        except Exception as e:
            logger.error(f"Error detecting previous slide gesture: {e}")
            return False
    
    def is_next_slide(self, landmark_list: List[Tuple[float, float]]) -> bool:
        """
        Detect next slide gesture (middle finger extended, thumb extended).
        
        Args:
            landmark_list: List of 21 hand landmarks
        
        Returns:
            True if gesture is detected
        """
        if len(landmark_list) < 21:
            return False
        
        try:
            thumb_index_dist = get_distance([landmark_list[4], landmark_list[5]])
            
            # Middle finger extended, index finger closed, thumb extended
            middle_extended = get_angle(landmark_list[9], landmark_list[10], landmark_list[12]) < Settings.FINGER_EXTENDED_ANGLE
            index_closed = get_angle(landmark_list[5], landmark_list[6], landmark_list[8]) > Settings.FINGER_CLOSED_ANGLE
            thumb_ok = thumb_index_dist > Settings.THUMB_INDEX_DISTANCE_MIN
            
            if middle_extended and index_closed and thumb_ok:
                return self._can_trigger_gesture('next_slide')
            return False
        except Exception as e:
            logger.error(f"Error detecting next slide gesture: {e}")
            return False
    
    def is_start_slideshow(self, landmark_list: List[Tuple[float, float]]) -> bool:
        """
        Detect start slideshow gesture (index and middle extended, thumb extended).
        
        Args:
            landmark_list: List of 21 hand landmarks
        
        Returns:
            True if gesture is detected
        """
        if len(landmark_list) < 21:
            return False
        
        try:
            thumb_index_dist = get_distance([landmark_list[4], landmark_list[5]])
            
            # Both index and middle extended, thumb extended
            index_extended = get_angle(landmark_list[5], landmark_list[6], landmark_list[8]) < Settings.FINGER_EXTENDED_ANGLE
            middle_extended = get_angle(landmark_list[9], landmark_list[10], landmark_list[12]) < Settings.FINGER_EXTENDED_ANGLE
            thumb_ok = thumb_index_dist > Settings.THUMB_INDEX_DISTANCE_MAX
            
            if index_extended and middle_extended and thumb_ok:
                return self._can_trigger_gesture('start_slideshow')
            return False
        except Exception as e:
            logger.error(f"Error detecting start slideshow gesture: {e}")
            return False
    
    def is_stop_slideshow(self, landmark_list: List[Tuple[float, float]]) -> bool:
        """
        Detect stop slideshow gesture (pinky extended, others closed).
        
        Args:
            landmark_list: List of 21 hand landmarks
        
        Returns:
            True if gesture is detected
        """
        if len(landmark_list) < 21:
            return False
        
        try:
            # Pinky extended, index and middle closed
            pinky_extended = get_angle(landmark_list[17], landmark_list[18], landmark_list[20]) > Settings.FINGER_CLOSED_ANGLE
            index_closed = get_angle(landmark_list[5], landmark_list[6], landmark_list[8]) < Settings.FINGER_EXTENDED_ANGLE
            middle_closed = get_angle(landmark_list[9], landmark_list[10], landmark_list[12]) < Settings.FINGER_EXTENDED_ANGLE
            
            if pinky_extended and index_closed and middle_closed:
                return self._can_trigger_gesture('stop_slideshow')
            return False
        except Exception as e:
            logger.error(f"Error detecting stop slideshow gesture: {e}")
            return False
    
    # Smartboard Gestures
    
    def is_drawing(self, fingers: List[int]) -> bool:
        """
        Detect drawing gesture (only index finger extended).
        
        Args:
            fingers: List of finger states [thumb, index, middle, ring, pinky]
                    1 = extended, 0 = closed
        
        Returns:
            True if drawing gesture is detected
        """
        return fingers == [0, 1, 0, 0, 0]
    
    def is_erasing(self, fingers: List[int]) -> bool:
        """
        Detect erase gesture (only thumb extended).
        
        Args:
            fingers: List of finger states
        
        Returns:
            True if erase gesture is detected
        """
        return fingers == [1, 0, 0, 0, 0]
    
    def is_solving(self, fingers: List[int]) -> bool:
        """
        Detect solve gesture (only pinky extended).
        
        Args:
            fingers: List of finger states
        
        Returns:
            True if solve gesture is detected
        """
        return fingers == [0, 0, 0, 0, 1]
    
    def is_creating_circle(self, fingers1: List[int], fingers2: List[int]) -> bool:
        """
        Detect circle creation gesture (both hands, all fingers extended).
        
        Args:
            fingers1: First hand finger states
            fingers2: Second hand finger states
        
        Returns:
            True if circle creation gesture is detected
        """
        return fingers1 == [1, 1, 1, 1, 1] and fingers2 == [1, 1, 1, 1, 1]
    
    def is_moving_circle(self, fingers: List[int]) -> bool:
        """
        Detect circle move gesture (index, middle, ring extended).
        
        Args:
            fingers: List of finger states
        
        Returns:
            True if move gesture is detected
        """
        return fingers == [0, 1, 1, 1, 0]
