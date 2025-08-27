from turtle import Screen, Turtle
import pandas

screen = Screen()
screen.title("India State Game")
image = "India_map1.gif"
screen.addshape(image)
screen.bgcolor("black")

data = pandas.read_csv("29_state.csv")
lists = data.state.to_list()

turtle = Turtle()
turtle.shape(image)
guess_state = []

while len(guess_state) < 28:
    answer_state = screen.textinput(title=f"{len(guess_state)}/28 Correct States",
                                    prompt="Write the State Name").title()
    if answer_state == "Exit":
        missing_state = []
        for state in lists:
            if state is not guess_state:
                missing_state.append(state)
        data = pandas.DataFrame(missing_state)
        data.to_csv("missing_state.csv")
        break
    if answer_state in lists:
        guess_state.append(answer_state)
        t = Turtle()
        t.hideturtle()
        t.penup()
        row = data[data.state == answer_state]
        t.goto(row.x.item(), row.y.item())
        t.write(f"{answer_state.upper()}", align="center", font=("Arial", 7, "bold"))

