"""
Ghost-Wolf Display Emulator
PIL-based emulator for testing without hardware
"""

from PIL import Image, ImageDraw, ImageFont
import time
from pathlib import Path
from typing import Optional

from core.display import GhostWolfDisplay
from core.constants import DISPLAY_WIDTH, DISPLAY_HEIGHT


class DisplayEmulator:
    """Emulator for e-paper display using PIL"""
    
    def __init__(self, scale: int = 4):
        """Initialize emulator
        
        Args:
            scale: Scale factor for display (default 4x for better visibility)
        """
        self.scale = scale
        self.width = DISPLAY_WIDTH
        self.height = DISPLAY_HEIGHT
        self.scaled_width = self.width * scale
        self.scaled_height = self.height * scale
        self.current_image = None
    
    def display_image(self, image: Image.Image):
        """Display an image in the emulator
        
        Args:
            image: PIL Image to display (should be 250x122)
        """
        if image.size != (self.width, self.height):
            raise ValueError(f"Image must be {self.width}x{self.height}")
        
        # Scale up for better visibility
        scaled = image.resize(
            (self.scaled_width, self.scaled_height),
            Image.Resampling.NEAREST
        )
        
        self.current_image = scaled
        return scaled
    
    def save(self, filename: str, original_size: bool = False):
        """Save current display to file
        
        Args:
            filename: Output filename
            original_size: If True, save at original 250x122, else save scaled
        """
        if self.current_image is None:
            raise ValueError("No image to save")
        
        if original_size and self.current_image.size != (self.width, self.height):
            # Resize back to original
            img = self.current_image.resize(
                (self.width, self.height),
                Image.Resampling.NEAREST
            )
            img.save(filename)
        else:
            self.current_image.save(filename)
    
    def display_state(self, display: GhostWolfDisplay, state_name: str) -> Image.Image:
        """Render and display a state
        
        Args:
            display: GhostWolfDisplay instance
            state_name: Name of state to display
            
        Returns:
            Scaled PIL Image
        """
        img = display.render_state(state_name)
        return self.display_image(img)
    
    def animate_states(self, display: GhostWolfDisplay, 
                      state_sequence: list, 
                      delay: float = 1.0,
                      output_dir: Optional[str] = None):
        """Animate through a sequence of states
        
        Args:
            display: GhostWolfDisplay instance
            state_sequence: List of state names to display
            delay: Delay between states in seconds
            output_dir: Optional directory to save frames
        """
        if output_dir:
            output_path = Path(output_dir)
            output_path.mkdir(parents=True, exist_ok=True)
        
        for i, state_name in enumerate(state_sequence):
            print(f"Displaying state: {state_name}")
            img = self.display_state(display, state_name)
            
            if output_dir:
                filename = output_path / f"frame_{i:03d}_{state_name.lower()}.png"
                self.save(str(filename), original_size=True)
            
            time.sleep(delay)
    
    def create_preview_grid(self, display: GhostWolfDisplay, 
                           state_names: list,
                           cols: int = 3) -> Image.Image:
        """Create a grid preview of multiple states
        
        Args:
            display: GhostWolfDisplay instance
            state_names: List of state names to include
            cols: Number of columns in grid
            
        Returns:
            Combined PIL Image with all states
        """
        rows = (len(state_names) + cols - 1) // cols
        
        grid_width = self.scaled_width * cols
        grid_height = self.scaled_height * rows
        
        grid = Image.new('1', (grid_width, grid_height), 255)
        
        for idx, state_name in enumerate(state_names):
            row = idx // cols
            col = idx % cols
            
            img = display.render_state(state_name)
            scaled = img.resize(
                (self.scaled_width, self.scaled_height),
                Image.Resampling.NEAREST
            )
            
            x = col * self.scaled_width
            y = row * self.scaled_height
            
            grid.paste(scaled, (x, y))
        
        return grid


def demo_emulator():
    """Demonstration of the display emulator"""
    from states.definitions import get_standard_states
    
    # Create display and emulator
    display = GhostWolfDisplay()
    emulator = DisplayEmulator(scale=4)
    
    # Load standard states
    for state_config in get_standard_states():
        display.create_state(
            state_config["state_name"],
            state_config["mood"],
            state_config["text_lines"],
            state_config.get("extra_info")
        )
    
    # Display each state
    output_dir = Path("assets/rendered")
    output_dir.mkdir(parents=True, exist_ok=True)
    
    print("Rendering states...")
    for state_name in display.list_states():
        print(f"  {state_name}")
        img = emulator.display_state(display, state_name)
        filename = output_dir / f"ghost_wolf_{state_name.lower()}.png"
        emulator.save(str(filename), original_size=True)
    
    # Create preview grid
    print("\nCreating preview grid...")
    grid = emulator.create_preview_grid(display, display.list_states(), cols=3)
    grid.save(output_dir / "preview_grid.png")
    
    print(f"\nAll images saved to {output_dir}")


if __name__ == "__main__":
    demo_emulator()