from turtle import Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard
import time
screen=Screen()
screen.title("Paddle Pong Game")
screen.setup(800,600)
screen.bgcolor("black")
screen.tracer(0)

ball=Ball()
right_paddle=Paddle(350,0)
left_paddle=Paddle(-350,0)
scoreboard=Scoreboard()

screen.listen()
screen.onkeypress(right_paddle.move_up,"Up")
screen.onkeypress(right_paddle.move_down,"Down")
screen.onkeypress(left_paddle.move_up,"w")
screen.onkeypress(left_paddle.move_down,"s")
screen.onkey(scoreboard.stop,"e")

game=True
while game:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()
    if ball.ycor()>=280 or ball.ycor()<=-280:
        ball.bounce("y")
    if (ball.xcor()>320 and ball.distance(right_paddle)<50) or (ball.xcor()<-320 and ball.distance(left_paddle)<50):
        ball.bounce("x")
    if ball.xcor()<-380:
        ball.reset()
        scoreboard.update_lscore()
    if ball.xcor()>380:
        ball.reset()
        scoreboard.update_rscore()
    if scoreboard.xcor()==0 and scoreboard.ycor()==0:
        game=False

screen.exitonclick()