"""
2D Turtle Graphics for L-systems.
Implements classic ops: F, f, +, -, |, [, ].
"""

import math

class TurtleGraphics2D:
    def __init__(self, start_x=0.0, start_y=0.0, start_angle=0.0,
                 angle_deg=90.0, step_size=10.0):
        self.start_x = float(start_x)
        self.start_y = float(start_y)
        self.start_angle = math.radians(start_angle)
        self.angle_increment = math.radians(angle_deg)
        self.step_size = float(step_size)

        self.x = self.start_x
        self.y = self.start_y
        self.angle = self.start_angle
        self.pen_down = True

        self.state_stack = []
        self.path = []

    def reset(self):
        self.x = self.start_x
        self.y = self.start_y
        self.angle = self.start_angle
        self.pen_down = True
        self.state_stack.clear()
        self.path.clear()

    def save_state(self):
        self.state_stack.append((self.x, self.y, self.angle, self.pen_down))

    def restore_state(self):
        if self.state_stack:
            self.x, self.y, self.angle, self.pen_down = self.state_stack.pop()

    def pen_up(self): self.pen_down = False
    def pen_down_cmd(self): self.pen_down = True

    def move_forward(self, draw=True):
        new_x = self.x + self.step_size * math.cos(self.angle)
        new_y = self.y + self.step_size * math.sin(self.angle)
        if draw and self.pen_down:
            self.path.append((self.x, self.y))
            self.path.append((new_x, new_y))
        self.x, self.y = new_x, new_y

    def turn_right(self): self.angle -= self.angle_increment
    def turn_left(self): self.angle += self.angle_increment
    def turn_around(self): self.angle += math.pi

    def process_command(self, c: str):
        if c == "F": self.move_forward(True)
        elif c == "f": self.move_forward(False)
        elif c == "+": self.turn_right()
        elif c == "-": self.turn_left()
        elif c == "|": self.turn_around()
        elif c == "[": self.save_state()
        elif c == "]": self.restore_state()
        # ignore unknown

    def draw(self, command_string: str):
        self.reset()
        for c in command_string: self.process_command(c)
        return list(self.path)

    def get_bounds(self, command_string: str):
        self.reset()
        min_x = max_x = self.x
        min_y = max_y = self.y
        for c in command_string:
            self.process_command(c)
            min_x, max_x = min(min_x,self.x), max(max_x,self.x)
            min_y, max_y = min(min_y,self.y), max(max_y,self.y)
        return (min_x,min_y,max_x,max_y)

    def get_info(self):
        return {
            "position": (self.x, self.y),
            "angle_degrees": math.degrees(self.angle),
            "pen_down": self.pen_down,
            "stack_depth": len(self.state_stack),
            "path_length": len(self.path),
        }
