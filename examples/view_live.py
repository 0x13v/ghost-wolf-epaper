#!/usr/bin/env python3
"""
View Emoji Live Example
Displays emojis in a window without saving to file
"""

import sys
from pathlib import Path
import tkinter as tk
from PIL import Image, ImageTk

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from core.display import GhostWolfDisplay
from emulator.display_emulator import DisplayEmulator

class EmojiViewer:
    def __init__(self, root):
        self.root = root
        self.root.title("Ghost-Wolf Emoji Viewer")
        
        # Create display manager and emulator
        self.display = GhostWolfDisplay()
        self.emulator = DisplayEmulator(scale=2)  # Smaller scale for window
        
        # Create a state to display
        self.create_state("idle")
        
        # Create UI
        self.setup_ui()
        
        # Start with first emoji
        self.update_emoji("idle")
    
    def create_state(self, mood):
        """Create a simple state with the given mood"""
        self.display.create_state(
            state_name=mood.upper(),
            mood=mood,
            text_lines=[f"Mood: {mood}", "Press buttons below"],
            extra_info={"demo": "live_view"}
        )
    
    def setup_ui(self):
        """Set up the Tkinter UI"""
        # Main frame
        main_frame = tk.Frame(self.root, padx=20, pady=20)
        main_frame.pack(expand=True, fill=tk.BOTH)
        
        # Image display
        self.image_label = tk.Label(main_frame)
        self.image_label.pack(pady=10)
        
        # Mood selection buttons
        button_frame = tk.Frame(main_frame)
        button_frame.pack(pady=10)
        
        moods = ["idle", "happy", "angry", "sleep"]
        for mood in moods:
            btn = tk.Button(
                button_frame, 
                text=mood.capitalize(),
                command=lambda m=mood: self.update_emoji(m)
            )
            btn.pack(side=tk.LEFT, padx=5)
        
        # Close button
        close_btn = tk.Button(
            main_frame,
            text="Close",
            command=self.root.quit,
            bg="#ff6b6b",
            fg="white"
        )
        close_btn.pack(pady=10)
    
    def update_emoji(self, mood):
        """Update the displayed emoji"""
        # Create state if it doesn't exist
        if mood.upper() not in self.display.states:
            self.create_state(mood)
        
        # Render the emoji
        img = self.emulator.display_state(self.display, mood.upper())
        
        # Convert to Tkinter format
        tk_img = ImageTk.PhotoImage(img)
        
        # Update the label
        self.image_label.configure(image=tk_img)
        self.image_label.image = tk_img  # Keep a reference!
        
        # Update window title
        self.root.title(f"Ghost-Wolf Emoji: {mood.capitalize()}")

def main():
    root = tk.Tk()
    root.title("Ghost-Wolf Emoji Viewer")
    
    # Set window size
    window_width = 400
    window_height = 500
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x = (screen_width // 2) - (window_width // 2)
    y = (screen_height // 2) - (window_height // 2)
    root.geometry(f"{window_width}x{window_height}+{x}+{y}")
    
    # Create and run the app
    app = EmojiViewer(root)
    root.mainloop()

if __name__ == "__main__":
    main()
