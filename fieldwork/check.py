"""Chapter 1. Run with python3 fieldwork/check.py. Standard library only."""
from fractions import Fraction as F
from itertools import combinations, product, permutations, combinations_with_replacement
from math import log

# One normalized component. Divide through by log(11), then work exactly.
def shared(lo, hi, start, end, k=2):
    n = 11**k
    x, y = max(F(lo), F(start)/n), min(F(hi), F(end)/n)
    return (1/x - 1/y)/n if x < y else F(0)

a,b=F(1),F(3,2)
def length(x,y): return shared(a,b,x*121,y*121)
full=length(a,b)
assert full==F(1,363)
assert [shared(a,b,121,121*b,k) for k in range(1,5)]==[0,full,0,0]
assert 11**3 > 121*b and 5 > 2*log(11)
assert length(a,F(5,4))/full==F(3,5)
assert length(a,F(6,5))/full==F(1,2)
assert length(F(6,5),b)/full==F(1,2)
def mark(fraction): return 1/(1-fraction/3)
print('Single component',full,'times log 11 =',float(full)*log(11))
for n in (2,3,4):
    edges=[mark(F(i,n)) for i in range(n+1)]
    assert all(length(x,y)==full/n for x,y in zip(edges,edges[1:]))
    print(n,'equal portions',*(str(x) for x in edges))

# Pairwise scores on three lines in a plane. Compute dimension by determinants.
lines=[(1,0),(0,1),(1,1)]
def rank(v):
    return 2 if any(x*t!=y*s for (x,y),(s,t) in combinations(v,2)) else int(any(x or y for x,y in v))
def pair_law(v,w):
    both=F(2-rank([v,w]),2)
    return (both,F(1,2)-both,F(1,2)-both,both)
for v,w in combinations(lines,2):
    assert pair_law(v,w)==(0,F(1,2),F(1,2),0)
assert rank(lines)==2 and pair_law(lines[0],lines[0])==(F(1,2),0,0,F(1,2))
# Any joint distribution is a mixture of the following eight rows.
for r in product((0,1),repeat=3):
    assert sum(r)<=1+sum(x*y for x,y in combinations(r,2))
    assert not all(x!=y for x,y in combinations(r,2))
# Sharp 1/6 lower bound on some pair's double-positive probability.
rows=[r for r in product((0,1),repeat=3) if 0<sum(r)<3]
assert all(sum(r[i] for r in rows)==3 for i in range(3))
assert all(sum(r[i]*r[j] for r in rows)==1 for i,j in combinations(range(3),2))
# Fictional feeding rule. Each animal needs 2/3 of one full channel.
def meals(edges, pairs):
    return [sum(length(x,y)/full for x,y,p in zip(edges,edges[1:],pairs) if name in p) for name in 'ABC']
cuts=[a,F(9,8),F(9,7),b]
pairs=['AB','AC','BC']
assert meals(cuts,pairs)==[F(2,3)]*3
print('Ruler thirds',meals([a,F(7,6),F(4,3),b],pairs))
print('Actual thirds',meals(cuts,pairs))
# A damaged lower edge. Only the remaining interval contributes.
lo=F(9,8)
assert length(lo,b)==full*F(2,3)
assert 2/(1/lo+1/b)==F(9,7)

# Enumerate assignments of a pair to each of three equal strips.
# Every child must feed twice, and each pair must span the plane.
def schedules(brood):
    choices=[ij for ij in combinations(range(3),2)
             if rank([lines[brood[i]] for i in ij])==2]
    return [s for s in product(choices,repeat=3)
            if all(sum(i in pair for pair in s)==2 for i in range(3))]
outcomes={}
for family in product(range(3),repeat=3):
    count=len(schedules(family))
    assert count==(6 if len(set(family))==3 else 0)
    outcomes[count]=outcomes.get(count,0)+1
print('Schedules per ordered family and counts',outcomes)
left,right=(0,0,1),(2,2,1)
works=[]
for i,j in product(range(3),repeat=2):
    l,r=list(left),list(right)
    l[i],r[j]=r[j],l[i]
    if schedules(l) and schedules(r):
        works.append((i,j))
assert works==[(0,0),(0,1),(1,0),(1,1)]
print('Successful exchanges out of nine',works)

# Alternate opening. Each gap is the part from which a child is excluded.
# A completely packed nursery feeds each child on two equal shares.
assert set(tuple(meals(cuts,p)) for p in permutations(pairs))=={(F(2,3),)*3}
# First cut at 7/6 leaves one child short even with the rest to itself.
assert length(F(7,6),b)/full==F(4,7)
assert length(a,F(7,6))/full==F(3,7)
# At 5/4 the full patch is divided into 3/5 and 2/5.
# At 6/5 a missing low strip ends exactly halfway across the food.
for x,ticks in [(a,9),(F(9,8),8),(F(6,5),F(15,2)),(F(5,4),F(36,5)),(F(9,7),7),(b,6)]:
    assert 9/x==ticks and length(x,b)/full==(F(ticks)-6)/3
print('Alternate opening verified.')
# Weigh by exclusion. Total work on a patch equals two full solo rates.
ruler=[a,F(7,6),F(4,3),b]
eaten=[21*x for x in meals(ruler,pairs)]
assert eaten==[F(63,4),F(57,4),12]
assert [21-x for x in reversed(eaten)]==[9,F(27,4),F(21,4)]
assert [21*x for x in meals(ruler,['AC','AB','BC'])]==[F(63,4),12,F(57,4)]
# Which neighbors could part with one diagonal, take a window and succeed?
possible=[]
for brood in combinations_with_replacement(range(3),3):
    if 2 in brood:
        after=list(brood)
        after[after.index(2)]=0
        if schedules(after):
            possible.append(brood)
assert possible==[(1,2,2)]
print('Neighbor prediction verified',possible)
