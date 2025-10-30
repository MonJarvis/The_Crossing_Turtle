from turtle import Turtle
import random

class Car(Turtle):
    # Class variable - shared across all Car instances
    cars = []
    
    def __init__(self, position, speed):
        super().__init__()
        self.shape("square")
        self.color(random.choice(["red", "blue", "green", "yellow", "purple", "orange"]))
        self.shapesize(stretch_wid=1, stretch_len=2)
        self.penup()
        self.goto(position)
        self.speed = speed
        self.cars.append(self)

    def move(self):
        new_x = self.xcor() - self.speed
        self.goto(new_x, self.ycor())

    def create_cars(self, flag):
        if flag:
            loop = 10
        else:
            loop = random.randint(1, 2)
        for i in range(loop):
            if flag:
                position = (random.randint(-250, 250), random.randint(-250, 250))
            else:
                position = (300, random.randint(-250, 280))
            speed = 5 + (i % 5)
            car = Car(position, speed)

