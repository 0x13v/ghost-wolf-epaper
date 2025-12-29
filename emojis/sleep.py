"""
Sleeping Ghost-Wolf Emoji
"""

from PIL import ImageDraw
from emojis.base import GhostWolfEmoji


class SleepGhostWolf(GhostWolfEmoji):
    """Sleeping mood ghost-wolf"""
    
    def __init__(self, face_center=None):
        super().__init__(face_center)
        self.mood = "sleep"
    
    def draw(self, draw: ImageDraw.Draw):
        cx, cy = self.face_center
        
        # Ghost body
        self._draw_ghost_body(draw)
        
        # Droopy ears (lower position)
        left_ear = [(cx-22, cy-20), (cx-28, cy-26), (cx-18, cy-24)]
        draw.polygon(left_ear, fill=0, outline=0)
        
        right_ear = [(cx+22, cy-20), (cx+28, cy-26), (cx+18, cy-24)]
        draw.polygon(right_ear, fill=0, outline=0)
        
        # Sleeping eyes (horizontal lines)
        draw.line([(cx-14, cy-6), (cx-6, cy-6)], fill=0, width=2)
        draw.line([(cx+6, cy-6), (cx+14, cy-6)], fill=0, width=2)
        
        eye_left = [cx-14, cy-6, cx-6, cy-6]
        eye_right = [cx+6, cy-6, cx+14, cy-6]
        
        # Nose (smaller)
        nose = [(cx-1, cy+2), (cx+1, cy+2), (cx, cy+4)]
        draw.polygon(nose, fill=0)
        
        # Mouth (small oval)
        draw.ellipse([cx-4, cy+8, cx+4, cy+14], outline=0, width=2, fill=255)
        
        # Zzz symbols
        z_positions = [
            (cx+28, cy-30),
            (cx+35, cy-38),
            (cx+40, cy-46)
        ]
        
        for zx, zy in z_positions:
            draw.text((zx, zy), "Z", fill=0)
        
        self.layout = {
            "face_center": [cx, cy],
            "eyes": [eye_left, eye_right],
            "mouth": [cx-4, cy+8, cx+4, cy+14],
            "ears": [left_ear, right_ear],
            "nose": nose,
            "zzz": z_positions
        }