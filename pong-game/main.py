from turtle import Turtle, Screen
from paddle import Paddle
from ball import Ball
import time
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.tracer(0)

l_paddle = Paddle((-350,0))
r_paddle = Paddle((350,0))
ball = Ball()

screen.listen()

screen.onkey(l_paddle.move_up, "w")
screen.onkey(l_paddle.move_down, "s")
screen.onkey(r_paddle.move_up, "Up")
screen.onkey(r_paddle.move_down, "Down")

l_score = Scoreboard((-50, 250))
r_score = Scoreboard((50, 250))

sleep_time = 0.1

game_over = False
while not game_over:
    time.sleep(sleep_time)
    screen.update()
    ball.move()

    #Detect collision with wall
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()

    #Detect collision with paddle
    if ball.distance(r_paddle) < 50 and ball.xcor() > 320 or ball.distance(l_paddle) < 50 and ball.xcor() < -320:
        ball.bounce_x()
        sleep_time *= 0.9

    if ball.xcor() > 380:
        l_score.increase_score()
        ball.reset_ball()
        sleep_time = 0.1
    elif ball.xcor() < -380:
        r_score.increase_score()
        ball.reset_ball()
        sleep_time = 0.1



screen.exitonclick()
