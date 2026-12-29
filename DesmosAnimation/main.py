import numpy as np

class Point:
    def __init__(self,x,y):
        self.x = x
        self.y = y

    
    def __add__(self,other):
        return Point(self.x+other.x,self.y+other.y)
    
    def __sub__(self,other):
        return Point(self.x-other.x,self.y-other.y)
    
    def __mul__(self,other):
        return Point(self.x*other,self.y*other)
    
    def __rmul__(self,other):
        return Point(self.x*other,self.y*other)
    
    def norm(self):
        return np.sqrt(self.x**2 + self.y**2)

class Line:
    def __init__(self,p0,p1):
        self.p0 = p0
        self.p1 = p1
        self.length = (p1-p0).norm()
    def at_t(self,t):
        return self.p0 * (1-t) + self.p1 * (t)

class Arc:
    def __init__(self,p0,p1,p2):
        self.p0 = p0
        self.p1 = p1
        self.p2 = p2
        
        A1 = (p0.x - p1.x)/2
        B1 = (p0.y - p1.y)/2
        C1 = (p0.x * p0.x + p0.y * p0.y - p1.x * p1.x  - p1.y * p1.y )/4
        A2 = (p2.x - p1.x)/2
        B2 = (p2.y - p1.y)/2
        C2 = (p2.x * p2.x + p2.y * p2.y - p1.x * p1.x  - p1.y * p1.y )/4
        G = A1 * B2 - A2 * B1
        
        if(G==0): raise ZeroDivisionError
        
        self.centerx = (B2*C1 - B1 * C2) / G
        self.centery = (C2 * A1 - A2*C1) / G
        self.center = Point(self.centerx,self.centery)
        self.radius = (self.center-p0).norm()
        
        self.theta0 = np.atan2(p0.y - self.center.y, p0.x - self.center.x)
        self.theta1 = np.atan2(p1.y - self.center.y, p1.x - self.center.x)
        self.theta2 = np.atan2(p2.y - self.center.y, p2.x - self.center.x)

        self.dir = self.getdirection()
        self.delta = self.getdelta()

        self.length = self.delta * self.radius

    def getdirection(self):
        theta0, theta1, theta2 = self.theta0, self.theta1, self.theta2

        # CCW without wrap
        if theta0 < theta2 and theta0 < theta1 < theta2:
            return +1

        # CCW with wrap across -pi/pi
        if theta0 > theta2 and (theta1 > theta0 or theta1 < theta2):
            return +1

        return -1
    
    def getdelta(self):
        theta0, theta1, theta2 = self.theta0, self.theta1, self.theta2

        
        if self.dir == +1:
            dtheta = theta2 - theta0
            if(dtheta < 0): dtheta += 2*np.pi
            return dtheta
        
        if self.dir == -1:
            dtheta = theta0 - theta2 
            if dtheta < 0: dtheta += 2*np.pi
            return dtheta

    def at_t(self,t):
        angle = self.theta0 + t * self.dir * self.delta
        return self.center + Point(self.radius * np.cos(angle) , self.radius * np.sin(angle))
    

class Diagram:
    def __init__(self,geos):
        self.parts = geos
        self.totallen = self.totallength() 

    def totallength(self):
        len = 0
        for x in self.parts:
            len += x.length
        return len
    
    def samplepoints(self,number):
        delta = self.totallen/number
        samples = []
        j = 0
        curlen = self.parts[0].length
        n = len(self.parts)
        i=0
        while(i<number):
            if(i*delta < curlen):
                par = (i*delta - (curlen-self.parts[j].length))/self.parts[j].length
                samples.append(self.parts[j].at_t(par))
                i += 1
            else:
                j += 1
                if(j==n): break
                curlen += self.parts[j].length
        return samples



def Linereturner(points):
    n = len(points)
    arr = []
    for i in range(n-1):
        arr.append(Line(points[i],points[i+1]))
    return arr
