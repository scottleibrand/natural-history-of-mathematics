"""An exact finite model of the two-flagellum experiment. No biological data."""
from fractions import Fraction as F
from collections import Counter
from itertools import product

def ring(a,b,c):
    # Directions (1,0) and (c, sqrt(1-c*c)), specialized to c=-1,0,1.
    assert c in (-1,0,1)
    return (a+b*c)**2+(b*(1-abs(c)))**2

def average(values):
    values=list(values)
    return F(sum(values),len(values))

def cross(c):
    return F(ring(1,1,c)-ring(1,0,c)-ring(0,1,c),2)

routine=[1,-1]*100
all_meals=[1,-1]*90+[0]*20
orthogonal=[0]*200
for c in (-1,0,1):
    assert cross(c)==c
    assert ring(1,-1,c)==4-ring(1,1,c)
    assert ring(1,-c,c)==1-c*c
for a,b in product(range(-4,5),repeat=2):
    for trials in (routine,all_meals,orthogonal):
        assert average(ring(a,b,c) for c in trials)==a*a+b*b
for trials,expected in [(routine,1),(all_meals,F(9,10)),(orthogonal,0)]:
    m2=average(cross(c)**2 for c in trials)
    assert m2==expected
    assert average((ring(1,1,c)-2)**2 for c in trials)==4*m2
    assert sum(c==0 for c in trials)>=len(trials)*(1-m2)
    print(Counter(ring(1,1,c) for c in trials),'second moment',m2)
# Many contrasts can yield the same 9/10 second moment.
# In a plane use response (3/sqrt(10), 1/sqrt(10)) or its mirror.
# Every state then has rank two. Exact squared components are 9/10 and 1/10.
assert F(9,10)+F(1,10)==1
print('All checks passed.')
