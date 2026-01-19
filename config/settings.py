"""
Configuration settings for the Gesture Control Smart Board System.
Loads environment variables and provides centralized configuration.
"""

import os
from typing import Optional
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Settings:
    """Centralized configuration management."""
    
    # API Configuration
    GEMINI_API_KEY: Optional[str] = os.getenv('GEMINI_API_KEY')
    
    # Camera Configuration
    CAMERA_INDEX: int = int(os.getenv('CAMERA_INDEX', '0'))
    CAMERA_WIDTH: int = int(os.getenv('CAMERA_WIDTH', '1280'))
    CAMERA_HEIGHT: int = int(os.getenv('CAMERA_HEIGHT', '720'))
    
    # Logging Configuration
    LOG_LEVEL: str = os.getenv('LOG_LEVEL', 'INFO')
    LOG_FILE: str = os.getenv('LOG_FILE', 'logs/app.log')
    
    # MediaPipe Hand Detection Configuration
    MEDIAPIPE_MODEL_COMPLEXITY: int = 1
    MEDIAPIPE_MIN_DETECTION_CONFIDENCE: float = 0.7
    MEDIAPIPE_MIN_TRACKING_CONFIDENCE: float = 0.5
    MEDIAPIPE_MAX_NUM_HANDS: int = 1
    
    # CVZone Hand Detection Configuration
    CVZONE_MAX_HANDS: int = 2
    CVZONE_DETECTION_CONFIDENCE: float = 0.8
    CVZONE_MIN_TRACKING_CONFIDENCE: float = 0.8
    
    # Gesture Recognition Thresholds
    FINGER_EXTENDED_ANGLE: float = 50.0  # Degrees
    FINGER_CLOSED_ANGLE: float = 90.0    # Degrees
    THUMB_INDEX_DISTANCE_MIN: float = 50.0
    THUMB_INDEX_DISTANCE_MAX: float = 100.0
    
    # Gesture Debouncing
    GESTURE_COOLDOWN: float = 0.5  # Seconds between gesture triggers
    ERASE_HOLD_DURATION: float = 1.0  # Seconds to hold erase gesture
    
    # Drawing Configuration
    DRAWING_COLOR: tuple = (255, 0, 255)  # Purple (BGR)
    DRAWING_THICKNESS: int = 6
    CIRCLE_COLOR: tuple = (255, 0, 255)  # Purple (BGR)
    CIRCLE_THICKNESS: int = 5
    
    # Canvas Blending
    CANVAS_ALPHA: float = 0.7
    IMAGE_ALPHA: float = 0.8
    
    # AI Solver Configuration
    AI_MODEL_NAME: str = "gemini-1.5-flash"
    AI_PROMPT_TEMPLATE: str = """
Solve this math problem. 
Please explain your steps first, then give the final answer.
If the problem involves multiple steps, break them down clearly.
Give answers line by line, not in one single sentence. 
If I make a circle then: A means find area, P means find perimeter.
If x variable then find it,
If matrix [] then solve it
"""
    
    # Streamlit Configuration
    PAGE_TITLE: str = "Gesture Control Smart Board"
    PAGE_ICON: str = "🎨"
    LAYOUT: str = "wide"
    
    @classmethod
    def validate(cls) -> bool:
        """Validate critical configuration settings."""
        if not cls.GEMINI_API_KEY:
            return False
        return True
    
    @classmethod
    def get_api_key(cls) -> str:
        """Get Gemini API key with validation."""
        if not cls.GEMINI_API_KEY:
            raise ValueError(
                "GEMINI_API_KEY not found in environment variables. "
                "Please create a .env file with your API key."
            )
        return cls.GEMINI_API_KEY
