import math

def haversine(a,b):
    R=6371008.8
    p1=math.radians(a[0]); p2=math.radians(b[0])
    dphi=math.radians(b[0]-a[0]); dl=math.radians(b[1]-a[1])
    x=math.sin(dphi/2)**2+math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2
    return 2*R*math.asin(math.sqrt(x))

def cumulative_distance(coords):
    d=[0.0]
    for i in range(1,len(coords)):
        d.append(d[-1]+haversine(coords[i-1], coords[i]))
    return [x/1000 for x in d]  # km
