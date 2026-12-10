import numpy
from point import Point

class Object:
    def __init__(points: list[Point]):
        self.points = points if points else []
