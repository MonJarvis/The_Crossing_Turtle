from turtle import Screen
from player import Player
from car import Car
from score import Scoreboard
import time
import random


player = Player()
car = Car((random.randint(-250, 250), random.randint(-250, 250)), 5)
scoreboard = Scoreboard()
screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)
screen.listen()
screen.onkey(player.move_up, "Up")
screen.onkey(player.move_down, "Down")



game_is_on = True
level = 1
car.create_cars(True)
while game_is_on:
    time.sleep(0.1/level)
    if random.randint(1, 6) == 1:
        cars = car.create_cars(False)
    for car in car.cars:
        car.move()
        if car.distance(player) < 20:
            scoreboard.game_over()
            game_is_on = False
    if player.ycor() > 280:
        level += 1
        screen.update()
        player.goto(0, -280)
        scoreboard.increase_level()
    screen.update()

# Keep the screen open until user clicks
screen.exitonclick()