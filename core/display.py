"""
Ghost-Wolf Display Manager
Manages states and rendering for e-paper display
"""

from PIL import Image, ImageDraw
from typing import Dict, List, Optional
import json

from core.constants import (
    DISPLAY_WIDTH, DISPLAY_HEIGHT, COLOR_WHITE, COLOR_BLACK,
    TEXT_START_Y, TEXT_LINE_HEIGHT, TEXT_MARGIN_X,
    BLINK_INDICATOR_SIZE, BLINK_INDICATOR_X, BLINK_INDICATOR_Y
)
from emojis.idle import IdleGhostWolf
from emojis.happy import HappyGhostWolf
from emojis.angry import AngryGhostWolf
from emojis.sleep import SleepGhostWolf


class GhostWolfDisplay:
    """Main display manager for Ghost-Wolf states"""
    
    # Emoji mood mapping
    EMOJI_MAP = {
        "idle": IdleGhostWolf,
        "happy": HappyGhostWolf,
        "angry": AngryGhostWolf,
        "sleep": SleepGhostWolf,
    }
    
    def __init__(self):
        self.width = DISPLAY_WIDTH
        self.height = DISPLAY_HEIGHT
        self.states = {}
    
    def create_state(self, state_name: str, mood: str, 
                    text_lines: List[str], 
                    extra_info: Optional[Dict] = None) -> Dict:
        """Create a state configuration
        
        Args:
            state_name: Name of the state (e.g., "BOOT", "SCAN")
            mood: Emoji mood ("idle", "happy", "angry", "sleep")
            text_lines: List of text lines to display
            extra_info: Optional dictionary with additional info
            
        Returns:
            Dictionary containing state configuration
        """
        
        if mood not in self.EMOJI_MAP:
            raise ValueError(f"Unknown mood: {mood}. Available: {list(self.EMOJI_MAP.keys())}")
        
        emoji_name = f"{state_name.lower()}_ghost_wolf"
        
        # Calculate text line positions
        text_positions = []
        for i, line in enumerate(text_lines):
            y_pos = TEXT_START_Y + (i * TEXT_LINE_HEIGHT)
            text_positions.append([TEXT_MARGIN_X, y_pos])
        
        # Create emoji instance to get default layout
        emoji = self.EMOJI_MAP[mood]()
        
        # Create state dict
        state_dict = {
            "state": state_name,
            "mood": mood,
            "emoji": emoji_name,
            "text_lines": text_lines,
            "layout": {
                "face_center": list(emoji.face_center),
                "text_lines": text_positions
            }
        }
        
        # Add extra info if provided
        if extra_info:
            state_dict.update(extra_info)
        
        self.states[state_name] = state_dict
        return state_dict
    
    def render_state(self, state_name: str, return_draw: bool = False) -> Image.Image:
        """Render a state to a PIL Image
        
        Args:
            state_name: Name of the state to render
            return_draw: If True, also return the ImageDraw object
            
        Returns:
            PIL Image object (and optionally ImageDraw object)
        """
        
        if state_name not in self.states:
            raise ValueError(f"Unknown state: {state_name}. Available: {list(self.states.keys())}")
        
        state = self.states[state_name]
        
        # Create image (1-bit black and white)
        img = Image.new('1', (self.width, self.height), COLOR_WHITE)
        draw = ImageDraw.Draw(img)
        
        # Draw emoji
        mood = state["mood"]
        emoji = self.EMOJI_MAP[mood]()
        emoji.draw(draw)
        
        # Update layout with emoji details
        state["layout"].update(emoji.layout)
        
        # Draw text lines
        for line, pos in zip(state["text_lines"], state["layout"]["text_lines"]):
            draw.text(pos, line, fill=COLOR_BLACK)
        
        # Add blink indicator if present
        if state.get("blink", False):
            draw.rectangle([
                BLINK_INDICATOR_X, 
                BLINK_INDICATOR_Y,
                BLINK_INDICATOR_X + BLINK_INDICATOR_SIZE,
                BLINK_INDICATOR_Y + BLINK_INDICATOR_SIZE
            ], fill=COLOR_BLACK)
        
        if return_draw:
            return img, draw
        return img
    
    def get_state(self, state_name: str) -> Dict:
        """Get state configuration"""
        if state_name not in self.states:
            raise ValueError(f"Unknown state: {state_name}")
        return self.states[state_name]
    
    def list_states(self) -> List[str]:
        """List all registered state names"""
        return list(self.states.keys())
    
    def export_state_json(self, state_name: str, pretty: bool = True) -> str:
        """Export state configuration as JSON
        
        Args:
            state_name: Name of the state to export
            pretty: If True, format with indentation
            
        Returns:
            JSON string
        """
        if state_name not in self.states:
            raise ValueError(f"Unknown state: {state_name}")
        
        indent = 2 if pretty else None
        return json.dumps(self.states[state_name], indent=indent)
    
    def export_all_states_json(self, pretty: bool = True) -> str:
        """Export all states as JSON
        
        Args:
            pretty: If True, format with indentation
            
        Returns:
            JSON string
        """
        indent = 2 if pretty else None
        return json.dumps(self.states, indent=indent)
    
    def clear_states(self):
        """Clear all registered states"""
        self.states = {}