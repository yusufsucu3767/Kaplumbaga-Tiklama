import turtle
import random

# ————————————————————————————————
# Global değişkenler
score        = 0
time_left    = 30
game_running = True
clicked      = False

# ————————————————————————————————
# Ekran ayarları
screen = turtle.Screen()
screen.bgcolor("lightblue")
screen.title("Kaplumbağa Tıklama Oyunu")
screen.register_shape("turtleIcon.gif")

# ————————————————————————————————
# Kaplumbağa nesnesi
game_turtle = turtle.Turtle()
game_turtle.shape("turtleIcon.gif")
game_turtle.penup()
game_turtle.hideturtle()

# ————————————————————————————————
# Skor ve zaman göstericiler
score_writer = turtle.Turtle(visible=False)
score_writer.penup()
score_writer.goto(-200, 200)
score_writer.write(f"Skor: {score}", font=("Arial", 20, "normal"))

timer_writer = turtle.Turtle(visible=False)
timer_writer.penup()
timer_writer.goto(100, 200)
timer_writer.write(f"Süre: {time_left}", font=("Arial", 20, "normal"))

# ————————————————————————————————
def is_alive():
    try:
        screen.getcanvas()
        return True
    except turtle.Terminator:
        return False

# ————————————————————————————————
def show_turtle():
    global clicked
    if not game_running or not is_alive():
        return
    # Yeni pozisyona sıçramadan önce gizle
    game_turtle.hideturtle()
    x = random.randint(-200, 200)
    y = random.randint(-150, 150)
    game_turtle.goto(x, y)
    clicked = False
    game_turtle.showturtle()
    # 700 ms sonra gizle
    screen.ontimer(hide_turtle, 700)

def hide_turtle():
    if not game_running or not is_alive():
        return
    game_turtle.hideturtle()
    # 1000 ms sonra tekrar göster
    screen.ontimer(show_turtle, 1000)

# ————————————————————————————————
def increase_score(x, y):
    global score, clicked
    if not game_running or clicked:
        return
    clicked = True
    score += 1
    score_writer.clear()
    score_writer.write(f"Skor: {score}", font=("Arial", 20, "normal"))
    # Puan alındıktan sonra sadece gizle:
    game_turtle.hideturtle()
    # (ancak yeni görünme, döngünün kendi ontimer'ı tarafından yapılacak)

# ————————————————————————————————
def countdown():
    global time_left, game_running
    if not is_alive():
        return
    if time_left > 0:
        time_left -= 1
        timer_writer.clear()
        timer_writer.write(f"Süre: {time_left}", font=("Arial", 20, "normal"))
        screen.ontimer(countdown, 1000)
    else:
        game_running = False
        game_turtle.hideturtle()
        timer_writer.goto(0, 0)
        timer_writer.write("Oyun Bitti!", font=("Arial", 30, "bold"))

# ————————————————————————————————
# Event bağlamaları ve döngünün başlatılması
game_turtle.onclick(increase_score)
show_turtle()
countdown()

turtle.done()
