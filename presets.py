# presets.py
"""
Predefined fractal presets for the L-system fractal generator.
"""

def get_presets():
    """
    Get a dictionary of predefined fractal presets.
    
    Returns:
        dict: Dictionary mapping preset names to their L-system parameters
    """
    presets = {
        "Koch Curve": {
            "axiom": "F",
            "rules": {"F": "F+F-F-F+F"},
            "angle": 90,
            "iterations": 4,
            "description": "Classic Koch snowflake curve"
        },
        
        "Dragon Curve": {
            "axiom": "FX",
            "rules": {"X": "X+YF+", "Y": "-FX-Y"},
            "angle": 90,
            "iterations": 10,
            "description": "Heighway dragon fractal"
        },
        
        "Sierpinski Triangle": {
            "axiom": "F-G-G",
            "rules": {"F": "F-G+F+G-F", "G": "GG"},
            "angle": 120,
            "iterations": 6,
            "description": "Sierpinski triangle using L-system"
        },
        
        "Sierpinski Arrowhead": {
            "axiom": "A",
            "rules": {"A": "B-A-B", "B": "A+B+A"},
            "angle": 60,
            "iterations": 6,
            "description": "Sierpinski triangle arrowhead curve"
        },
        
        "Barnsley Fern": {
            "axiom": "X",
            "rules": {"X": "F+[[X]-X]-F[-FX]+X", "F": "FF"},
            "angle": 25,
            "iterations": 5,
            "description": "Barnsley fern fractal"
        },
        
        "Simple Tree": {
            "axiom": "F",
            "rules": {"F": "F[+F]F[-F]F"},
            "angle": 25,
            "iterations": 4,
            "description": "Simple branching tree structure"
        },
        
        "Binary Tree": {
            "axiom": "F",
            "rules": {"F": "F[+F][-F]"},
            "angle": 30,
            "iterations": 6,
            "description": "Binary branching tree"
        },
        
        "Fractal Plant": {
            "axiom": "X",
            "rules": {"X": "F-[[X]+X]+F[+FX]-X", "F": "FF"},
            "angle": 22.5,
            "iterations": 5,
            "description": "More complex plant-like structure"
        },
        
        "Hilbert Curve": {
            "axiom": "A",
            "rules": {"A": "-BF+AFA+FB-", "B": "+AF-BFB-FA+"},
            "angle": 90,
            "iterations": 5,
            "description": "Space-filling Hilbert curve"
        },
        
        "Peano Curve": {
            "axiom": "F",
            "rules": {"F": "F+F-F-F-F+F+F+F-F"},
            "angle": 90,
            "iterations": 3,
            "description": "Space-filling Peano curve"
        },
        
        "Gosper Island": {
            "axiom": "F",
            "rules": {"F": "F+G++G-F--FF-G+", "G": "-F+GG++G+F--F-G"},
            "angle": 60,
            "iterations": 4,
            "description": "Gosper island fractal"
        },
        
        "Quadratic Koch": {
            "axiom": "F",
            "rules": {"F": "F+F-F-F+F"},
            "angle": 90,
            "iterations": 4,
            "description": "Quadratic variation of Koch curve"
        },
        
        "Levy C Curve": {
            "axiom": "F",
            "rules": {"F": "+F--F+"},
            "angle": 45,
            "iterations": 12,
            "description": "Levy C curve fractal"
        },
        
        "Pentaplexity": {
            "axiom": "F++F++F++F++F",
            "rules": {"F": "F++F++F|F-F++F"},
            "angle": 36,
            "iterations": 3,
            "description": "Pentagonal fractal pattern"
        },
        
        "32-Segment Curve": {
            "axiom": "F+F+F+F",
            "rules": {"F": "-F+F-F-F+F+FF-F+F+FF+F-F-FF+FF-FF+F+F-FF-F-F+FF-F-F+F+F-F+"},
            "angle": 90,
            "iterations": 3,
            "description": "Complex 32-segment curve"
        },
        
        "3D Tree": {
            "axiom": "F",
            "rules": {"F": "FF-[-F+F+F]+[+F-F-F]"},
            "angle": 22.5,
            "iterations": 4,
            "description": "3D branching tree structure"
        },
        
        "3D Bush": {
            "axiom": "A",
            "rules": {"A": "[&FL!A]/////'[&FL!A]///////'[&FL!A]", "F": "S//F", "S": "FL"},
            "angle": 22.5,
            "iterations": 4,
            "description": "3D bush with multiple branches"
        },
        
        "3D Hilbert": {
            "axiom": "A",
            "rules": {
                "A": "B-F+CFC+F-D&F^D-F+&&CFC+F+B//",
                "B": "A&F^CFB^F^D^^-F-D^|F^B|FC^F^A//",
                "C": "|D^|F^B-F+C^F^A&&FA&F^C+F+B^F^D//",
                "D": "|CFB-F+B|FA&F^A&&FB-F+B|FC//"
            },
            "angle": 90,
            "iterations": 2,
            "description": "3D Hilbert space-filling curve"
        },
        
        "Spiral": {
            "axiom": "F",
            "rules": {"F": "F+F+F"},
            "angle": 120,
            "iterations": 8,
            "description": "Simple spiral pattern"
        },
        
        "Snowflake": {
            "axiom": "F++F++F",
            "rules": {"F": "F-F++F-F"},
            "angle": 60,
            "iterations": 4,
            "description": "Koch snowflake variant"
        }
    }

    # 🔒 Force-cast all iteration values to int
    for preset in presets.values():
        preset["iterations"] = int(preset.get("iterations", 4))

    return presets


def get_preset_categories():
    """
    Get presets organized by categories.
    
    Returns:
        dict: Dictionary mapping categories to lists of preset names
    """
    categories = {
        "Classic Fractals": [
            "Koch Curve", "Dragon Curve", "Sierpinski Triangle", 
            "Sierpinski Arrowhead", "Hilbert Curve", "Peano Curve"
        ],
        "Plant-like Structures": [
            "Barnsley Fern", "Simple Tree", "Binary Tree", "Fractal Plant"
        ],
        "Space-filling Curves": [
            "Hilbert Curve", "Peano Curve", "Gosper Island"
        ],
        "Complex Patterns": [
            "Pentaplexity", "32-Segment Curve", "Quadratic Koch", "Levy C Curve"
        ],
        "3D Structures": [
            "3D Tree", "3D Bush", "3D Hilbert"
        ],
        "Simple Patterns": [
            "Spiral", "Snowflake"
        ]
    }
    
    return categories


def get_preset_info(preset_name):
    """
    Get detailed information about a specific preset.
    
    Args:
        preset_name (str): Name of the preset
        
    Returns:
        dict: Preset information or None if not found
    """
    presets = get_presets()
    return presets.get(preset_name)


def get_recommended_iterations(preset_name):
    """
    Get recommended iteration count for a preset to balance detail and performance.
    
    Args:
        preset_name (str): Name of the preset
        
    Returns:
        int: Recommended iteration count
    """
    preset = get_preset_info(preset_name)
    if preset:
        return int(preset.get("iterations", 4))
    return 4


def validate_preset(preset_data):
    """
    Validate that a preset has all required fields.
    
    Args:
        preset_data (dict): Preset data to validate
        
    Returns:
        bool: True if valid, False otherwise
    """
    required_fields = ["axiom", "rules", "angle", "iterations"]
    
    if not isinstance(preset_data, dict):
        return False
    
    for field in required_fields:
        if field not in preset_data:
            return False
    
    if not isinstance(preset_data["axiom"], str):
        return False
    
    rules = preset_data["rules"]
    if not isinstance(rules, dict):
        return False
    
    for symbol, rule in rules.items():
        if not isinstance(symbol, str) or not isinstance(rule, str):
            return False
    
    if not isinstance(preset_data["angle"], (int, float)):
        return False
    
    if not isinstance(preset_data["iterations"], int) or preset_data["iterations"] < 0:
        return False
    
    return True
