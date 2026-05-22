from graphviz import Digraph

class Value:
    def __init__(self, value, _children = (), _op='', label=""):
        self.value = value
        self._op = _op
        self.label = label
        self._prev = set(_children)
    def __repr__(self):
        return f"Value: {self.value}"
    def __add__(self, other):
        return Value(self.value + other.value, (self, other), "+")
    def __sub__(self, other):
        return Value(self.value - other.value, (self, other), "-")
    def __mul__(self, other):
        return Value(self.value * other.value,  (self, other), "*")



def trace(root):
    nodes, edges = set(), set()

    def build(v):
        if v not in nodes:
            nodes.add(v)
            for child in v._prev:
                edges.add((child, v))
                build(child)
    build(root)
    return nodes, edges

def draw_dot(root):
    dot = Digraph(format="svg", graph_attr={'rankdir': 'RL'})

    nodes, edges = trace(root)
    for n in nodes:
        uid = str(id(n))
        dot.node(name = uid, label="{%s | data %.4f}" % (n.label, n.value), shape='record')
        if n._op:
            dot.node(name = uid + n._op, label = n._op, shape='record')
            dot.edge(uid + n._op, uid)


    for n1, n2 in edges:
        dot.edge(str(id(n1)), str(id(n2)) + n2._op)

    return dot


a = Value(2, label="a")
b = Value(3, label="b")
c = Value(10, label="c")

d = a*b + c
d.label = "d"
f = Value(6)
f.label = "f"
L = d + f
L.label = "L"

draw_dot(L)