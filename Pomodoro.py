from tkinter import *
import winsound

# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20

reps = 0
timer = None

# ---------------------------- TIMER RESET ------------------------------- #
def reset_timer():
    global reps
    window.after_cancel(timer)
    canvas.itemconfig(timer_text, text="00:00")
    title.config(text="Timer", fg=GREEN)
    checkmarks.config(text="")
    reps = 0

# ---------------------------- TIMER MECHANISM ------------------------------- #
def start_timer():
    global reps
    reps += 1

    if reps % 8 == 0:
        count = LONG_BREAK_MIN * 60
        title.config(text="Break", fg=RED)
    elif reps % 2 == 0:
        count = SHORT_BREAK_MIN * 60
        title.config(text="Break", fg=PINK)
    else:
        count = WORK_MIN * 60
        title.config(text="Work", fg=GREEN)

    countdown(count)

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- #
def countdown(count):
    minutes = count // 60
    seconds = count % 60
    canvas.itemconfig(timer_text, text=f"{minutes:02d}:{seconds:02d}")
    if count > 0:
        global timer
        timer = window.after(1000, countdown, count - 1)
    else:
        winsound.Beep(1000, 1000)  # Beep when timer ends

        # ✔ add after every completed work session
        if reps % 2 == 1:
            work_sessions = reps // 2 + 1
            checkmarks.config(text="✔" * work_sessions)

        start_timer()

# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title('Pomodoro')
window.config(padx=100, pady=50, bg=YELLOW)

title = Label(text='Timer', fg=GREEN, font=(FONT_NAME, 50, 'bold'), bg=YELLOW)
title.grid(column=1, row=0)

canvas = Canvas(width=210, height=225, bg=YELLOW, highlightthickness=0)
tomato_img = PhotoImage(file='C:/Owen_python/tomato.png')
canvas.create_image(103, 109, image=tomato_img)
timer_text = canvas.create_text(110, 130, text='00:00', fill='white', font=(FONT_NAME, 30, 'bold'))
canvas.grid(column=1, row=1)

start_button = Button(text='Start', command=start_timer)
start_button.grid(column=0, row=2)

reset_button = Button(text='Reset', command=reset_timer)
reset_button.grid(column=2, row=2)

checkmarks = Label(text='', fg=GREEN, bg=YELLOW, font=(FONT_NAME, 25))
checkmarks.grid(column=1, row=3)

window.mainloop()
