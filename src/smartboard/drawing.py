"""
Drawing management for smartboard.
Handles drawing operations and state management.
"""

import time
from typing import List, Tuple, Optional
from src.utils.geometry import calculate_distance, point_in_circle
from config.settings import Settings
from src.utils.logger import setup_logger

logger = setup_logger(__name__)


class DrawingManager:
    """Manages drawing operations and state."""
    
    def __init__(self):
        """Initialize drawing manager."""
        self.drawn_points: List[Tuple[int, int]] = []
        self.prev_pos: Optional[Tuple[int, int]] = None
        self.erase_start_time: Optional[float] = None
        self.drawing_circle = False
        self.circle_center: Optional[Tuple[int, int]] = None
        self.circle_radius: Optional[float] = None
        self.dragging_circle = False
        self.selected_circle: Optional[Tuple[Tuple[int, int], float]] = None
        logger.info("Drawing manager initialized")
    
    def start_drawing(self, position: Tuple[int, int]):
        """
        Start drawing at position.
        
        Args:
            position: Starting position (x, y)
        """
        self.prev_pos = position
        self.drawn_points.append(position)
    
    def continue_drawing(self, position: Tuple[int, int]) -> Tuple[Tuple[int, int], Tuple[int, int]]:
        """
        Continue drawing to new position.
        
        Args:
            position: Current position (x, y)
        
        Returns:
            Tuple of (start_point, end_point) for line drawing
        """
        if self.prev_pos is None:
            self.prev_pos = position
        
        start = self.prev_pos
        end = position
        
        self.drawn_points.append(position)
        self.prev_pos = position
        
        return start, end
    
    def stop_drawing(self):
        """Stop drawing and reset state."""
        self.prev_pos = None
    
    def start_erase_gesture(self):
        """Start erase gesture timer."""
        if self.erase_start_time is None:
            self.erase_start_time = time.time()
    
    def check_erase_duration(self) -> bool:
        """
        Check if erase gesture has been held long enough.
        
        Returns:
            True if erase should be triggered
        """
        if self.erase_start_time is None:
            return False
        
        elapsed = time.time() - self.erase_start_time
        return elapsed >= Settings.ERASE_HOLD_DURATION
    
    def reset_erase_gesture(self):
        """Reset erase gesture timer."""
        self.erase_start_time = None
    
    def clear_drawing_state(self):
        """Clear all drawing state."""
        self.drawn_points.clear()
        self.prev_pos = None
        self.erase_start_time = None
        logger.info("Drawing state cleared")
    
    # Circle operations
    
    def start_circle_creation(self, center: Tuple[int, int], radius: float):
        """
        Start creating a circle.
        
        Args:
            center: Circle center (x, y)
            radius: Circle radius
        """
        self.drawing_circle = True
        self.circle_center = center
        self.circle_radius = radius
    
    def update_circle(self, radius: float):
        """
        Update circle radius during creation.
        
        Args:
            radius: New radius
        """
        self.circle_radius = radius
    
    def finish_circle(self) -> Optional[Tuple[Tuple[int, int], float]]:
        """
        Finish circle creation.
        
        Returns:
            Circle tuple (center, radius) or None
        """
        if self.circle_center and self.circle_radius:
            circle = (self.circle_center, self.circle_radius)
            self.drawing_circle = False
            self.circle_center = None
            self.circle_radius = None
            return circle
        return None
    
    def find_circle_at_point(
        self,
        point: Tuple[int, int],
        circle_history: List[Tuple[Tuple[int, int], float]]
    ) -> Optional[Tuple[Tuple[int, int], float]]:
        """
        Find a circle at the given point.
        
        Args:
            point: Point to check (x, y)
            circle_history: List of circles
        
        Returns:
            Circle tuple if found, None otherwise
        """
        for circle in circle_history:
            center, radius = circle
            if point_in_circle(point, center, radius):
                return circle
        return None
    
    def start_dragging_circle(
        self,
        point: Tuple[int, int],
        circle_history: List[Tuple[Tuple[int, int], float]]
    ) -> Optional[Tuple[Tuple[int, int], float]]:
        """
        Start dragging a circle.
        
        Args:
            point: Point where drag started
            circle_history: List of circles
        
        Returns:
            Selected circle or None
        """
        self.selected_circle = self.find_circle_at_point(point, circle_history)
        if self.selected_circle:
            self.dragging_circle = True
            logger.debug(f"Started dragging circle: {self.selected_circle}")
        return self.selected_circle
    
    def update_dragging_circle(self, new_center: Tuple[int, int]):
        """
        Update dragged circle position.
        
        Args:
            new_center: New center position
        """
        if self.selected_circle:
            _, radius = self.selected_circle
            self.selected_circle = (new_center, radius)
    
    def finish_dragging_circle(self) -> Optional[Tuple[Tuple[int, int], float]]:
        """
        Finish dragging circle.
        
        Returns:
            Final circle position or None
        """
        circle = self.selected_circle
        self.dragging_circle = False
        self.selected_circle = None
        return circle
