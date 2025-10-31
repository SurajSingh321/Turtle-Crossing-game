from turtle import Turtle

FONT = ("Courier", 24, "normal")


class Scoreboard(Turtle):
    def __init__(self, ):
        self.level = 0
        super().__init__()
        self.penup()
        self.goto(-200,250)
        self.hideturtle()
        self.update_level()
    def update_level(self):
        self.clear()
        self.write(f"Level : {self.level}",align="center", font=("Courier", 24, "normal"))    
    def increase_score(self):
        self.level+=1
        self.update_level()
    def game_over(self):
        self.goto(0, 0)
        self.write("GAME OVER", align="center", font=("Courier", 30, "bold"))