from tkinter import *
import random
import time

# ==== 題庫 ====
wordbank = {
    "normal": ["apple", "window", "happy", "river", "music"],
    "hard": ["binary search", "cloud storage", "machine learning"],
    "nightmare": [
        "Accuracy is more important than raw speed.",
        "Technology changes faster than we can imagine.",
    ],
}

# ==== 全域變數 ====
selected_mode = None
rounds = 0
current_round = 0
score = 0
current_question = ""
time_left = 0
timer_running = False
timer_id = None
start_time = 0


# ==== 選擇模式 ====
def click(mode):
    global selected_mode
    selected_mode = mode
    mode_label.config(text=f"Selected Mode: {mode}", fg="black")


# ==== 開始遊戲 ====
def start_game():
    global rounds, current_round, score, timer_running, start_time

    if selected_mode is None:
        mode_label.config(text="請先選擇模式！", fg="red")
        return

    try:
        rounds = int(entry.get())
    except:
        mode_label.config(text="請輸入有效 round 數！", fg="red")
        return

    current_round = 0
    score = 0
    timer_running = False
    start_time = time.time()

    result_label.config(text="")
    feedback_label.config(text="")
    accuracy_label.config(text="")
    wpm_label.config(text="")

    answer_entry.config(state="normal")
    btn4.config(state="disabled")

    show_next_question()


# ==== 顯示下一題 ====
def show_next_question():
    global current_round, current_question

    if current_round == rounds:
        end_game()
        return

    current_round += 1
    round_label.config(text=f"Round {current_round}/{rounds}")

    current_question = random.choice(wordbank[selected_mode])

    animate_question(current_question)

    answer_entry.delete(0, END)
    answer_entry.focus()

    start_timer()


# ==== 題目動畫 ====
def animate_question(text):

    question_box.config(state="normal")
    question_box.delete("1.0", END)

    def typing(i=0):
        if i < len(text):
            question_box.insert(END, text[i])
            root.after(25, lambda: typing(i + 1))
        else:
            question_box.config(state="disabled")

    typing()


# ==== Timer ====
def start_timer():
    global time_left, timer_running, timer_id

    timer_running = True

    if selected_mode in ["normal", "hard"]:
        time_left = 10
    else:
        time_left = 15

    if timer_id:
        root.after_cancel(timer_id)

    countdown()


def countdown():
    global time_left, timer_running, timer_id

    if not timer_running:
        return

    timer_label.config(text=f"Time Left: {time_left}")

    if time_left <= 0:
        timer_running = False
        check_answer(time_up=True)
        return

    time_left -= 1
    timer_id = root.after(1000, countdown)


# ==== 即時顏色回饋 ====
def update_text_color(event=None):

    typed = answer_entry.get()

    question_box.config(state="normal")
    question_box.delete("1.0", END)

    for i, char in enumerate(current_question):
        if i < len(typed):
            if typed[i] == char:
                question_box.insert(END, char, "correct")
            else:
                question_box.insert(END, char, "wrong")

        else:
            question_box.insert(END, char)

    question_box.config(state="disabled")


# ==== 檢查答案 ====
def check_answer(time_up=False):
    global score, timer_running

    user_ans = answer_entry.get().strip()

    if not time_up and timer_running:
        if user_ans == current_question:
            score += 1
            feedback_label.config(text="✔ Correct!", fg="green")
        else:
            feedback_label.config(text="✘ Wrong!", fg="red")

        timer_running = False
        update_stats()

        root.after(800, show_next_question)

    elif time_up:
        feedback_label.config(text="⏰ Time Up!", fg="orange")
        root.after(800, show_next_question)


# ==== 即時統計 ====
def update_stats():

    accuracy = (score / current_round) * 100
    accuracy_label.config(text=f"Accuracy: {accuracy:.1f}%")

    elapsed = time.time() - start_time
    wpm = (score / elapsed) * 60
    wpm_label.config(text=f"WPM: {wpm:.1f}")


# ==== 結束 ====
def end_game():

    correct_rate = (score / rounds) * 100

    question_box.config(state="normal")
    question_box.delete("1.0", END)
    question_box.insert(END, "Game Over!")
    question_box.config(state="disabled")

    timer_label.config(text="")

    answer_entry.delete(0, END)
    answer_entry.config(state="disabled")

    result_label.config(
        text=f"Score: {score}/{rounds}\nAccuracy: {correct_rate:.1f}%",
        font=("Arial", 16, "bold"),
        fg="blue",
    )

    btn4.config(state="normal")


# ==== 自訂題庫 ====
def add_question():

    text = custom_entry.get().strip()

    if text != "":
        wordbank["normal"].append(text)
        custom_entry.delete(0, END)
        mode_label.config(text="題目已加入題庫!", fg="blue")


# ==== UI ====
root = Tk()
root.title("Speed Typing Challenge")
root.geometry("520x650")

title = Label(root, text="SPEED TYPING GAME", font=("Arial", 22, "bold"))
title.pack(pady=10)

entry_frame = Frame(root)
entry_frame.pack()

Label(entry_frame, text="Round=").pack(side="left")
entry = Entry(entry_frame)
entry.pack(side="left")

button_frame = Frame(root)
button_frame.pack(pady=10)

Button(button_frame, text="Normal", width=10, command=lambda: click("normal")).pack(
    side="left", padx=3
)
Button(button_frame, text="Hard", width=10, command=lambda: click("hard")).pack(
    side="left", padx=3
)
Button(
    button_frame, text="Nightmare", width=10, command=lambda: click("nightmare")
).pack(side="left", padx=3)

btn4 = Button(root, text="Start", width=20, bg="red", command=start_game)
btn4.pack(pady=10)

mode_label = Label(root, text="")
mode_label.pack()

round_label = Label(root, text="")
round_label.pack()

timer_label = Label(root, text="", font=("Arial", 18), fg="red")
timer_label.pack()

# 題目區
question_box = Text(root, height=2, width=40, font=("Arial", 18))
question_box.pack(pady=10)
question_box.config(state="disabled")

question_box.tag_config("correct", foreground="green")
question_box.tag_config("wrong", foreground="red")

# 輸入
answer_entry = Entry(root, font=("Arial", 16), width=30)
answer_entry.pack(pady=10)

answer_entry.bind("<KeyRelease>", update_text_color)
answer_entry.bind("<Return>", lambda event: check_answer())

feedback_label = Label(root, text="", font=("Arial", 14, "bold"))
feedback_label.pack()

accuracy_label = Label(root, text="")
accuracy_label.pack()

wpm_label = Label(root, text="")
wpm_label.pack()

# 自訂題庫
Label(root, text="Add Custom Question").pack(pady=5)

custom_entry = Entry(root, width=40)
custom_entry.pack()

Button(root, text="Add Question", command=add_question).pack(pady=5)

result_label = Label(root, text="")
result_label.pack(pady=10)

root.mainloop()
