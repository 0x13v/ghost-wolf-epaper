"""
Pre-defined Ghost-Wolf States
Common states for Ghost-Wolf display
"""

from typing import List, Dict


# Standard state definitions
STANDARD_STATES = [
    {
        "state_name": "BOOT",
        "mood": "sleep",
        "text_lines": ["booting...", "please wait"],
        "extra_info": {"blink": False}
    },
    {
        "state_name": "HELLO",
        "mood": "happy",
        "text_lines": ["hi human", "i am ghost-wolf"],
        "extra_info": {"blink": False}
    },
    {
        "state_name": "SCAN",
        "mood": "angry",
        "text_lines": ["scanning wifi", "channel 5"],
        "extra_info": {"blink": True, "channel": 5}
    },
    {
        "state_name": "IDLE",
        "mood": "idle",
        "text_lines": ["ready", "awaiting input"],
        "extra_info": {"blink": False}
    },
    {
        "state_name": "SLEEP",
        "mood": "sleep",
        "text_lines": ["sleeping...", "zzz"],
        "extra_info": {"blink": False}
    },
    {
        "state_name": "ERROR",
        "mood": "angry",
        "text_lines": ["error!", "check logs"],
        "extra_info": {"blink": True, "error": True}
    },
    {
        "state_name": "SUCCESS",
        "mood": "happy",
        "text_lines": ["success!", "task complete"],
        "extra_info": {"blink": False}
    },
    {
        "state_name": "WORKING",
        "mood": "idle",
        "text_lines": ["working...", "please wait"],
        "extra_info": {"blink": True}
    },
]


def get_standard_states() -> List[Dict]:
    """Return list of standard state configurations"""
    return STANDARD_STATES.copy()


def get_state_by_name(name: str) -> Dict:
    """Get a specific standard state by name
    
    Args:
        name: State name (case-insensitive)
        
    Returns:
        State configuration dictionary
        
    Raises:
        ValueError: If state name not found
    """
    name_upper = name.upper()
    for state in STANDARD_STATES:
        if state["state_name"] == name_upper:
            return state.copy()
    
    raise ValueError(f"State '{name}' not found in standard states")


def create_wifi_scan_state(channel: int, ssid_count: int = 0) -> Dict:
    """Create a WiFi scanning state
    
    Args:
        channel: WiFi channel being scanned
        ssid_count: Number of SSIDs found (optional)
        
    Returns:
        State configuration dictionary
    """
    text = f"scanning ch {channel}"
    if ssid_count > 0:
        text_lines = [text, f"found {ssid_count} ssids"]
    else:
        text_lines = [text, "searching..."]
    
    return {
        "state_name": "WIFI_SCAN",
        "mood": "angry",
        "text_lines": text_lines,
        "extra_info": {"blink": True, "channel": channel, "ssid_count": ssid_count}
    }


def create_progress_state(task: str, percent: int) -> Dict:
    """Create a progress state
    
    Args:
        task: Task name
        percent: Progress percentage (0-100)
        
    Returns:
        State configuration dictionary
    """
    return {
        "state_name": "PROGRESS",
        "mood": "idle",
        "text_lines": [task, f"{percent}% complete"],
        "extra_info": {"blink": True, "progress": percent}
    }


def create_custom_state(state_name: str, mood: str, 
                       text_lines: List[str], **kwargs) -> Dict:
    """Create a custom state
    
    Args:
        state_name: Name for the state
        mood: Emoji mood ("idle", "happy", "angry", "sleep")
        text_lines: List of text lines
        **kwargs: Additional key-value pairs for extra_info
        
    Returns:
        State configuration dictionary
    """
    return {
        "state_name": state_name.upper(),
        "mood": mood,
        "text_lines": text_lines,
        "extra_info": kwargs if kwargs else {}
    }