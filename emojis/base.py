"""
Base class for Ghost-Wolf emojis
"""

from PIL import ImageDraw
from typing import Dict, Tuple
from core.constants import FACE_CENTER_X, FACE_CENTER_Y


class GhostWolfEmoji:
    """Base class for Ghost-Wolf emoji rendering"""
    
    def __init__(self, face_center: Tuple[int, int] = None):
        # Ensure face_center is always a tuple of two integers
        self.face_center = face_center if face_center is not None else (FACE_CENTER_X, FACE_CENTER_Y)
        if not isinstance(self.face_center, tuple) or len(self.face_center) != 2:
            self.face_center = (FACE_CENTER_X, FACE_CENTER_Y)
        self.layout = {}
        self.mood = "unknown"
    
    def draw(self, draw: ImageDraw.Draw):
        """Override this method to draw the emoji"""
        raise NotImplementedError("Subclasses must implement draw()")
    
    def get_layout(self) -> Dict:
        """Return the layout information for this emoji"""
        return self.layout
    
    def _draw_ghost_body(self, draw: ImageDraw.Draw):
        """Draw the standard ghost body shape"""
        cx, cy = self.face_center
        
        body_points = [
            (cx-25, cy+20),  # bottom left
            (cx-25, cy-15),  # top left
            (cx-15, cy-25),  # left curve
            (cx, cy-28),     # top
            (cx+15, cy-25),  # right curve
            (cx+25, cy-15),  # top right
            (cx+25, cy+20),  # bottom right
            (cx+20, cy+20),  # wavy bottom
            (cx+15, cy+15),
            (cx+10, cy+20),
            (cx+5, cy+15),
            (cx, cy+20),
            (cx-5, cy+15),
            (cx-10, cy+20),
            (cx-15, cy+15),
            (cx-20, cy+20),
        ]
        draw.polygon(body_points, fill=0, outline=0)
        return body_points
    
    def _draw_nose(self, draw: ImageDraw.Draw, size: int = 4):
        """Draw a small triangular nose"""
        cx, cy = self.face_center
        offset = size // 2
        nose = [(cx-offset, cy+2), (cx+offset, cy+2), (cx, cy+2+size)]
        draw.polygon(nose, fill=0)
        return nose