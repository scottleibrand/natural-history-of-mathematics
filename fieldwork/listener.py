"""Finite analogue of averaging in the BSD manuscript, §2. Python 3."""
from itertools import product
from fractions import Fraction as F

def clip(x, radius):
    return max(-radius, min(x, radius))

def jaw(a,b,left,right):
    return clip(a,left)*clip(b,right)

def reversible(a,b,left,right):
    return F(jaw(a,b,left,right)+jaw(a,b,right,left),2)

def independent(a,b,left,right):
    return F(sum(jaw(a,b,i,j) for i,j in product((left,right),repeat=2)),4)

for p in (7,11):
    n=1+sum((y*y-x**3+x)%p==0 for x,y in product(range(p),repeat=2))
    assert n==p+1
    print(p,n,'points including infinity')

# Equal marginal distributions are unnecessary for the pointwise identity.
for a,b in product(range(-4,5),repeat=2):
    for l,r in product(range(1,5),repeat=2):
        for read in (reversible,independent):
            assert read(a,b,l,r)+read(b,-a,l,r)==0
print('Unequal jaws, forward readings',jaw(3,1,1,3),jaw(1,-3,1,3))
assert (reversible(3,1,1,3),reversible(1,-3,1,3))==(2,-2)

# Prey contributes a constant. Seven can change freely between rows,
# eleven between columns. The device hears only their sum plus prey.
def square(x,y,z,w,prey):
    return [prey+x+z,prey-x+w,prey+y-z,prey-y-w]
for data in product(range(-3,4),repeat=5):
    assert sum(square(*data))==4*data[-1]
print('Addresses 1, 7, 11, 77',square(2,1,2,1,0),square(2,1,2,1,1))
# A single steady measurement missed. Can three sites with fixed weights
# suffice for arbitrary amplitudes? Each signed edge must balance.
for weights in product(range(-3,4),repeat=4):
    def response(d):
        return sum(a*b for a,b in zip(weights,square(*d,0)))
    if all(response([int(i==j) for i in range(4)])==0 for j in range(4)):
        assert len(set(weights))==1
print('All finite checks passed.')
