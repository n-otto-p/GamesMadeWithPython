# Simple Pong in Python 3 for Beginners
# By @TokyoEdTech
# https://www.youtube.com/watch?v=C8vYk3nJ6nk

import turtle
import winsound

# Window setup
wn = turtle.Screen()
wn.title("Practising with Pong by @TokyoEdTech")
wn.bgcolor("black")
wn.setup(width=800, height = 600)
wn.tracer(0)

# Score
scoreA = 0
scoreB = 0

# Paddle A
paddleA = turtle.Turtle()
paddleA.speed(0)
paddleA.shape("square")
paddleA.color("white")
paddleA.shapesize(stretch_wid = 5, stretch_len = 1)
paddleA.penup()
paddleA.goto(-350, 0)

# Paddle B
paddleB = turtle.Turtle()
paddleB.speed(0)
paddleB.shape("square")
paddleB.color("red")
paddleB.shapesize(stretch_wid = 5, stretch_len = 1)
paddleB.penup()
paddleB.goto(+350, 0)

# Ball
ball = turtle.Turtle()
ball.speed(0)
ball.shape("square")
ball.color("white")
ball.penup()
ball.goto(0, 0)

# Initial force to start ball
ball.dx = 0.1
ball.dy = -0.1

# Pen
pen = turtle.Turtle()
pen.speed(0)
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)
pen.write("Player A : 0  PlayerB : 0", align = "center", font = ("Courier", 24, "normal"))

# Functions to move paddles
def paddleAUp():
    y = paddleA.ycor()
    y += 20
    paddleA.sety(y)

def paddleADown():
    y = paddleA.ycor()
    y -= 20
    paddleA.sety(y)

def paddleBUp():
    y = paddleB.ycor()
    y += 20
    paddleB.sety(y)

def paddleBDown():
    y = paddleB.ycor()
    y -= 20
    paddleB.sety(y)

# Keyboard Binding
wn.listen()

# Paddle A Controls
wn.onkeypress(paddleAUp, "w")
wn.onkeypress(paddleADown, "s")

# Paddle B Controls
wn.onkeypress(paddleBUp, "Up")
wn.onkeypress(paddleBDown, "Down")

# Main Game Loop
while True:
    wn.update()

    # Move the ball
    ball.setx(ball.xcor() + ball.dx)
    ball.sety(ball.ycor() + ball.dy)

    # Top Border Bouncing Logic
    if ball.ycor() > 290 :
        ball.sety(290)
        ball.dy *= -1
        winsound.PlaySound("bounce.wav", winsound.SND_ASYNC) 

    # Bottom Border Bouncing Logic
    if ball.ycor() < -290 :
        ball.sety(-290)
        ball.dy *= -1
        winsound.PlaySound("bounce.wav", winsound.SND_ASYNC) 

    # Right Corner Score Logic
    if ball.xcor() > 390 :
        ball.goto(0,0)
        ball.dx *= -1
        scoreA += 1
        pen.clear()
        pen.write("Player A :{}  PlayerB : {}".format(scoreA, scoreB), align = "center", font = ("Courier", 24, "normal"))
    
    # Left Corner Score Logic
    if ball.xcor() < -390 :
        ball.goto(0,0)
        ball.dx *= -1
        scoreB += 1
        pen.clear()
        pen.write("Player A :{}  PlayerB : {}".format(scoreA, scoreB), align = "center", font = ("Courier", 24, "normal"))

    # Right Bat Bouncing Logic 
    if (ball.xcor() > 340 and ball.xcor() < 350) and (ball.ycor() < paddleB.ycor() + 40 and ball.ycor() > paddleB.ycor() - 40) :
        ball.setx(340)
        ball.dx *= -1
        winsound.PlaySound("bounce.wav", winsound.SND_ASYNC) 

    # Right Bat Bouncing Logic
    if (ball.xcor() < -340 and ball.xcor()  > -350) and (ball.ycor() < paddleA.ycor() + 40 and ball.ycor() > paddleA.ycor() - 40) :
        ball.setx(-340)
        ball.dx *= -1
        winsound.PlaySound("bounce.wav", winsound.SND_ASYNC) 
    