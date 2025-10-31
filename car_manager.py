import random
from turtle import Turtle
COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10

class CarManager():
    def __init__(self):
        self.all_car = []
        self.car_speed = STARTING_MOVE_DISTANCE
    def create_car(self):
        if random.randint(1, 6) == 1:

            new_Car = Turtle()
            new_Car.color(random.choice(COLORS))  
            new_Car.shape("square")  
            new_Car.shapesize(stretch_len=2,stretch_wid=1)
            new_Car.penup()
            random_y = random.randint(-280,280)
            new_Car.goto(280,random_y)
            self.all_car.append(new_Car)
    
    def move_Car(self):
        for car in self.all_car:
            car.backward(5)
    def increase_speed(self):
        self.car_speed+=MOVE_INCREMENT
    
    
