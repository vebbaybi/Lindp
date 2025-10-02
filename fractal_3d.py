"""
3D Turtle Graphics for L-system fractals.
Implements full 3D interpreter with heading, left, up vectors.
"""

import math
import numpy as np

class Fractal3D:
    """
    3D turtle graphics interpreter for L-systems.
    Maintains position (x,y,z) and orientation (H,L,U).
    """

    def __init__(self, start_x=0.0, start_y=0.0, start_z=0.0,
                 angle_deg=25.0, step_size=1.0):
        self.start_x = float(start_x)
        self.start_y = float(start_y)
        self.start_z = float(start_z)
        self.angle_increment = math.radians(angle_deg)
        self.step_size = float(step_size)
        self.reset()

    # ------------------ State ------------------

    def reset(self):
        self.x = self.start_x
        self.y = self.start_y
        self.z = self.start_z

        # Right-handed system: H=heading, L=left, U=up
        self.H = np.array([1.0, 0.0, 0.0])
        self.L = np.array([0.0, 1.0, 0.0])
        self.U = np.array([0.0, 0.0, 1.0])

        self.pen_down = True
        self.state_stack = []
        self.path = []

    def save_state(self):
        self.state_stack.append({
            "pos": np.array([self.x, self.y, self.z]),
            "H": self.H.copy(),
            "L": self.L.copy(),
            "U": self.U.copy(),
            "pen_down": self.pen_down
        })

    def restore_state(self):
        if self.state_stack:
            s = self.state_stack.pop()
            self.x, self.y, self.z = s["pos"]
            self.H, self.L, self.U = s["H"], s["L"], s["U"]
            self.pen_down = s["pen_down"]

    # ------------------ Movement ------------------

    def move_forward(self, draw=True):
        new_pos = np.array([self.x, self.y, self.z]) + self.step_size * self.H
        if draw and self.pen_down:
            self.path.append((self.x, self.y, self.z))
            self.path.append(tuple(new_pos))
        self.x, self.y, self.z = new_pos

    def rotate_around_axis(self, axis, angle):
        axis = axis / np.linalg.norm(axis)
        cos_a, sin_a = math.cos(angle), math.sin(angle)
        for name in ("H","L","U"):
            v = getattr(self,name)
            v_rot = (v*cos_a + np.cross(axis,v)*sin_a + axis*np.dot(axis,v)*(1-cos_a))
            setattr(self,name, v_rot/np.linalg.norm(v_rot))

    # ------------------ Rotations ------------------

    def turn_right(self): self.rotate_around_axis(self.U, -self.angle_increment)
    def turn_left(self):  self.rotate_around_axis(self.U,  self.angle_increment)
    def pitch_down(self): self.rotate_around_axis(self.L, -self.angle_increment)
    def pitch_up(self):   self.rotate_around_axis(self.L,  self.angle_increment)
    def roll_left(self):  self.rotate_around_axis(self.H,  self.angle_increment)
    def roll_right(self): self.rotate_around_axis(self.H, -self.angle_increment)
    def turn_around(self): self.rotate_around_axis(self.U, math.pi)

    # ------------------ Command Processing ------------------

    def process_command(self, c: str):
        """
        Interpret single L-system 3D command.
        """
        if c == "F": self.move_forward(True)
        elif c == "f": self.move_forward(False)
        elif c == "+": self.turn_right()
        elif c == "-": self.turn_left()
        elif c == "&": self.pitch_down()
        elif c == "^": self.pitch_up()
        elif c == "\\": self.roll_left()
        elif c == "/": self.roll_right()
        elif c == "|": self.turn_around()
        elif c == "[": self.save_state()
        elif c == "]": self.restore_state()
        # ignore unknowns

    # ------------------ Execution ------------------

    def generate_3d(self, command_string: str):
        """
        Run command string and return list of (x,y,z) points.
        """
        self.reset()
        for c in command_string:
            self.process_command(c)
        return [tuple(p) for p in self.path]

    def get_bounds_3d(self, command_string: str):
        """
        Compute bounding box (min_x,min_y,min_z,max_x,max_y,max_z).
        """
        self.reset()
        min_x=max_x=self.x
        min_y=max_y=self.y
        min_z=max_z=self.z
        for c in command_string:
            self.process_command(c)
            min_x, max_x = min(min_x,self.x), max(max_x,self.x)
            min_y, max_y = min(min_y,self.y), max(max_y,self.y)
            min_z, max_z = min(min_z,self.z), max(max_z,self.z)
        return (min_x,min_y,min_z,max_x,max_y,max_z)

    def get_info(self):
        return {
            "position": (self.x,self.y,self.z),
            "heading": self.H.tolist(),
            "left": self.L.tolist(),
            "up": self.U.tolist(),
            "pen_down": self.pen_down,
            "stack_depth": len(self.state_stack),
            "path_length": len(self.path)
        }
