import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard
import random

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)
player = Player()
score_board = Scoreboard()
car_maneger = CarManager()
screen.listen()
screen.onkey(player.player_move,"Up")
game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    car_maneger.create_car()
    car_maneger.move_Car()
    if player.ycor()>280:
        score_board.increase_score()
        player.reset_position()
        car_maneger.increase_speed()

    for car in car_maneger.all_car:
        if car.distance(player) <20:
            game_is_on = False
            score_board.game_over()
            
            
            
    

screen.exitonclick()