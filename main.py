#!/usr/bin/env python3
"""
Ghost-Wolf E-Paper Display - Main Entry Point
Run this to test the display system
"""

import argparse
from pathlib import Path

from core.display import GhostWolfDisplay
from emulator.display_emulator import DisplayEmulator
from states.definitions import (
    get_standard_states, 
    create_wifi_scan_state,
    create_progress_state
)


def main():
    parser = argparse.ArgumentParser(
        description="Ghost-Wolf E-Paper Display System"
    )
    parser.add_argument(
        "--mode",
        choices=["demo", "render", "test"],
        default="demo",
        help="Run mode: demo, render, or test"
    )
    parser.add_argument(
        "--output",
        type=str,
        default="assets/rendered",
        help="Output directory for rendered images"
    )
    parser.add_argument(
        "--state",
        type=str,
        help="Specific state to render (for render mode)"
    )
    parser.add_argument(
        "--scale",
        type=int,
        default=4,
        help="Scale factor for emulator display"
    )
    
    args = parser.parse_args()
    
    # Create display and emulator
    display = GhostWolfDisplay()
    emulator = DisplayEmulator(scale=args.scale)
    
    # Create output directory
    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    if args.mode == "demo":
        run_demo(display, emulator, output_dir)
    elif args.mode == "render":
        run_render(display, emulator, output_dir, args.state)
    elif args.mode == "test":
        run_test(display, emulator, output_dir)


def run_demo(display, emulator, output_dir):
    """Run full demonstration"""
    print("=" * 60)
    print("Ghost-Wolf E-Paper Display - Demo Mode")
    print("=" * 60)
    
    # Load standard states
    print("\n[1] Loading standard states...")
    for state_config in get_standard_states():
        display.create_state(
            state_config["state_name"],
            state_config["mood"],
            state_config["text_lines"],
            state_config.get("extra_info")
        )
    print(f"    Loaded {len(display.list_states())} states")
    
    # Add custom states
    print("\n[2] Creating custom states...")
    
    # WiFi scan example
    wifi_state = create_wifi_scan_state(channel=11, ssid_count=5)
    display.create_state(
        wifi_state["state_name"],
        wifi_state["mood"],
        wifi_state["text_lines"],
        wifi_state["extra_info"]
    )
    print(f"    Created: {wifi_state['state_name']}")
    
    # Progress example
    progress_state = create_progress_state("uploading", 75)
    display.create_state(
        progress_state["state_name"],
        progress_state["mood"],
        progress_state["text_lines"],
        progress_state["extra_info"]
    )
    print(f"    Created: {progress_state['state_name']}")
    
    # Render all states
    print("\n[3] Rendering states to images...")
    for state_name in display.list_states():
        img = emulator.display_state(display, state_name)
        filename = output_dir / f"ghost_wolf_{state_name.lower()}.png"
        emulator.save(str(filename), original_size=True)
        print(f"    ✓ {state_name} -> {filename.name}")
    
    # Create preview grid
    print("\n[4] Creating preview grid...")
    grid = emulator.create_preview_grid(display, display.list_states(), cols=4)
    grid_file = output_dir / "preview_grid.png"
    grid.save(grid_file)
    print(f"    ✓ Preview grid -> {grid_file.name}")
    
    # Export JSON
    print("\n[5] Exporting state configurations...")
    json_file = output_dir / "states.json"
    with open(json_file, 'w') as f:
        f.write(display.export_all_states_json())
    print(f"    ✓ JSON export -> {json_file.name}")
    
    print("\n" + "=" * 60)
    print(f"Demo complete! All files saved to: {output_dir}")
    print("=" * 60)


def run_render(display, emulator, output_dir, state_name):
    """Render specific state or all states"""
    print("Ghost-Wolf E-Paper Display - Render Mode")
    
    # Load standard states
    for state_config in get_standard_states():
        display.create_state(
            state_config["state_name"],
            state_config["mood"],
            state_config["text_lines"],
            state_config.get("extra_info")
        )
    
    if state_name:
        # Render specific state
        if state_name.upper() not in display.list_states():
            print(f"Error: State '{state_name}' not found")
            print(f"Available states: {', '.join(display.list_states())}")
            return
        
        print(f"Rendering state: {state_name}")
        img = emulator.display_state(display, state_name.upper())
        filename = output_dir / f"ghost_wolf_{state_name.lower()}.png"
        emulator.save(str(filename), original_size=True)
        print(f"Saved: {filename}")
    else:
        # Render all states
        print("Rendering all states...")
        for name in display.list_states():
            img = emulator.display_state(display, name)
            filename = output_dir / f"ghost_wolf_{name.lower()}.png"
            emulator.save(str(filename), original_size=True)
            print(f"  ✓ {name}")


def run_test(display, emulator, output_dir):
    """Run tests on the display system"""
    print("Ghost-Wolf E-Paper Display - Test Mode")
    
    print("\n[TEST 1] Testing emoji moods...")
    test_states = [
        ("TEST_IDLE", "idle", ["test", "idle mood"]),
        ("TEST_HAPPY", "happy", ["test", "happy mood"]),
        ("TEST_ANGRY", "angry", ["test", "angry mood"]),
        ("TEST_SLEEP", "sleep", ["test", "sleep mood"]),
    ]
    
    for state_name, mood, text_lines in test_states:
        try:
            display.create_state(state_name, mood, text_lines)
            img = emulator.display_state(display, state_name)
            filename = output_dir / f"test_{mood}.png"
            emulator.save(str(filename), original_size=True)
            print(f"  ✓ {mood} emoji")
        except Exception as e:
            print(f"  ✗ {mood} emoji: {e}")
    
    print("\n[TEST 2] Testing state creation...")
    try:
        state = display.create_state(
            "TEST_STATE",
            "idle",
            ["line 1", "line 2", "line 3"],
            {"custom_field": "test_value"}
        )
        assert state["state"] == "TEST_STATE"
        assert state["mood"] == "idle"
        assert len(state["text_lines"]) == 3
        assert state["custom_field"] == "test_value"
        print("  ✓ State creation and custom fields")
    except Exception as e:
        print(f"  ✗ State creation: {e}")
    
    print("\n[TEST 3] Testing JSON export...")
    try:
        json_str = display.export_state_json("TEST_STATE")
        assert "TEST_STATE" in json_str
        assert "idle" in json_str
        print("  ✓ JSON export")
    except Exception as e:
        print(f"  ✗ JSON export: {e}")
    
    print("\nAll tests complete!")


if __name__ == "__main__":
    main()