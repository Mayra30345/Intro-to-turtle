import turtle
turtle.Screen().bgcolor("Pink")
turtle.Screen().setup(300,400)
Square=turtle.Turtle()
Square.color("Blue")
num_sides=4
side_length=70
angle=360.0/num_sides
for i in range(num_sides):
    Square.forward(side_length)
    Square.right(angle)
    
turtle.done()
