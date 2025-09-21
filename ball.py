import random
from turtle import Turtle
x=[-380,380]
class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.setpos(0,0)
        self.color("magenta")
        self.penup()
        self.move_y=10
        self.move_x=10
        self.move_speed=0.1

    def move(self):
        new_y=self.ycor()+self.move_y
        new_x=self.xcor()+self.move_x
        self.goto(new_x,new_y)

    def bounce(self,axis):
        if axis=="y":
            self.move_y*=-1
        elif axis=="x":
            self.move_x*=-1
            self.move_speed*=0.9
    def reset(self):
        self.goto(0,0)
        self.move_speed=0.1
        self.bounce("x")





