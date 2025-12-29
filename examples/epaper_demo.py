#!/usr/bin/env python3
"""
E-Paper Display Demo
Shows how to use GhostWolf emojis on a Waveshare e-paper display
"""

import time
import random
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

# Import GhostWolf components
from core.display import GhostWolfDisplay
from core.constants import *

# Try to import the e-paper library
try:
    from waveshare_epd import epd2in13_V4
    EPAPER_AVAILABLE = True
except ImportError:
    print("WARNING: waveshare_epd library not found. Using emulator mode.")
    EPAPER_AVAILABLE = False
    from emulator.display_emulator import DisplayEmulator

class EPaperGhostWolf:
    def __init__(self):
        # Initialize display
        if EPAPER_AVAILABLE:
            self.epd = epd2in13_V4.EPD()
            self.epd.init()
            self.epd.Clear()
            self.width = self.epd.height  # Rotated display
            self.height = self.epd.width
        else:
            print("Running in emulator mode. Use a real e-paper display for full functionality.")
            self.emulator = DisplayEmulator(scale=2)
            self.width = DISPLAY_WIDTH
            self.height = DISPLAY_HEIGHT
        
        # Initialize GhostWolf display
        self.display = GhostWolfDisplay()
        
        # Load font
        try:
            self.font = ImageFont.truetype("DejaVuSansMono-Bold.ttf", 12)
        except:
            self.font = ImageFont.load_default()
        
        # State machine variables
        self.state = "BOOT"
        self.state_timer = 20
        self.blink_timer = 0
        self.channel = 1
        self.frame_count = 0
        
        # Define states and their behaviors
        self.states = {
            "BOOT": {
                "mood": "idle",
                "text1": "booting...",
                "text2": "",
                "next_state": "HELLO",
                "duration": 25
            },
            "HELLO": {
                "mood": "happy",
                "text1": "hi human",
                "text2": "i am ghost-wolf",
                "next_state": "SCAN",
                "duration": 50
            },
            "SCAN": {
                "mood": "angry",
                "text1": "scanning wifi",
                "text2": "",
                "next_state": "IDLE",
                "duration": 60
            },
            "IDLE": {
                "mood": "sleep",
                "text1": "listening...",
                "text2": "press button",
                "next_state": "SCAN",
                "duration": 40
            }
        }
        
        # Create all states in the display manager
        for state_name, state_data in self.states.items():
            self._create_state(state_name, state_data["mood"], 
                             state_data["text1"], state_data["text2"])
    
    def _create_state(self, state_name, mood, line1, line2):
        """Create a display state"""
        self.display.create_state(
            state_name=state_name,
            mood=mood,
            text_lines=[line1, line2] if line2 else [line1]
        )
    
    def update(self):
        """Update the display with current state"""
        # Blink logic
        blink = False
        if self.blink_timer <= 0:
            blink = True
            self.blink_timer = random.randint(15, 30)
        else:
            self.blink_timer -= 1
        
        # State transition logic
        if self.state_timer <= 0:
            next_state = self.states[self.state]["next_state"]
            self.state = next_state
            self.state_timer = self.states[next_state]["duration"]
            
            # Special case for SCAN state to update channel
            if self.state == "SCAN":
                self.channel = self.channel % 11 + 1
                self.states["SCAN"]["text2"] = f"channel {self.channel}"
                self._create_state("SCAN", "angry", 
                                 self.states["SCAN"]["text1"], 
                                 self.states["SCAN"]["text2"])
        else:
            self.state_timer -= 1
        
        # Get current state data
        state_data = self.states[self.state]
        
        # Create image
        if EPAPER_AVAILABLE:
            img = Image.new("1", (self.width, self.height), 255)
            draw = ImageDraw.Draw(img)
            
            # Draw the emoji
            self._draw_emoji(draw, state_data["mood"], blink)
            
            # Draw text
            draw.text((5, self.height-25), state_data["text1"], font=self.font, fill=0)
            if state_data["text2"]:
                draw.text((5, self.height-15), state_data["text2"], font=self.font, fill=0)
            
            # Update display
            self.epd.displayPartial(self.epd.getbuffer(img))
        else:
            # In emulator mode, use the display emulator
            img = self.emulator.display_state(self.display, self.state)
            img.show()
        
        self.frame_count += 1
    
    def _draw_emoji(self, draw, mood, blink):
        """Draw the emoji on the provided ImageDraw context"""
        # In a real implementation, we would use the GhostWolfEmoji classes
        # For now, we'll use a simple placeholder
        cx, cy = self.width // 2, (self.height // 2) - 10
        
        # Draw ghost body
        draw.ellipse((cx-30, cy-30, cx+30, cy+30), outline=0, fill=255)
        
        # Draw eyes
        if blink:
            draw.line((cx-15, cy-5, cx-5, cy-5), fill=0, width=2)
            draw.line((cx+5, cy-5, cx+15, cy-5), fill=0, width=2)
        else:
            draw.ellipse((cx-15, cy-10, cx-5, cy), fill=0)
            draw.ellipse((cx+5, cy-10, cx+15, cy), fill=0)
        
        # Draw mouth based on mood
        if mood == "happy":
            draw.arc((cx-10, cy+5, cx+10, cy+20), 0, 180, fill=0, width=2)
        elif mood == "angry":
            draw.line((cx-10, cy+15, cx+10, cy+10), fill=0, width=2)
        else:
            draw.line((cx-8, cy+15, cx+8, cy+15), fill=0, width=2)
    
    def cleanup(self):
        """Clean up resources"""
        if EPAPER_AVAILABLE:
            self.epd.sleep()
        print("\nDisplay put to sleep. Safe to power off.")

def main():
    print("Ghost-Wolf E-Paper Demo")
    print("======================")
    print("Press Ctrl+C to exit")
    
    try:
        # Initialize display
        display = EPaperGhostWolf()
        
        # Main loop
        while True:
            display.update()
            time.sleep(0.4)
            
    except KeyboardInterrupt:
        print("\nExiting...")
    finally:
        if 'display' in locals():
            display.cleanup()

if __name__ == "__main__":
    main()
