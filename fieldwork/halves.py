"""Chapter 2. Enumerate every track made with the nursery's travel limit."""
from math import gcd
from itertools import product

def track(n, v):
    return {(k*v[0]%n,k*v[1]%n) for k in range(n)}

def cross(u,v):
    return u[0]*v[1]-u[1]*v[0]

def possible():
    return [(a,b) for a,b in product(range(-3,4), repeat=2)
            if a*a+b*b<16 and gcd(a,b)==1]

def main():
    u,v=(3,2),(3,-2)
    for n in (3,4,8,5,9,16):
        a,b=track(n,u),track(n,v)
        print(n, 'shared',sorted(a&b), 'joint',len({((x+s)%n,(y+t)%n) for x,y in a for s,t in b}))
    assert track(8,u)&track(8,v)=={(0,0),(6,4),(4,0),(2,4)}
    candidates=[]
    for a,b in product(possible(),repeat=2):
        d=abs(cross(a,b))
        assert d<16
        for n in range(2,18):
            assert len(track(n,a)&track(n,b))==gcd(n,d)
        if (track(3,a)==track(3,b) and track(4,a)==track(4,b)
                and track(8,a)!=track(8,b)):
            candidates.append((a,b))
            assert d==12
            assert len(track(5,a)&track(5,b))==1
            assert len(track(9,a)&track(9,b))==3
    assert (u,v) in candidates
    print(len(candidates),'ordered signed pairs match. All give the same predictions.')
    # Outside the length limit the three tests alone cannot certify a fit.
    a,b=(1,0),(1,60)
    assert [len(track(n,a)&track(n,b)) for n in (3,4,8,5)]==[3,4,4,5]
if __name__=='__main__':
    main()
