from turtle import Turtle
ALIGNMENT="center"
FONT=("Courier New", 80, "normal")
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.l_score=0
        self.r_score=0
        self.color("white")
        self.penup()
        self.write_score()
        self.hideturtle()

    def write_score(self):
        self.clear()
        self.goto(100,200)
        self.write(arg= self.l_score, align=ALIGNMENT, font=FONT)
        self.goto(-100,200)
        self.write(arg=self.r_score, align=ALIGNMENT, font=FONT)
    def update_lscore(self):
        self.l_score+=1
        self.write_score()
    def update_rscore(self):
        self.r_score += 1
        self.write_score()

    def stop(self):
        if self.l_score<self.r_score:
            winner="Left Player Wins!"
        elif self.r_score<self.l_score:
            winner="Right Player Wins!"
        else:
            winner="It's a Draw!"
        self.clear()
        self.penup()
        self.goto(0,0)
        self.write(winner, align=ALIGNMENT, font=("Courier New", 40, "normal"))
        self.hideturtle()
