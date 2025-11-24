
from Particle import Particle

class Repeller(object):
    def __init__(self, l):
        self.location = l.get()
        
        self.strength = 500
        
        self.r = 20
        
        
    def display(self):
        fill(0)
        ellipse(self.location.x, self.location.y, self.r, self.r)
        
    def repel(self, p):
        dir = PVector.sub(self.location,p.location)
        d = dir.mag()
        dir.normalize()
        
        f = -1*self.strength/(d*d)
        
        dir.mult(f)
        return dir
    
    def update_origin(self, o):
        self.location=o.get()
