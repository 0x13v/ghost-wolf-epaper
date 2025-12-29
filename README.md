# Ghost-Wolf E-Paper Display

A modular system for displaying cute ghost-wolf emojis and text on 2.13" e-paper displays (250x122 pixels). Compatible with Waveshare and WeActStudio hardware.

## Features

- 🐺 **4 Emoji Moods**: idle, happy, angry, sleep
- 📦 **Modular Design**: Each emoji is a separate, reusable module
- 🖼️ **PIL-based Emulator**: Test without hardware
- 🔌 **Hardware Ready**: Templates for Waveshare integration
- 📊 **State Management**: Easy configuration and JSON export
- ⚡ **1-bit Optimized**: Perfect for e-paper displays

## Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/ghost-wolf-epaper.git
cd ghost-wolf-epaper

# Install dependencies
pip install -r requirements.txt
```

## Quick Start

### Run Demo Mode
```bash
python main.py --mode demo
```

This will:
1. Create standard states (BOOT, HELLO, SCAN, IDLE, etc.)
2. Render all states to PNG files
3. Generate a preview grid
4. Export state configurations to JSON

### Render Specific State
```bash
python main.py --mode render --state HELLO
```

### Test Mode
```bash
python main.py --mode test
```

## Usage Examples

### Basic Usage

```python
from core.display import GhostWolfDisplay
from emulator.display_emulator import DisplayEmulator

# Create display and emulator
display = GhostWolfDisplay()
emulator = DisplayEmulator(scale=4)

# Create a state
display.create_state(
    state_name="HELLO",
    mood="happy",
    text_lines=["hi human", "i am ghost-wolf"],
    extra_info={"blink": False}
)

# Render and save
img = emulator.display_state(display, "HELLO")
emulator.save("hello.png", original_size=True)
```

### Using Pre-defined States

```python
from states.definitions import get_standard_states

display = GhostWolfDisplay()

# Load all standard states
for state_config in get_standard_states():
    display.create_state(
        state_config["state_name"],
        state_config["mood"],
        state_config["text_lines"],
        state_config.get("extra_info")
    )

# Display a state
img = display.render_state("SCAN")
```

### Custom States

```python
from states.definitions import (
    create_wifi_scan_state,
    create_progress_state,
    create_custom_state
)

# WiFi scanning
wifi_state = create_wifi_scan_state(channel=6, ssid_count=12)
display.create_state(**wifi_state)

# Progress indicator
progress_state = create_progress_state("uploading", 75)
display.create_state(**progress_state)

# Fully custom
custom = create_custom_state(
    "MY_STATE",
    "happy",
    ["line 1", "line 2"],
    custom_field="value"
)
display.create_state(**custom)
```

### Hardware Integration (Waveshare)

```python
from hardware.waveshare import WaveshareDriver

# Initialize hardware
driver = WaveshareDriver()
driver.init()

# Display a state
driver.display_state(display, "HELLO")

# Cleanup
driver.close()
```

## Project Structure

```
ghost-wolf-epaper/
├── README.md                   # This file
├── requirements.txt            # Python dependencies
├── main.py                     # Main entry point
│
├── core/                       # Core functionality
│   ├── constants.py           # Display constants
│   └── display.py             # Display manager
│
├── emojis/                     # Emoji implementations
│   ├── base.py                # Base emoji class
│   ├── idle.py                # Idle emoji
│   ├── happy.py               # Happy emoji
│   ├── angry.py               # Angry emoji
│   └── sleep.py               # Sleep emoji
│
├── states/                     # State management
│   └── definitions.py         # Pre-defined states
│
├── hardware/                   # Hardware drivers
│   └── waveshare.py           # Waveshare driver template
│
├── emulator/                   # Software emulator
│   └── display_emulator.py    # PIL-based emulator
│
└── assets/                     # Output files
    └── rendered/              # Rendered images
```

## Emoji Moods

### Idle
- Neutral expression
- Standard ear position
- Straight mouth line
- Use for: waiting, ready states

### Happy
- Closed, smiling eyes
- Perked up ears
- Wide smile with tongue
- Use for: success, greetings

### Angry
- Furrowed brows
- Flattened ears
- Downturned mouth with fangs
- Use for: errors, scanning, alerts

### Sleep
- Horizontal line eyes
- Droopy ears
- Small oval mouth
- "Zzz" symbols
- Use for: sleep mode, booting

## State Configuration Format

```python
{
    "state": "SCAN",                    # State name
    "mood": "angry",                    # Emoji mood
    "emoji": "scan_ghost_wolf",         # Emoji identifier
    "text_lines": [                     # Text to display
        "scanning wifi",
        "channel 5"
    ],
    "blink": True,                      # Blink indicator
    "channel": 5,                       # Custom field
    "layout": {                         # Layout information
        "face_center": [125, 50],
        "eyes": [[110, 45, 120, 55], ...],
        "mouth": [115, 60, 135, 70],
        "text_lines": [[5, 102], [5, 112]]
    }
}
```

## Display Specifications

- **Resolution**: 250x122 pixels
- **Color Depth**: 1-bit (black and white)
- **Face Center**: (125, 50)
- **Text Area**: Bottom 27 pixels (y: 95-122)
- **Text Line Height**: 10 pixels
- **Blink Indicator**: Top right (245, 5)

## Hardware Setup

### Waveshare 2.13" E-Paper

1. Install Waveshare EPD library:
```bash
pip install waveshare-epd
```

2. Connect the display to your Raspberry Pi/device

3. Uncomment the driver code in `hardware/waveshare.py`

4. Run hardware demo:
```bash
python hardware/waveshare.py
```

### WeActStudio

See `hardware/weactstudio.py` for WeActStudio-specific implementation.

## Adding New Emojis

1. Create a new file in `emojis/` (e.g., `excited.py`)
2. Inherit from `GhostWolfEmoji`
3. Implement the `draw()` method
4. Add to `EMOJI_MAP` in `core/display.py`

```python
from emojis.base import GhostWolfEmoji
from PIL import ImageDraw

class ExcitedGhostWolf(GhostWolfEmoji):
    def __init__(self, face_center=None):
        super().__init__(face_center)
        self.mood = "excited"
    
    def draw(self, draw: ImageDraw.Draw):
        cx, cy = self.face_center
        self._draw_ghost_body(draw)
        # Draw your custom emoji features...
        self.layout = {
            "face_center": [cx, cy],
            # Add layout info...
        }
```

## Customization

### Change Face Position
Edit `core/constants.py`:
```python
FACE_CENTER_X = 125  # Change X position
FACE_CENTER_Y = 50   # Change Y position
```

### Change Text Layout
Edit `core/constants.py`:
```python
TEXT_START_Y = 95        # First line Y position
TEXT_LINE_HEIGHT = 10    # Space between lines
TEXT_MARGIN_X = 5        # Left margin
```

## API Reference

### GhostWolfDisplay

**Methods:**
- `create_state(state_name, mood, text_lines, extra_info)` - Create new state
- `render_state(state_name)` - Render state to PIL Image
- `get_state(state_name)` - Get state configuration
- `list_states()` - List all state names
- `export_state_json(state_name)` - Export state as JSON
- `export_all_states_json()` - Export all states as JSON

### DisplayEmulator

**Methods:**
- `display_image(image)` - Display PIL Image
- `display_state(display, state_name)` - Render and display state
- `save(filename, original_size)` - Save current display
- `animate_states(display, sequence, delay)` - Animate state sequence
- `create_preview_grid(display, states, cols)` - Create grid preview

## License

MIT License - see LICENSE file for details

## Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Add tests if applicable
4. Submit a pull request

## Support

- GitHub Issues: [Report bugs or request features]
- Documentation: See `/docs` folder
- Examples: See `/examples` folder

## Credits

Created for e-paper display enthusiasts and ghost-wolf fans 🐺👻

---

**Note**: This is a template project. Hardware driver code is commented out by default. Uncomment and modify based on your specific e-paper display model.