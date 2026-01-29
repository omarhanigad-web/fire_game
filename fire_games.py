
import pygame as py
import random as r
import math as m

BLACK=(0,0,0)
FPS=60
GRAVITY=0.1

WIDTH,HEIGHT=800,400

class Particles:
    def __init__(self,x,y,color):
        self.x=x
        self.y=y
        self.color=color
        angle=r.uniform(0,m.pi*2)
        speed=r.uniform(2,6)
        self.vel_x=speed*m.cos(angle)
        self.vel_y=speed*m.sin(angle)
        self.life=255
        self.decay=r.uniform(2,5)

    def update(self):
        self.vel_y+=GRAVITY
        self.x+=self.vel_x
        self.y+=self.vel_y
        self.life-=self.decay
    
    def draw(self,screen):
        if self.life >0:
            surf=py.Surface((4,4),py.SRCALPHA)
            py.draw.circle(surf,(*self.color,int(self.life)),(2,2),2)
            screen.blit(surf,(self.x,self.y))
def main():
    py.init()

    screen=py.display.set_mode((WIDTH,HEIGHT))

    py.display.set_caption("fire game")

    clock=py.time.Clock()

    all_particles=[]

    running=True
    while running:
        screen.fill(BLACK)
        for event in py.event.get():
            if event.type == py.QUIT:
                running=False
            if event.type== py.MOUSEBUTTONDOWN:
                color=(r.randint(100,255),r.randint(100,255),r.randint(100,255))
                for _ in range(100):
                    all_particles.append(Particles(event.pos[0],event.pos[1],color))
        for p in all_particles[:]:
            p.update()
            if p.life <=0:
                all_particles.remove(p)
            else:
                p.draw(screen)
        py.display.flip()
        clock.tick(60)

    py.quit()

if __name__ =="__main__":
    main()
        



        