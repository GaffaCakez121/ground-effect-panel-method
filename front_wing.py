"""Reproduce the idealised front-wing study with Python and NumPy."""
import numpy as np

def wing(gap,angle,n):
    # Unit chord, positive aft slope gives negative lift. Opposite circulation below the road.
    a=np.radians(angle)
    tangent=np.array([np.cos(a),np.sin(a)])
    vortices=((np.arange(n)+.25)/n)[:,None]*tangent+[0,gap]
    targets=vortices+tangent*.5/n
    def induced(points):
        delta=targets[:,None,:]-points
        return (delta@tangent)/(2*np.pi*np.sum(delta**2,axis=2))
    matrix=induced(vortices)-induced(vortices*[1,-1])
    gamma=np.linalg.solve(matrix,np.full(n,np.sin(a)))
    return 2*gamma.sum()
gaps=[.1,.15,.2,.25,.3,.4,.5,.6,.8,1,1.5,2]
sweep=[[g]+[wing(g,a,160) for a in (2,4,6)] for g in gaps]
print('wing',sweep[0],sweep[5],sweep[-1],wing(.1,4,320),wing(10000,4,160),2*np.pi*np.sin(np.radians(4)))
assert abs(wing(10000,4,160)-2*np.pi*np.sin(np.radians(4)))<1e-6
assert wing(.1,0,80)==0

for gap, *loads in sweep:
    print(f"{gap:.2f}", *[round(load,5) for load in loads])
