
from ParticleSystem import ParticleSystem
from Repeller import Repeller

def setup():
    global ps, gravity, rp
    size(600, 600)
    ps = ParticleSystem(PVector(width/2, height/2))
    gravity = PVector(0, 0.1)
    rp = Repeller(PVector(mouseX, mouseY))
    
def draw():
    background(255)
    
    rp.update_origin(PVector(mouseX, mouseY))
    rp.display()
    
    ps.applyRepeller(rp)
    
    ps.applyForce(gravity)
    
    ps.addParticle()
    
    ps.update()
    
    
    
