import turtle

sc = turtle.Screen()
sc.setup(600, 500)

sc.bgcolor("lightblue")

turtle.title("Hello this is my first turtle program")
turtle.color("red")

board = turtle.Turtle()

for i in range(4):
    board.forward(100)
    board.left(90)
    i = i+1
    #turtle.done() 