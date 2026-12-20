"""Exact tests for The third mouth. The nesting and feeding rules are fictional."""
from fractions import Fraction as F
from itertools import permutations, combinations

# Normalize the common component by log(11)/363. BSD Lemma 3.87.
def length(i,j,a=F(1),b=F(3,2)):
    assert i < j
    return (1/a-1/b)*363/11**j
edges={'AB':(0,1),'BC':(1,2),'AC':(0,2)}
assert [length(*edge) for edge in edges.values()]==[11,1,1]
assert length(0,2,b=F(6,5))==F(1,2)
assert length(0,2,b=F(5,4))==F(3,5)
assert length(0,2,F(9,8),F(9,7))==F(1,3)

# Three counters have a shared last component. The first two share ten more.
# An accepted agreement joins two accounts in each common component.
def settle(order):
    groups={s:{s} for s in 'ABC'}
    paid={}
    for pair in order:
        a,b=pair
        fresh=groups[a]!=groups[b]
        paid[pair]=int(fresh)+10*(pair=='AB')
        for key in groups[a]|groups[b]:
            groups[key]=groups[a]|groups[b]
    return paid

for order in permutations(edges):
    paid=settle(order)
    print(*order,paid)
    assert sum(paid.values())==12
    assert paid[order[-1]]==length(*edges[order[-1]])-1
for pair in combinations(edges,2):
    assert all(settle(pair)[p]==length(*edges[p]) for p in pair)
# omitting the living middle animal leaves the end-to-end contact intact.
assert settle(['AC'])['AC']==1
for slots in range(2,9):
    assert len({(a,b,c) for a in range(slots) for b in range(slots)
                for c in range(slots) if a==b==c})==slots
print('All checks passed.')
