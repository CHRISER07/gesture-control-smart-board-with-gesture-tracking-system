"""
PPT Controller - Business logic for presentation control.
Handles gesture-based PowerPoint navigation.
"""

import pyautogui
from typing import List, Tuple
from src.core.gesture_recognizer import GestureRecognizer
from src.utils.logger import setup_logger

logger = setup_logger(__name__)


class PPTController:
    """PowerPoint presentation controller using hand gestures."""
    
    def __init__(self):
        """Initialize PPT controller."""
        self.gesture_recognizer = GestureRecognizer()
        logger.info("PPT Controller initialized")
    
    def process_gestures(self, landmark_list: List[Tuple[float, float]]) -> str:
        """
        Process hand landmarks and execute corresponding PPT actions.
        
        Args:
            landmark_list: List of 21 hand landmarks
        
        Returns:
            String describing the action taken, or empty string if no action
        """
        if not landmark_list or len(landmark_list) < 21:
            return ""
        
        try:
            # Check for previous slide gesture
            if self.gesture_recognizer.is_previous_slide(landmark_list):
                self.previous_slide()
                return "Previous Slide"
            
            # Check for next slide gesture
            elif self.gesture_recognizer.is_next_slide(landmark_list):
                self.next_slide()
                return "Next Slide"
            
            # Check for start slideshow gesture
            elif self.gesture_recognizer.is_start_slideshow(landmark_list):
                self.start_slideshow()
                return "Start Slideshow"
            
            # Check for stop slideshow gesture
            elif self.gesture_recognizer.is_stop_slideshow(landmark_list):
                self.stop_slideshow()
                return "Stop Slideshow"
            
            return ""
        
        except Exception as e:
            logger.error(f"Error processing gestures: {e}")
            return ""
    
    def previous_slide(self):
        """Navigate to previous slide."""
        try:
            pyautogui.press("left", presses=1, interval=0.5)
            logger.info("Executed: Previous slide")
        except Exception as e:
            logger.error(f"Error executing previous slide: {e}")
    
    def next_slide(self):
        """Navigate to next slide."""
        try:
            pyautogui.press("right", presses=1, interval=0.5)
            logger.info("Executed: Next slide")
        except Exception as e:
            logger.error(f"Error executing next slide: {e}")
    
    def start_slideshow(self):
        """Start PowerPoint slideshow."""
        try:
            pyautogui.press("f5", presses=1, interval=0.5)
            logger.info("Executed: Start slideshow")
        except Exception as e:
            logger.error(f"Error executing start slideshow: {e}")
    
    def stop_slideshow(self):
        """Stop PowerPoint slideshow."""
        try:
            pyautogui.press("esc", presses=1, interval=0.5)
            logger.info("Executed: Stop slideshow")
        except Exception as e:
            logger.error(f"Error executing stop slideshow: {e}")
