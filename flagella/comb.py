"""Exact arithmetic for The missing tooth. Polynomials use ascending powers."""
from fractions import Fraction as F
from itertools import product

def value(f,x):
    return sum(c*x**i for i,c in enumerate(f))

def slope(f,x):
    return sum(i*c*x**(i-1) for i,c in enumerate(f) if i)

def read(f,p):
    return value(f,p)-p*slope(f,p)

def mul(f,g):
    h=[0]*(len(f)+len(g)-1)
    for i,a in enumerate(f):
        for j,b in enumerate(g):
            h[i+j]+=a*b
    return h

def double(p):
    return mul([-p,1],[-p,1])

for n in range(5):
    f=[0]*n+[1]
    print(n, read(f,-1), read(f,1))
for f in product(range(-5,6),repeat=3):
    assert read(f,-1)==read(f,1)==f[0]-f[2]
assert read([0,0,0,1],-1)==2 and read([0,0,0,1],1)==-2
assert read([1,0,1],-1)==0
for p in (-1,1):
    assert read(double(p),p)==0
    assert read(mul([p,1],double(p)),p)==0
    assert abs(read(mul([p,1],double(p)),-p))==4
    assert read([0,0,0,0,1],p)==-3
# For any two distinct sites construct a cubic with prescribed values and slopes.
def fit(p,q,a,b,c,d):
    h=q-p
    # coordinate t=(x-p)/h
    t=[-p/h,1/h]
    poly=[0]*4
    for coefficient in reversed([a,h*b,3*(c-a)-h*(2*b+d),2*(a-c)+h*(b+d)]):
        poly=mul(poly,t)[:4]
        poly[0]+=coefficient
    return poly

for p,q in product(map(F,range(-3,4)),repeat=2):
    if p==q: continue
    for targets in product((0,1),repeat=4):
        f=fit(p,q,*targets)
        assert (value(f,p),slope(f,p),value(f,q),slope(f,q))==targets
print('Quadratic ambiguity and independent cubic prescriptions verified.')

# A change of sensitivity need not change which point is silent.
p=F(-3,2)
h=double(p)
for a,b in product(range(-4,5),repeat=2):
    def response(f):
        return a*value(f,p)+b*slope(f,p)
    assert response(h)==response([0]+h)==0
    assert response([0]+double(-1))-p*response(double(-1))==b*value(double(-1),p)
assert value(double(-1),p)+slope(double(-1),p)==F(-3,4)
for p in (-1,1):
    assert read([0]*5+[1],p)==-4*p
print('Reeling and field exercise checked.')
