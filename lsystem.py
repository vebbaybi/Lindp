"""
L-System (Lindenmayer System) implementation for fractal generation.
Supports classic deterministic L-systems (D0L) with safe iteration control.
"""

class LSystem:
    """
    A class to represent and generate L-System strings.

    Components:
    - axiom (initial string)
    - production rules (symbol → replacement string)
    """

    def __init__(self, axiom: str, rules: dict, max_length: int = 1_000_000):
        """
        Initialize the L-System.

        Args:
            axiom (str): The initial axiom
            rules (dict): Dictionary mapping symbols to replacements
            max_length (int): Safety cap on generated string length
        """
        self.axiom = axiom
        self.rules = rules
        self.max_length = max_length
        self.validate_rules()

    # ------------------- Validation -------------------

    def validate_rules(self):
        """Validate axiom and rules schema."""
        if not isinstance(self.axiom, str):
            raise ValueError("Axiom must be a string")

        if not isinstance(self.rules, dict):
            raise ValueError("Rules must be a dictionary")

        for symbol, rule in self.rules.items():
            if not isinstance(symbol, str) or len(symbol) != 1:
                raise ValueError(f"Invalid rule key {symbol!r}: must be single character string")
            if not isinstance(rule, str):
                raise ValueError(f"Invalid rule value {rule!r}: must be a string")

    # ------------------- Core Engine -------------------

    def apply_rules(self, string: str) -> str:
        """Apply production rules to a string once."""
        return "".join(self.rules.get(ch, ch) for ch in string)

    def generate(self, iterations: int) -> str:
        """
        Generate final string after N iterations.

        Args:
            iterations (int): number of rewrites
        """
        if iterations < 0:
            raise ValueError("Iterations must be non-negative")

        s = self.axiom
        for i in range(iterations):
            s = self.apply_rules(s)
            if len(s) > self.max_length:
                raise ValueError(
                    f"Generated string exceeded safety limit at iteration {i+1} "
                    f"(len={len(s)} > {self.max_length})"
                )
        return s

    def get_generation_info(self, iterations: int):
        """
        Return info per iteration step.

        Returns list of dicts with iteration index, string, and length.
        """
        info = []
        s = self.axiom
        info.append({"iteration": 0, "string": s, "length": len(s)})

        for i in range(iterations):
            s = self.apply_rules(s)
            info.append({"iteration": i+1, "string": s, "length": len(s)})
            if len(s) > self.max_length:
                break
        return info

    # ------------------- Introspection -------------------

    def __str__(self):
        return f"LSystem(axiom={self.axiom!r}, rules={self.rules})"

    def __repr__(self):
        return f"<LSystem axiom={self.axiom!r} rules={self.rules} max_length={self.max_length}>"

# ------------------- Utilities -------------------

def create_koch_curve():
    """Koch curve L-system (quadratic variant)."""
    return LSystem("F", {"F": "F+F-F-F+F"})

def create_dragon_curve():
    """Heighway dragon L-system."""
    return LSystem("FX", {"X": "X+YF+", "Y": "-FX-Y"})

def create_sierpinski_triangle():
    """Sierpinski triangle L-system."""
    return LSystem("F-G-G", {"F": "F-G+F+G-F", "G": "GG"})

def create_barnsley_fern():
    """Barnsley fern L-system."""
    return LSystem("X", {"X": "F+[[X]-X]-F[-FX]+X", "F": "FF"})

def create_simple_tree():
    """Simple branching tree L-system."""
    return LSystem("F", {"F": "F[+F]F[-F]F"})
