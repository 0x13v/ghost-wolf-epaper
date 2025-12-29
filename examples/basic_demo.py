#!/usr/bin/env python3
"""
Basic Demo - Ghost-Wolf E-Paper Display
Simple example showing core functionality
"""

from pathlib import Path
import sys

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from core.display import GhostWolfDisplay
from emulator.display_emulator import DisplayEmulator


def main():
    print("Ghost-Wolf E-Paper Display - Basic Demo")
    print("=" * 50)
    
    # Create display manager
    display = GhostWolfDisplay()
    
    # Create emulator (4x scale for visibility)
    emulator = DisplayEmulator(scale=4)
    
    # Create output directory
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)
    
    # Example 1: Simple state
    print("\n[1] Creating a simple state...")
    display.create_state(
        state_name="HELLO",
        mood="happy",
        text_lines=["hello!", "ghost-wolf here"]
    )
    
    # Render and save
    img = emulator.display_state(display, "HELLO")
    emulator.save(str(output_dir / "hello.png"), original_size=True)
    print("    Saved: output/hello.png")
    
    # Example 2: State with extra info
    print("\n[2] Creating state with custom data...")
    display.create_state(
        state_name="SCANNING",
        mood="angry",
        text_lines=["scanning...", "channel 6"],
        extra_info={
            "blink": True,
            "channel": 6,
            "power": -45
        }
    )
    
    img = emulator.display_state(display, "SCANNING")
    emulator.save(str(output_dir / "scanning.png"), original_size=True)
    print("    Saved: output/scanning.png")
    
    # Example 3: Different moods
    print("\n[3] Testing all emoji moods...")
    moods = ["idle", "happy", "angry", "sleep"]
    
    for mood in moods:
        state_name = f"TEST_{mood.upper()}"
        display.create_state(
            state_name=state_name,
            mood=mood,
            text_lines=[f"mood: {mood}", "test display"]
        )
        
        img = emulator.display_state(display, state_name)
        filename = output_dir / f"mood_{mood}.png"
        emulator.save(str(filename), original_size=True)
        print(f"    Saved: {filename}")
    
    # Example 4: Export to JSON
    print("\n[4] Exporting state configuration...")
    json_data = display.export_state_json("HELLO")
    print("\n" + json_data)
    
    # Save all states to JSON file
    json_file = output_dir / "all_states.json"
    with open(json_file, 'w') as f:
        f.write(display.export_all_states_json())
    print(f"\n    All states saved to: {json_file}")
    
    # Example 5: Create preview grid
    print("\n[5] Creating preview grid...")
    grid = emulator.create_preview_grid(
        display, 
        display.list_states(),
        cols=3
    )
    grid_file = output_dir / "preview_grid.png"
    grid.save(grid_file)
    print(f"    Saved: {grid_file}")
    
    print("\n" + "=" * 50)
    print("Demo complete! Check the 'output' directory.")
    print("=" * 50)


if __name__ == "__main__":
    main()