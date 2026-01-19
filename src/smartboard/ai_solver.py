"""
AI-powered math solver integration.
Handles communication with Google Gemini API for solving math problems.
"""

import google.generativeai as genai
from PIL import Image
from typing import Optional, Any
from config.settings import Settings
from src.utils.logger import setup_logger

logger = setup_logger(__name__)


class AISolver:
    """AI-powered math problem solver using Google Gemini."""
    
    def __init__(self):
        """Initialize AI solver with API configuration."""
        try:
            api_key = Settings.get_api_key()
            genai.configure(api_key=api_key)
            self.model = genai.GenerativeModel(Settings.AI_MODEL_NAME)
            logger.info(f"AI Solver initialized with model: {Settings.AI_MODEL_NAME}")
        except ValueError as e:
            logger.error(f"Failed to initialize AI Solver: {e}")
            self.model = None
    
    def solve(self, image: Any) -> str:
        """
        Solve math problem from image.
        
        Args:
            image: PIL Image or numpy array containing the math problem
        
        Returns:
            Solution text from AI, or error message
        """
        if self.model is None:
            error_msg = "AI Solver not initialized. Please check your API key configuration."
            logger.error(error_msg)
            return error_msg
        
        try:
            # Convert to PIL Image if needed
            if not isinstance(image, Image.Image):
                pil_image = Image.fromarray(image)
            else:
                pil_image = image
            
            # Generate response
            logger.info("Sending image to AI for solving...")
            response = self.model.generate_content([
                Settings.AI_PROMPT_TEMPLATE,
                pil_image
            ])
            
            solution = response.text
            logger.info("AI solution received successfully")
            return solution
        
        except Exception as e:
            error_msg = f"Error solving problem: {str(e)}"
            logger.error(error_msg)
            return error_msg
    
    def is_available(self) -> bool:
        """
        Check if AI solver is available.
        
        Returns:
            True if solver is properly configured
        """
        return self.model is not None
