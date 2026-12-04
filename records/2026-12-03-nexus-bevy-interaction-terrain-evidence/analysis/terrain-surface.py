"""Distances to the actual piecewise-linear terrain emitted by the upstream constructor."""
import math

def sub(a,b):return tuple(x-y for x,y in zip(a,b,strict=True))
def dot(a,b):return sum(x*y for x,y in zip(a,b,strict=True))
def shift(a,b,k):return tuple(x+k*y for x,y in zip(a,b,strict=True))
def dist2(a,b):return sum((x-y)**2 for x,y in zip(a,b,strict=True))
def segment_sq(p,a,b):
    ab=sub(b,a); den=dot(ab,ab)
    if den==0:return dist2(p,a)
    return dist2(p,shift(a,ab,max(0.,min(1.,dot(sub(p,a),ab)/den))))
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def triangle_sq(p,a,b,c):
    u,v=sub(b,a),sub(c,a);n=cross(u,v);den=dot(n,n)
    if den>0:
        w=sub(p,a); q=shift(p,n,-dot(w,n)/den)
        # Interior includes the edges. The cross products all face the same way.
        if min(dot(cross(sub(y,x),sub(q,x)),n) for x,y in ((a,b),(b,c),(c,a)))>=-1e-12:
            return dot(w,n)**2/den
    return min(segment_sq(p,a,b),segment_sq(p,b,c),segment_sq(p,c,a))
def height(p,faces):
    if len(p)==2:
        for a,b in faces:
            if min(a[0],b[0])-1e-8<=p[0]<=max(a[0],b[0])+1e-8 and a[0]!=b[0]:
                return a[1]+(b[1]-a[1])*(p[0]-a[0])/(b[0]-a[0])
    else:
        x,_,z=p
        for a,b,c in faces:
            ux,uz=b[0]-a[0],b[2]-a[2];vx,vz=c[0]-a[0],c[2]-a[2]
            d=ux*vz-uz*vx
            if abs(d)<1e-12:continue
            dx,dz=x-a[0],z-a[2];s=(dx*vz-dz*vx)/d;t=(ux*dz-uz*dx)/d
            if min(s,t,1-s-t)>=-1e-7:return a[1]+s*(b[1]-a[1])+t*(c[1]-a[1])
    return None
def surface_sample(p,faces,ball=False):
    y=height(p,faces)
    if y is None:return dict(height_m=None,vertical_m=None,surface_distance_m=None,ball_clearance_m=None)
    vertical=p[1]-y
    if not ball:return dict(height_m=y,vertical_m=vertical)
    kernel=triangle_sq if len(p)==3 else segment_sq
    sd=math.copysign(math.sqrt(min(kernel(p,*f) for f in faces)),vertical)
    skin=.4 if len(p)==2 else 0.0 # Nexus shapes::POLYLINE_THICKNESS, a capsule radius for each segment.
    return dict(height_m=y,vertical_m=vertical,surface_distance_m=sd,ball_to_core_m=sd-.5,skin_radius_m=skin,ball_clearance_m=sd-.5-skin)
def prepare(g):
    points=g['vertices']
    return [tuple(points[i] for i in face) for face in g['indices']]
