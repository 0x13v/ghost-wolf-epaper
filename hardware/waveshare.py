"""
Waveshare E-Paper Driver Integration
Adapter for Waveshare 2.13" e-paper displays
"""

from PIL import Image
from typing import Optional
import logging

from core.display import GhostWolfDisplay
from core.constants import DISPLAY_WIDTH, DISPLAY_HEIGHT

# Set up logging
logger = logging.getLogger(__name__)


class WaveshareDriver:
    """Adapter for Waveshare 2.13" e-paper displays
    
    This is a template - actual implementation depends on which
    Waveshare library you're using (waveshare-epd, etc.)
    """
    
    def __init__(self):
        self.epd = None
        self.initialized = False
        self.width = DISPLAY_WIDTH
        self.height = DISPLAY_HEIGHT
    
    def init(self):
        """Initialize the e-paper display
        
        Note: Uncomment and modify based on your specific Waveshare model
        """
        try:
            # Example for Waveshare EPD library:
            # from waveshare_epd import epd2in13_V2
            # self.epd = epd2in13_V2.EPD()
            # self.epd.init()
            # self.epd.Clear(0xFF)
            
            logger.info("E-paper display initialized")
            self.initialized = True
        except Exception as e:
            logger.error(f"Failed to initialize display: {e}")
            raise
    
    def display_image(self, image: Image.Image):
        """Display an image on the e-paper
        
        Args:
            image: PIL Image (should be 250x122, 1-bit)
        """
        if not self.initialized:
            raise RuntimeError("Display not initialized. Call init() first.")
        
        if image.size != (self.width, self.height):
            raise ValueError(f"Image must be {self.width}x{self.height}")
        
        if image.mode != '1':
            image = image.convert('1')
        
        try:
            # Example for Waveshare EPD library:
            # buffer = self.epd.getbuffer(image)
            # self.epd.display(buffer)
            
            logger.info("Image displayed on e-paper")
        except Exception as e:
            logger.error(f"Failed to display image: {e}")
            raise
    
    def display_state(self, display: GhostWolfDisplay, state_name: str):
        """Render and display a state
        
        Args:
            display: GhostWolfDisplay instance
            state_name: Name of the state to display
        """
        image = display.render_state(state_name)
        self.display_image(image)
        logger.info(f"State '{state_name}' displayed")
    
    def clear(self):
        """Clear the display"""
        if not self.initialized:
            return
        
        try:
            # Example for Waveshare EPD library:
            # self.epd.Clear(0xFF)
            logger.info("Display cleared")
        except Exception as e:
            logger.error(f"Failed to clear display: {e}")
    
    def sleep(self):
        """Put the display into sleep mode"""
        if not self.initialized:
            return
        
        try:
            # Example for Waveshare EPD library:
            # self.epd.sleep()
            logger.info("Display entering sleep mode")
        except Exception as e:
            logger.error(f"Failed to put display to sleep: {e}")
    
    def close(self):
        """Close and cleanup the display"""
        if self.initialized:
            self.sleep()
            # Additional cleanup if needed
            self.initialized = False


def demo_hardware():
    """Demo hardware integration
    
    WARNING: Only run this on actual hardware with Waveshare display!
    """
    from states.definitions import get_standard_states
    
    # Create display
    display = GhostWolfDisplay()
    
    # Load standard states
    for state_config in get_standard_states():
        display.create_state(
            state_config["state_name"],
            state_config["mood"],
            state_config["text_lines"],
            state_config.get("extra_info")
        )
    
    # Initialize hardware
    driver = WaveshareDriver()
    try:
        driver.init()
        
        # Display boot sequence
        print("Displaying boot sequence...")
        driver.display_state(display, "BOOT")
        import time
        time.sleep(2)
        
        driver.display_state(display, "HELLO")
        time.sleep(2)
        
        driver.display_state(display, "IDLE")
        
    except Exception as e:
        print(f"Error: {e}")
        print("Make sure you're running on hardware with the display connected!")
    finally:
        driver.close()


if __name__ == "__main__":
    # Setup logging
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    demo_hardware()