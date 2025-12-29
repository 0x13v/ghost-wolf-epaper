"""
Angry/Alert Ghost-Wolf Emoji
"""

from PIL import ImageDraw
from emojis.base import GhostWolfEmoji


class AngryGhostWolf(GhostWolfEmoji):
    """Angry/alert mood ghost-wolf"""
    
    def __init__(self, face_center=None):
        super().__init__(face_center)
        self.mood = "angry"
    
    def draw(self, draw: ImageDraw.Draw):
        cx, cy = self.face_center
        
        # Ghost body
        self._draw_ghost_body(draw)
        
        # Flattened angry ears
        left_ear = [(cx-18, cy-24), (cx-30, cy-28), (cx-16, cy-26)]
        draw.polygon(left_ear, fill=0, outline=0)
        
        right_ear = [(cx+18, cy-24), (cx+30, cy-28), (cx+16, cy-26)]
        draw.polygon(right_ear, fill=0, outline=0)
        
        # Angry eyes with furrowed brows
        # Left eye
        draw.line([(cx-16, cy-12), (cx-8, cy-8)], fill=0, width=2)  # brow
        draw.ellipse([cx-14, cy-6, cx-10, cy-2], fill=0)  # eye
        
        # Right eye
        draw.line([(cx+8, cy-8), (cx+16, cy-12)], fill=0, width=2)  # brow
        draw.ellipse([cx+10, cy-6, cx+14, cy-2], fill=0)  # eye
        
        eye_left = [cx-14, cy-6, cx-10, cy-2]
        eye_right = [cx+10, cy-6, cx+14, cy-2]
        
        # Nose
        nose = self._draw_nose(draw)
        
        # Angry mouth (downturned)
        draw.arc([cx-10, cy+8, cx+10, cy+18], 180, 360, fill=0, width=2)
        
        # Teeth/fangs
        draw.polygon([(cx-6, cy+12), (cx-3, cy+16), (cx-8, cy+14)], fill=0)
        draw.polygon([(cx+6, cy+12), (cx+3, cy+16), (cx+8, cy+14)], fill=0)
        
        self.layout = {
            "face_center": [cx, cy],
            "eyes": [eye_left, eye_right],
            "mouth": [cx-10, cy+8, cx+10, cy+18],
            "ears": [left_ear, right_ear],
            "nose": nose,
            "fangs": [[(cx-6, cy+12), (cx-3, cy+16), (cx-8, cy+14)],
                      [(cx+6, cy+12), (cx+3, cy+16), (cx+8, cy+14)]]
        }