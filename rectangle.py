import pygame
pygame.init()

WIDTH = 500
HEIGHT = 500

screen = pygame.display.set_mode((WIDTH,HEIGHT))
screen.fill("red")
class rectangle():
    def __init__(self,rlength,rwidth,rcolour,rxpos,rypos,rthickness):
        self.rlength = rlength
        self.rwidth = rwidth
        self.rcolour = rcolour
        self.rxpos = rxpos
        self.rypos = rypos
        self.rthickness = rthickness
    def draw(self):
        pygame.draw.rect(screen, self.rcolour, (self.rxpos,self.rypos,self.rwidth,self.rlength),self.rthickness)
r1 = rectangle(50,30,"pink", 350,250,1)
r1.draw()
r2 = rectangle(60,200,(100,30,60),100,100,5)
r2.draw()

class circle():
    def __init__(self,cradius,ccolour,cxpos,cypos,cthickness):
        self.cradius = cradius
        self.ccolour = ccolour
        self.cxpos = cxpos
        self.cypos = cypos
        self.cthickness = cthickness
    def draw(self):
        pygame.draw.circle(screen,self.ccolour,(self.cxpos,self.cypos),self.cradius,self.cthickness)
c1 = circle(50,"orange",280,220,0)
c1.draw()
c2 = circle(20,"white",400,400,4)
c2.draw()
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
    pygame.display.update()