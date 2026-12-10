"""
An axis of rotation.
defined by a point and a list of directions (mx+b) -
the number of directions is the SIZE of the axis

Important because in n-D, you rotate around an axis of dimension n-2.

both are vectors.
"""

import numpy
from point import Point

# ==================================================
# AXIS
# ==================================================

class Axis:
    def __init__(self, b: np.ndarray, slopes: list[np.ndarray]):
        self.slopes = slopes # REQUIREMENT: set these to be linearly independent
        self.b = b
        self.M = np.column_stack(slopes)
    
    # returns closest point on the axis to a target coord (pass in coord, not point, for efficiency)
    def closest_coord_to(c: np.ndarray) -> Point:
        loc = self.b 
        for m in slopes:
            loc += (np.dot(c - b, m) / np.dot(m, m)) * m
        return loc

# ==================================================
# ROTATIONAL TRAJECTORY
# ==================================================

"""
Defines a list of coord locations in a circle that describes the motion of a point rotated around an axis
"""

