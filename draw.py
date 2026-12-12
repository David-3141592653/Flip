"""
Graphs an object (2D or 3D) -
We assume all axes are of space --> we just visualize all the points on the same graph
"""

class Graph:
    def __init__(self, obj: Object, num_dim: int):
        self.obj = obj 
        assert(num_dim == 2 or num_dim == 3)
        self.num_dim = num_dim

    def graph_2(self):
        pass

    def graph_3(self):
        pass

    def graph(self):
        if self.num_dim == 2:
            self.graph_2
        else:
            self.graph_3
