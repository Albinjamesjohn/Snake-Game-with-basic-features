from tkinter import*
import random

GAME_WIDTH=700
GAME_HEIGHT=700
BODY_PARTS=3
SPACE_SIZE=50
SPEED=200
SNAKE_COLOR="green"
FOOD_COLOR="red"

paused=False

class Snake:
    def __init__(self):  #creating a snake constructor
        self.body_size=BODY_PARTS # defining body size
        self.coordinates=[] #creating a list to store the coordinates of squares
        self.squares=[]  #creating a list to store the no. of squares

        for i in range(0,BODY_PARTS):
            self.coordinates.append((0,0))
        for x,y in self.coordinates:
            square=canvas.create_rectangle(x,y,x+SPACE_SIZE,y+SPACE_SIZE,
                                           fill=SNAKE_COLOR,tag="snake")
            self.squares.append(square)

class Food:
    def __init__(self,snake_coordinate): #creating a food constructor
        while True: #adding while loop to prevent food creation on snakes body
            x = random.randint(0,int(GAME_WIDTH/SPACE_SIZE)-1)*SPACE_SIZE  #choosing random coordinates to create food
            y = random.randint(0, int(GAME_HEIGHT / SPACE_SIZE) - 1) * SPACE_SIZE

            if(x,y) not in snake_coordinate: #the food created except the snake body
                break #the loop brakes when food is created in a free space only

        self.coordinates=[x,y]
        canvas.create_oval(x,y,x+SPACE_SIZE,y+SPACE_SIZE,
                           fill=FOOD_COLOR,tag="food")

def next_turn(snake,food):
    if paused:  # means game is not paused
        window.after(SPEED, next_turn, snake, food)  # for animation
        return
    x,y=snake.coordinates[0]

    if direction=="up":
        y-=SPACE_SIZE
    elif direction=="down":
        y+=SPACE_SIZE
    elif direction=="right":
        x+=SPACE_SIZE
    elif direction=="left":
        x-=SPACE_SIZE

    #for regeneration of snake on hitting wall
    if x<0:
        x=GAME_WIDTH-SPACE_SIZE
    elif x>= GAME_WIDTH:
        x=0
    if y<0:
        y=GAME_HEIGHT-SPACE_SIZE
    elif y>=GAME_HEIGHT:
        y=0

    snake.coordinates.insert(0,(x,y))  # inserting the coordinates of new snake element to the tuple
    square=canvas.create_rectangle(x,y,x+SPACE_SIZE,y+SPACE_SIZE,
                                   fill=SNAKE_COLOR,tag="snake")
    snake.squares.insert(0,square) #adding the new square to the list

    #food collision check
    if x==food.coordinates[0] and y==food.coordinates[1]:
        global score
        score+=1
        label.config(text="Score={}".format(score))
        canvas.delete("food")
        food=Food(snake.coordinates) #passing snake coordinates to the food class to prevent food creation on snakes body

    else:
        # deleting the last square to maintain the length
        del snake.coordinates[-1]
        canvas.delete(snake.squares[-1])
        del snake.squares[-1]

    if check_collision(snake) is True:
        game_over()

    else:
        window.after(SPEED, next_turn, snake, food)  # for animation

def change_direction(new_direction): #passing the event from lambda function to new direction variable
    global direction

    if new_direction=="down":   #checking two directions to avoid the 360 degree turn
        if direction !="up":
            direction=new_direction
    elif new_direction=="up":
        if direction !="down":
            direction=new_direction
    elif new_direction=="right":
        if direction !="left":
            direction=new_direction
    elif new_direction=="left":
        if direction !="right":
            direction=new_direction


def check_collision(snake):
    global direction

    x,y=snake.coordinates[0] #head of the snake
    for body_parts in snake.coordinates[1:]:
        if x==body_parts[0] and y==body_parts[1]:
            return True

    return False

def game_over():
    canvas.delete(ALL)
    canvas.create_text((GAME_WIDTH/2),(GAME_HEIGHT/2),text="GAME OVER",font=("consolas",40),fill="red",
                       anchor="center",tag="gameover")
    new_game_button=Button(window,text="PLAY AGAIN",font=("consolas",20),fg="white",bg="blue",
                           activebackground="blue",activeforeground="white",command=play_again)
    canvas.create_window(GAME_WIDTH/2,GAME_HEIGHT/1.5,window=new_game_button,anchor="center")

def selection(): #speed selection
    global SPEED
    select=select_options.get()
    if select=="easy":
        SPEED=200
    elif select=="medium":
        SPEED=100
    else:
        SPEED=50

def start_game():
    canvas.delete(ALL) # deleting the labels and speed settings

    #running the game
    snake = Snake()
    food = Food(snake.coordinates)   #passing snake coordinates to the food class
    next_turn(snake, food)

def play_again():
    global score,direction
    score=0  #setting score to zero
    direction="down" #setting new game initial direction to down
    label.config(text="Score={}".format(score))  #setting the score label to zero

    canvas.delete(ALL)  # deleting the labels and speed settings

    # running the game
    snake = Snake()
    food = Food(snake.coordinates)  # passing snake coordinates to the food class
    next_turn(snake, food)

def toggle_pause(event=None):
    global paused
    paused=not paused


#________GAME WINDOW_________________
window=Tk()
window.title("Snake Game")
window.resizable(False,False)
score=0
direction="down"

label=Label(window,text="score={}".format(score),font=("consolas",40),bg="white",fg="black",justify="center")
label.pack(fill=BOTH,expand=True)
pause_label=Label(window,text="Press P to pause",font=("consolas",10),justify="center",
                  fg="red",bg="white")
pause_label.pack(fill=BOTH,expand=True)

canvas=Canvas(window,height=GAME_HEIGHT,width=GAME_WIDTH,bg="black")
canvas.pack()

#_______START WINDOW_______

setting_label=Label(window,text="SNAKE GAME SETTINGS",font=("consolas",20),fg="white",bg="black")
canvas.create_window(700/2,100,window=setting_label,anchor="center")
speed_label=Label(window,text="Level",font=("consolas",20),fg="yellow",bg="black")
canvas.create_window(700/2,150,window=speed_label,anchor="center")

#___setting speed options____
select_options=StringVar()
select_options.set("easy")
easy=Radiobutton(window,text="Easy",variable=select_options,value="easy",font=("consolas",15),command=selection)
medium=Radiobutton(window,text="Medium",variable=select_options,value="medium",font=("consolas",15),command=selection)
hard=Radiobutton(window,text="Hard",variable=select_options,value="hard",font=("consolas",15),command=selection)
canvas.create_window(GAME_WIDTH/2,200,window=easy,anchor="center")
canvas.create_window(GAME_WIDTH/2,250,window=medium,anchor="center")
canvas.create_window(GAME_WIDTH/2,300,window=hard,anchor="center")

#start game button
start_game=Button(window,text="START GAME",font=("consolas",25),command=start_game,bg="blue",fg="white",
                  activeforeground="white",activebackground="blue",)
canvas.create_window(GAME_WIDTH/2,400,window=start_game,anchor="center")


window.update()
window_width=window.winfo_width()
window_height=window.winfo_height()
screen_width=window.winfo_screenwidth()
screen_height=window.winfo_screenheight()

x=int((screen_width-window_width)/2)
y=int((screen_height-window_height-90)/2)

window.geometry(f"{window_width}x{window_height}+{x}+{y}")


window.bind('<Down>',lambda event:change_direction("down"))
window.bind('<Up>',lambda event:change_direction("up"))
window.bind('<Left>',lambda event:change_direction("left"))
window.bind('<Right>',lambda event:change_direction("right"))
window.bind('p',toggle_pause)  #game pause button

window.mainloop()