import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self,screen):
        pygame.draw.circle(screen,"white",self.position,self.radius,LINE_WIDTH)

    def update(self,dt):
        self.position+=dt*self.velocity
    
    def split(self):
        self.kill()
        if self.radius<=ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        new_v1=self.velocity.rotate(random.uniform(20,50))
        new_v2=self.velocity.rotate(-random.uniform(20,50))
        new_r=self.radius-ASTEROID_MIN_RADIUS
        new1=Asteroid(self.position.x,self.position.y,new_r)
        new2=Asteroid(self.position.x,self.position.y,new_r)
        new1.velocity=new_v1*1.2
        new2.velocity=new_v2*1.2

