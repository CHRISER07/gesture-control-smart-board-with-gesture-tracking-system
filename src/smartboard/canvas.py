"""
Canvas management for the smartboard.
Handles dual-layer canvas system and blending.
"""

import cv2
import numpy as np
from typing import List, Tuple, Optional, Any
from config.settings import Settings
from src.utils.logger import setup_logger

logger = setup_logger(__name__)


class CanvasManager:
    """Manages dual-layer canvas system for smartboard."""
    
    def __init__(self, width: int, height: int):
        """
        Initialize canvas manager.
        
        Args:
            width: Canvas width in pixels
            height: Canvas height in pixels
        """
        self.width = width
        self.height = height
        self.canvas1: Optional[Any] = None  # Drawing layer
        self.canvas2: Optional[Any] = None  # Circle layer
        self.circle_history: List[Tuple[Tuple[int, int], float]] = []
        logger.info(f"Canvas manager initialized ({width}x{height})")
    
    def initialize_canvases(self, frame: Any):
        """
        Initialize canvases based on frame dimensions.
        
        Args:
            frame: Reference frame for canvas dimensions
        """
        if self.canvas1 is None:
            self.canvas1 = np.zeros_like(frame)
        if self.canvas2 is None:
            self.canvas2 = np.zeros_like(frame)
    
    def clear_all(self, frame: Any):
        """
        Clear all canvases and history.
        
        Args:
            frame: Reference frame for canvas dimensions
        """
        self.canvas1 = np.zeros_like(frame)
        self.canvas2 = np.zeros_like(frame)
        self.circle_history.clear()
        logger.info("All canvases cleared")
    
    def add_circle(self, center: Tuple[int, int], radius: float):
        """
        Add a circle to the history and redraw canvas.
        
        Args:
            center: Circle center (x, y)
            radius: Circle radius
        """
        self.circle_history.append((center, radius))
        self.redraw_circles()
        logger.debug(f"Circle added at {center} with radius {radius}")
    
    def remove_circle(self, circle: Tuple[Tuple[int, int], float]):
        """
        Remove a circle from history.
        
        Args:
            circle: Circle tuple (center, radius)
        """
        if circle in self.circle_history:
            self.circle_history.remove(circle)
            self.redraw_circles()
            logger.debug(f"Circle removed: {circle}")
    
    def redraw_circles(self):
        """Redraw all circles on canvas2."""
        if self.canvas2 is not None:
            self.canvas2 = np.zeros_like(self.canvas2)
            for center, radius in self.circle_history:
                cv2.circle(
                    self.canvas2,
                    center,
                    int(radius),
                    Settings.CIRCLE_COLOR,
                    Settings.CIRCLE_THICKNESS
                )
    
    def draw_line(self, start: Tuple[int, int], end: Tuple[int, int]):
        """
        Draw a line on canvas1.
        
        Args:
            start: Start point (x, y)
            end: End point (x, y)
        """
        if self.canvas1 is not None:
            cv2.line(
                self.canvas1,
                start,
                end,
                Settings.DRAWING_COLOR,
                Settings.DRAWING_THICKNESS
            )
    
    def blend_with_frame(self, frame: Any) -> Any:
        """
        Blend canvases with video frame.
        
        Args:
            frame: Input video frame
        
        Returns:
            Blended frame
        """
        # Ensure canvases are initialized
        self.initialize_canvases(frame)
        
        # Blend the two canvases
        combined_canvas = cv2.addWeighted(
            self.canvas2,
            Settings.CANVAS_ALPHA,
            self.canvas1,
            Settings.CANVAS_ALPHA,
            2
        )
        
        # Blend with original frame
        combined_img = cv2.addWeighted(
            frame,
            Settings.IMAGE_ALPHA,
            combined_canvas,
            Settings.CANVAS_ALPHA,
            2
        )
        
        return combined_img
    
    def get_combined_canvas(self) -> Any:
        """
        Get combined canvas without frame.
        
        Returns:
            Combined canvas image
        """
        if self.canvas1 is None or self.canvas2 is None:
            return None
        
        return cv2.addWeighted(
            self.canvas2,
            Settings.CANVAS_ALPHA,
            self.canvas1,
            Settings.CANVAS_ALPHA,
            2
        )
