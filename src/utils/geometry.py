"""
Geometric utility functions for hand gesture recognition.
Provides angle and distance calculations for hand landmarks.
"""

import numpy as np
from typing import Tuple, List


def get_angle(a: Tuple[float, float], b: Tuple[float, float], c: Tuple[float, float]) -> float:
    """
    Calculate the angle between three points (hand landmarks).
    
    This function is used to determine if a finger is extended or closed
    by measuring the angle at the middle joint.
    
    Args:
        a: First point (x, y) - typically the base of the finger
        b: Second point (x, y) - typically the middle joint
        c: Third point (x, y) - typically the tip of the finger
    
    Returns:
        Angle in degrees (0-360)
    
    Example:
        >>> get_angle((0, 0), (1, 0), (1, 1))
        90.0
    """
    # Calculate the angle using arctangent
    radians = np.arctan2(c[1] - b[1], c[0] - b[0]) - np.arctan2(a[1] - b[1], a[0] - b[0])
    angle = np.abs(np.degrees(radians))
    return angle


def get_distance(landmark_list: List[Tuple[float, float]]) -> float:
    """
    Calculate the Euclidean distance between two landmarks.
    
    This function is used to detect pinch gestures by measuring
    the distance between thumb and index finger.
    
    Args:
        landmark_list: List of at least 2 landmarks [(x1, y1), (x2, y2)]
    
    Returns:
        Normalized distance (0-1000 range)
        Returns 0 if landmark_list has fewer than 2 points
    
    Example:
        >>> get_distance([(0, 0), (0.5, 0)])
        500.0
    """
    if len(landmark_list) < 2:
        return 0.0
    
    (x1, y1), (x2, y2) = landmark_list[0], landmark_list[1]
    
    # Calculate Euclidean distance
    L = np.hypot(x2 - x1, y2 - y1)
    
    # Normalize to 0-1000 range
    # Assumes landmarks are normalized to 0-1 range
    return np.interp(L, [0, 1], [0, 1000])


def calculate_distance(p1: Tuple[int, int], p2: Tuple[int, int]) -> float:
    """
    Calculate the pixel distance between two points.
    
    Used for circle manipulation and spatial calculations.
    
    Args:
        p1: First point (x, y) in pixel coordinates
        p2: Second point (x, y) in pixel coordinates
    
    Returns:
        Distance in pixels
    
    Example:
        >>> calculate_distance((0, 0), (3, 4))
        5.0
    """
    return np.sqrt((p2[0] - p1[0]) ** 2 + (p2[1] - p1[1]) ** 2)


def point_in_circle(point: Tuple[int, int], center: Tuple[int, int], radius: float) -> bool:
    """
    Check if a point is inside a circle.
    
    Args:
        point: Point to check (x, y)
        center: Circle center (x, y)
        radius: Circle radius
    
    Returns:
        True if point is inside or on the circle boundary
    
    Example:
        >>> point_in_circle((5, 5), (0, 0), 10)
        True
    """
    distance = calculate_distance(point, center)
    return distance <= radius
