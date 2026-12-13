"""
# 30_Turtle_Tricks.py

In this assignment, you will use Tina the Turtle to draw multiple shapes on the screen.

- Draw two circles, each filled with a different color.
- Position the circles in different locations on the screen (they should not overlap).
- Use the turtle commands: begin_fill(), end_fill(), fillcolor(), circle(), and goto() to complete the task.
- Try different colors and positions.

Refer to the previous program, Meet_Tina.py for examples of how to use these turtle commands.
"""

# These lines are needed in most turtle programs
import turtle                           # Tell Python we want to work with the turtle
turtle.setup(600, 600, 0, 0)            # Set the size of the window
tina = turtle.Turtle()                  # Create a turtle named tina

# Use tina.circle() to draw a circle, and tina.goto() to move tina to a new location
# Use tina.begin_fill(), tina.end_fill(), and tina.fillcolor() to fill in the shapes

... # Your code here
tina.pencolor("red")
tina.forward(60)
tina.pencolor("orange")
tina.left(26)
tina.forward(60)
tina.pencolor("yellow")
tina.left(26)
tina.forward(60)
tina.pencolor("green")
tina.left(26)
tina.forward(60)
tina.pencolor("blue")
tina.left(26)
tina.forward(60)
tina.pencolor("purple")
tina.left(26)
tina.forward(60)
tina.pencolor("violet")
tina.left(26)
tina.forward(60)
tina.pencolor("pink")
tina.left(26)
tina.forward(60)
tina.pencolor("aqua")
tina.left(26)
tina.forward(60)
tina.pencolor("light blue")
tina.left(26)
tina.forward(60)
tina.pencolor("magenta")
tina.left(26)
tina.forward(60)
tina.pencolor("light green")
tina.left(26)
tina.forward(60)
tina.pencolor("brown")
tina.left(26)
tina.forward(60)
tina.pencolor("black")
tina.left(26)
tina.forward(60)
turtle.exitonclick()                    # Close the window when we click on it

# Save your progress by checking in your code.
