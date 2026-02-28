import turtle
import random

screen = turtle.Screen()

ball = turtle.Turtle()
ball.penup()
ball.goto(0,0)
ball.color('pink')
ball.shape('circle')
ball.shapesize(2)

net=turtle.Turtle()
net.penup()
net.goto(-275,0)
net.shape('square')
net.shapesize(6,3)
net.color('pink')

net=turtle.Turtle()
net.penup()
net.goto(275,0)
net.shape('square')
net.shapesize(6,3)
net.color('pink')

t1 = turtle.Turtle()
t1.penup()
t1.goto(-250,0)
t1.shape('triangle')
t1.color('blue')
t1.shapesize(2)

line = turtle.Turtle()
line.penup()
line.goto(0,0)
line.shape('square')
line.shapesize(100,0.1)

t2 = turtle.Turtle()
t2.penup()
t2.goto(250,0)
t2.shape('triangle')
t2.color('green')
t2.shapesize(2)




for l1 in range(1,11,1):
    l1 = turtle.Turtle()
    l1.penup()
    l1.goto(random.randint(0,250), random.randint(-250,0))
    l1.shape('triangle')
    l1.color('green')
    l1.shapesize(2)

for l1 in range(1,11,1):
    l1 = turtle.Turtle()
    l1.penup()
    l1.goto(random.randint(-250,0), random.randint(0,250))
    l1.shape('triangle')
    l1.color('blue')
    l1.shapesize(2)


while True:
    screen.update()
