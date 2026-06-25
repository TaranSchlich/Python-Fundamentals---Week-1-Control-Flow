"""
Week 1 - Control Flow: Turtle Graphics
======================================

The `turtle` module gives us a little "pen" that moves around a screen and
draws as it goes. It's a fun, visual way to practice loops and sequencing.

Key ideas demonstrated below:
  - importing and initializing a turtle
  - forward / backward / left / right movement
  - penup() / pendown() to move WITHOUT drawing
  - using a loop to repeat shapes (a traffic light)

NOTE: turtle opens a graphics window, so this needs to run on a desktop with
a display (not a headless server). Run it with:  python 04_turtle_drawing.py
"""

import turtle


def draw_block_letter_L(t):
    """Draw a block capital 'L' -- one tall line, then one across the bottom.

    Demonstrates basic forward/backward movement and turning.
    """
    t.right(90)
    t.forward(100)   # down the long stem
    t.left(90)
    t.forward(50)    # across the foot
    t.left(180)
    t.forward(50)    # return to start (penup/down not needed here)


def draw_traffic_light(t):
    """Draw a traffic light: a rectangle body with three stacked circles.

    Uses penup()/pendown() to reposition the pen WITHOUT leaving a line,
    and a loop to draw the three lights in their colors.
    """
    # Draw the rectangular body using a loop (two long sides, two short sides).
    for _ in range(2):
        t.forward(60)
        t.left(90)
        t.forward(120)
        t.left(90)

    # Move inside the body to place the three lights.
    colors = ["red", "yellow", "green"]
    t.penup()
    t.goto(30, 100)   # top circle position
    for color in colors:
        t.pendown()
        t.color(color)
        t.begin_fill()
        t.circle(15)
        t.end_fill()
        # Move the pen down to the next light without drawing.
        t.penup()
        y_position = t.ycor() - 35
        t.goto(30, y_position)


if __name__ == "__main__":
    screen = turtle.Screen()
    screen.title("Week 1 - Turtle Practice")

    pen = turtle.Turtle()
    pen.speed(3)

    # Try one of these (comment/uncomment to switch):
    draw_block_letter_L(pen)
    # draw_traffic_light(pen)

    pen.hideturtle()
    screen.mainloop()   # keeps the window open until you close it
