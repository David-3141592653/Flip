"""
There are many ways to "rotate" an nD object.
However, in order to flip an object's chirality, all we need are two axes:

Let x be an axis in the original nD space, and let t be the extra dimension axis.

Then, every point maintains its non x,t coordinates, 
and rotates its (x,t) coordinates around the origin.

Each rotation is visualized series of freeze-frames of the object rotated incrementally,
according to total rotation angle and the number of steps
"""

import numpy
from point import Point
from object import Object

class Rotation:
    def __init__(self, x: int, t: int, rotation_angle: float, num_steps: int):
        self.x = x # just the index of the first coord we are changing
        self.t = t
        self.angle = rotation_angle
        self.steps = num_steps
        self.angle_per_step = rotation_angle / num_steps
        self.step_matrix = np.rotation_matrix_2d(self.angle_per_step)

    def rotation_step(self, point: Point) -> Point: # returns new point with modified coords
        p = point.copy()

        x_t_coords = np.array([p.coords[x], p.coords[t]])
        new_x_t_coords = self.step_matrix @ x_t_coords
        p.coords[x], p.coords[t] = new_x_t_coords[0], new_x_t_coords[1]
        return p

    def rotation_step(self, obj: Object) -> Object:
        return Object([rotation_step(p) for p in obj.points])

    def rotation(self, obj: Object) -> list[Object]:
        objects = [obj]

        current_obj = obj
        for _ in range(num_steps):
            new_obj = rotation_step(current_obj)
            objects.append(new_obj)
            current_obj = new_obj

        return objects
        
