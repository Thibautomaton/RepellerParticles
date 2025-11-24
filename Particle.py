class Particle(object):
    def __init__(self, l):
        self.location = l.get()
        
        self.velocity = PVector(random(-2, 2),random(0, 2))
        self.acceleration = PVector(0,0)
        
        self.mass = 5
        
        self.lifespan = 255
        
        self.angle = 0
        self.aVelocity = random(0, 2)
        self.aAcceleration = 0

        
    def run(self):

        self.update()

        self.display()

        
    def update(self):
        self.velocity+=self.acceleration
        self.location+=self.velocity

        self.aVelocity+=self.aAcceleration
        self.angle+=self.aVelocity

        self.acceleration.mult(0)
        self.aAcceleration*=0
        
        self.lifespan-=1
        
    def display(self):
        pushMatrix()
        fill(150, self.lifespan)
        stroke(0, self.lifespan)
        translate(self.location.x, self.location.y)
        rotate(self.angle)
        ellipse(0,0,5,5)
        popMatrix()
        
    def applyForce(self, force):
        f = force.get()
        f.div(self.mass)
        self.acceleration+=f
        
        self.aAcceleration +=0.01
        
    def isDead(self):
        if self.lifespan<=0:
            return True
        else:
            return False
        
class RectParticle(Particle):
    def __init__(self,l):
        super(RectParticle, self).__init__(l)
        
    def display(self):
        pushMatrix()
        fill(165, self.lifespan)
        stroke(0, self.lifespan)
        translate(self.location.x, self.location.y)
        rotate(self.angle)
        rectMode(CENTER)
        rect(0, 0, 6, 6)
        popMatrix()
        
class WakyParticle(Particle):
    def __init__(self,l):
        super(WakyParticle, self).__init__(l)
        
    def display(self):
        pushMatrix()
        fill(165, self.lifespan)
        stroke(0, self.lifespan)
        translate(self.location.x, self.location.y)
        rotate(self.angle)
        beginShape()
        vertex(-5, 0)
        vertex(0, 3)
        vertex(5, 0)
        vertex(0, -3)
        endShape(CLOSE)
        
        popMatrix()
        
    
