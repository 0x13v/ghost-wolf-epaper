"""
Happy/Excited Ghost-Wolf Emoji
"""

from PIL import ImageDraw
from emojis.base import GhostWolfEmoji


class HappyGhostWolf(GhostWolfEmoji):
    """Happy/excited mood ghost-wolf"""
    
    def __init__(self, face_center=None):
        super().__init__(face_center)
        self.mood = "happy"
    
    def draw(self, draw: ImageDraw.Draw):
        cx, cy = self.face_center
        
        # Ghost body
        self._draw_ghost_body(draw)
        
        # Perked up ears (higher position)
        left_ear = [(cx-20, cy-28), (cx-26, cy-40), (cx-14, cy-32)]
        draw.polygon(left_ear, fill=0, outline=0)
        
        right_ear = [(cx+20, cy-28), (cx+26, cy-40), (cx+14, cy-32)]
        draw.polygon(right_ear, fill=0, outline=0)
        
        # Happy eyes (closed crescents)
        draw.arc([cx-14, cy-10, cx-6, cy-2], 180, 360, fill=0, width=2)
        draw.arc([cx+6, cy-10, cx+14, cy-2], 180, 360, fill=0, width=2)
        
        eye_left = [cx-14, cy-10, cx-6, cy-2]
        eye_right = [cx+6, cy-10, cx+14, cy-2]
        
        # Nose
        nose = self._draw_nose(draw)
        
        # Happy mouth (smile arc)
        draw.arc([cx-10, cy+6, cx+10, cy+16], 0, 180, fill=0, width=2)
        
        # Tongue (optional happy detail)
        draw.ellipse([cx-3, cy+14, cx+3, cy+18], fill=0)
        
        self.layout = {
            "face_center": [cx, cy],
            "eyes": [eye_left, eye_right],
            "mouth": [cx-10, cy+6, cx+10, cy+16],
            "ears": [left_ear, right_ear],
            "nose": nose
        }