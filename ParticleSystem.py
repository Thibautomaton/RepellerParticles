
from Particle import Particle, RectParticle, WakyParticle

class ParticleSystem(object):
    def __init__(self, origin):
        self.origin = origin.get()
        
        self.particles = []
        
    def addParticle(self):
        r = random(1)
        if r<0.3:
            self.particles.append(Particle(self.origin))
        elif r<0.6:
            self.particles.append(RectParticle(self.origin))
        else:
            self.particles.append(WakyParticle(self.origin))
        
        
    def update(self):
        for p in self.particles:
            p.run()
            
        self.particles = [p for p in self.particles if not p.isDead()]
            
    def applyForce(self, force):
        f = force.get()
        for p in self.particles:
            p.applyForce(f)
            
    def applyRepeller(self, repeller):
        for p in self.particles:
            f = repeller.repel(p)
            p.applyForce(f)
            
            
        
