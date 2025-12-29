"""
Idle/Neutral Ghost-Wolf Emoji
"""

from PIL import ImageDraw
from emojis.base import GhostWolfEmoji


class IdleGhostWolf(GhostWolfEmoji):
    """Idle/neutral mood ghost-wolf"""
    
    def __init__(self, face_center=None):
        super().__init__(face_center)
        self.mood = "idle"
    
    def draw(self, draw: ImageDraw.Draw):
        cx, cy = self.face_center
        
        # Ghost body
        self._draw_ghost_body(draw)
        
        # Wolf ears (triangular, normal position)
        left_ear = [(cx-20, cy-25), (cx-28, cy-35), (cx-15, cy-28)]
        draw.polygon(left_ear, fill=0, outline=0)
        
        right_ear = [(cx+20, cy-25), (cx+28, cy-35), (cx+15, cy-28)]
        draw.polygon(right_ear, fill=0, outline=0)
        
        # Eyes (neutral dots)
        eye_left = [cx-12, cy-8, cx-8, cy-4]
        eye_right = [cx+8, cy-8, cx+12, cy-4]
        draw.ellipse(eye_left, fill=0)
        draw.ellipse(eye_right, fill=0)
        
        # Nose
        nose = self._draw_nose(draw)
        
        # Mouth (neutral line)
        draw.line([(cx-8, cy+10), (cx+8, cy+10)], fill=0, width=2)
        
        # Store layout
        self.layout = {
            "face_center": [cx, cy],
            "eyes": [eye_left, eye_right],
            "mouth": [cx-8, cy+10, cx+8, cy+10],
            "ears": [left_ear, right_ear],
            "nose": nose
        }