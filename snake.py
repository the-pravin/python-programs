from turtle import Turtle

STARTING_POSITIONS = [(0, 0), (-20, 0), (-40, 0)]

FORWARD_STEPS = 20
UP = 90
RIGHT = 0
LEFT = 180
DOWN = 270

class Snake:
    def __init__(self):
        self.snake_segments = []
        self.create_snake()
        self.head = self.snake_segments[0]

    def create_snake(self):
        for position in STARTING_POSITIONS:
            self.add_segment(position)

    def add_segment(self, position):
        new_turtle = Turtle()
        new_turtle.penup()
        new_turtle.shape("square")
        new_turtle.color("white")
        new_turtle.goto(position)
        self.snake_segments.append(new_turtle)

    def extend(self):
        self.add_segment(self.snake_segments[-1].position())

    def move(self):
        for seg in range(len(self.snake_segments) - 1, 0, -1):
            self.snake_segments[seg].goto(self.snake_segments[seg - 1].pos())
        self.head.forward(FORWARD_STEPS)

    def up(self):
        if self.head.heading() != DOWN:
            self.head.setheading(UP)

    def down(self):
        if self.head.heading() != UP:
            self.head.setheading(DOWN)

    def left(self):
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)

    def right(self):
        if self.head.heading() != LEFT:
            self.head.setheading(RIGHT)

