import networkx as nx
from networkx.algorithms import isomorphism
from itertools import product

anchor = dict(zip(range(1, 4), (47+30j, 29+59j, 56+35j)))
G = nx.Graph()

input = open('input.txt').readlines()
lines = [(l, r.split(',')) for l, r in map(lambda x: x.strip().split('-'), input)]
G.add_edges_from((n, i) for n, a in lines for i in a)
print(max(G, key=(nx.betweenness_centrality(G)).__getitem__)) # part 1

dim = int(len(G)**.5)
GM = isomorphism.GraphMatcher(G, nx.grid_2d_graph(dim, dim)) # find isomorphic grid graph
if not GM.is_isomorphic(): raise ValueError
one, two, tre, y26 = map(lambda x: complex(*x), (GM.mapping[k] for k in
                                                 ['1', '2', '3', '2026']))
transpose = anchor[1] - one
m1 = lambda x, c: (x + transpose - anchor[1]) * c + anchor[1]
m2 = lambda x, c: (x + transpose - anchor[1]).conjugate() * c + anchor[1]

for f, i in product((m1, m2), range(4)):
    if f(two, 1j**i) in anchor.values() and f(tre, 1j**i) in anchor.values():
        print(int((sol:= f(y26, 1j**i)).real), int(sol.imag), sep=',')