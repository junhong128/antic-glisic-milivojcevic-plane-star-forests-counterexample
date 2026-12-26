"""Integer checks of every edge and every potential crossing. No optimizer required."""
from collections import Counter
from itertools import combinations
P=list(enumerate([0,-1436,-1609,-1903,-1692,-2119,-2792,-3065,-3388,-3673,-14374,-4233,0]))
# Each block starts with the center. a,b,c denote 10,11,12.
layers=['036a 1279b 845c','702345 6189b ca','b058c 4123 a679','905bc 3128a 647','c01236 a45b 978','807a 51236 49bc','2069 18a b37 54c','0145 28ab 369 7c']
def det(a,b,c):
    (x,y),(s,t),(u,v)=a,b,c
    return (s-x)*(v-y)-(u-x)*(t-y)
def cert(P,rows,k):
    assert all(det(*t) for t in combinations(P,3))
    total=Counter(); allcenters=Counter(); pairs=0
    for row in rows:
        blocks=[[int(ch,16) for ch in w] for w in row.split()]
        assert 1<=len(blocks)<=k and min(map(len,blocks))>=2
        assert sorted(sum(blocks,[]))==list(range(len(P)))
        edges=[]
        for star in blocks:
            allcenters[star[0]]+=1
            edges.extend((star[0],j) for j in star[1:])
        for x,y in combinations(edges,2):
            pairs+=1
            if set(x)&set(y):continue
            a,b,c,d=[P[j] for j in x+y]
            assert det(a,b,c)*det(a,b,d)>0 or det(c,d,a)*det(c,d,b)>0
        total.update(tuple(sorted(x)) for x in edges)
    assert total==Counter(combinations(range(len(P)),2))
    assert (k+1)*len(P)>2*k*len(rows)
    print('points',len(P),'forests',len(rows),'k',k,'edges',len(total),'pairs',pairs,'min determinant',min(abs(det(*t)) for t in combinations(P,3)))
    print('centers',sorted(allcenters.items()))
    return allcenters
if __name__=='__main__':
    for pts,ls in [(P,layers[:-1]),(P,layers+[layers[0]]),([(j,j*j) for j in range(13)],layers)]:
        try:cert(pts,ls,4)
        except AssertionError:pass
        else:raise AssertionError('missed invalid control')
    assert set(cert(P,layers,4))==set(range(13))
