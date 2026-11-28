
import tkinter as tk
from tkinter import ttk
import random

# ==========================================
# QUIZ MASTER - CODEWITHXONZODA
# ==========================================

BG = "#101827"
PANEL = "#1B2940"
ACCENT = "#6C63FF"
WHITE = "#FFFFFF"
MUTED = "#AAB5C8"
GREEN = "#20C997"
RED = "#FF647C"

# ==========================================
# QUESTION DATABASE
# ==========================================

question_bank = {
    "General Knowledge": [
        ("How many continents are there?",
         ["5", "6", "7", "8"], "7"),
        ("What is the capital of France?",
         ["London", "Paris", "Berlin", "Madrid"], "Paris"),
        ("What is the largest ocean?",
         ["Atlantic", "Indian", "Pacific", "Arctic"], "Pacific"),
        ("Which animal is the largest mammal?",
         ["Elephant", "Blue whale", "Giraffe", "Shark"], "Blue whale")
    ],

    "Science": [
        ("How many elements are in the periodic table?",
         ["116", "117", "118", "119"], "118"),
        ("Which gas do plants absorb?",
         ["Oxygen", "Nitrogen", "Carbon dioxide", "Hydrogen"],
         "Carbon dioxide"),
        ("What is the chemical symbol for gold?",
         ["Ag", "Au", "Fe", "Cu"], "Au"),
        ("What is the basic unit of life?",
         ["Atom", "Cell", "Organ", "Tissue"], "Cell")
    ],

    "Mathematics": [
        ("What is 12 × 8?",
         ["86", "92", "96", "108"], "96"),
        ("What is the square root of 144?",
         ["10", "11", "12", "14"], "12"),
        ("What is 25% of 200?",
         ["25", "40", "50", "75"], "50"),
        ("What is 15 + 27?",
         ["40", "41", "42", "43"], "42")
    ],

    "Technology": [
        ("What does CPU stand for?",
         ["Central Processing Unit", "Computer Personal Unit",
          "Central Program Utility", "Control Processing User"],
         "Central Processing Unit"),
        ("Which language is commonly used for web page structure?",
         ["Python", "HTML", "C++", "Java"], "HTML"),
        ("What does AI stand for?",
         ["Automatic Internet", "Artificial Intelligence",
          "Advanced Information", "Applied Internet"],
         "Artificial Intelligence"),
        ("Which company developed Windows?",
         ["Apple", "Google", "Microsoft", "IBM"], "Microsoft")
    ],

    "History": [
        ("In which year did World War II end?",
         ["1943", "1944", "1945", "1946"], "1945"),
        ("Who was the first person to walk on the Moon?",
         ["Yuri Gagarin", "Neil Armstrong",
          "Buzz Aldrin", "John Glenn"], "Neil Armstrong"),
        ("Which ancient civilization built the pyramids at Giza?",
         ["Romans", "Greeks", "Egyptians", "Persians"], "Egyptians"),
        ("Where did the Renaissance begin?",
         ["France", "Italy", "Germany", "England"], "Italy")
    ],

    "Geography": [
        ("What is the largest continent?",
         ["Africa", "Europe", "Asia", "Australia"], "Asia"),
        ("What is the capital of Japan?",
         ["Seoul", "Beijing", "Tokyo", "Bangkok"], "Tokyo"),
        ("Which is the longest river in South America?",
         ["Nile", "Amazon", "Danube", "Yangtze"], "Amazon"),
        ("Which country has the city of Istanbul?",
         ["Greece", "Turkey", "Egypt", "Italy"], "Turkey")
    ]
}

# ==========================================
# LEVEL SETTINGS
# ==========================================

level_settings = {
    "Beginner": 1,
    "Intermediate": 2,
    "Advanced": 3
}

# ==========================================
# GAME VARIABLES
# ==========================================

current_question = 0
score = 0
quiz_questions = []
player_name = ""
selected_category = ""
selected_level = ""
answered = False

# ==========================================
# MAIN WINDOW
# ==========================================

root = tk.Tk()
root.title("Quiz Master | CodeWithXonzoda")
root.geometry("850x700")
root.configure(bg=BG)
root.resizable(False, False)

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Custom.Horizontal.TProgressbar",
    troughcolor=PANEL,
    background=ACCENT,
    thickness=12
)

# ==========================================
# CLEAR WINDOW
# ==========================================

def clear_window():
    for widget in root.winfo_children():
        widget.destroy()


# ==========================================
# START SCREEN
# ==========================================

def start_screen():

    clear_window()

    tk.Label(
        root,
        text="QUIZ MASTER",
        font=("Arial", 34, "bold"),
        fg=WHITE,
        bg=BG
    ).pack(pady=(30, 5))

    tk.Label(
        root,
        text="Challenge your knowledge. Discover your potential.",
        font=("Arial", 12),
        fg=MUTED,
        bg=BG
    ).pack(pady=5)

    form = tk.Frame(root, bg=PANEL, padx=40, pady=25)
    form.pack(pady=25)

    tk.Label(
        form,
        text="PLAYER INFORMATION",
        font=("Arial", 17, "bold"),
        fg=WHITE,
        bg=PANEL
    ).pack(pady=(0, 20))

    # PLAYER NAME
    tk.Label(
        form,
        text="Enter your name",
        font=("Arial", 11, "bold"),
        fg=MUTED,
        bg=PANEL
    ).pack(anchor="w")

    name_entry = tk.Entry(
        form,
        font=("Arial", 13),
        width=35,
        bg=BG,
        fg=WHITE,
        insertbackground=WHITE,
        relief="flat"
    )
    name_entry.pack(pady=(7, 18), ipady=8)

    # LEVEL
    tk.Label(
        form,
        text="Choose your level",
        font=("Arial", 11, "bold"),
        fg=MUTED,
        bg=PANEL
    ).pack(anchor="w")

    level_var = tk.StringVar(value="Beginner")

    level_menu = ttk.Combobox(
        form,
        textvariable=level_var,
        values=["Beginner", "Intermediate", "Advanced"],
        state="readonly",
        font=("Arial", 12),
        width=32
    )
    level_menu.pack(pady=(7, 18), ipady=5)

    # CATEGORY
    tk.Label(
        form,
        text="Choose quiz category",
        font=("Arial", 11, "bold"),
        fg=MUTED,
        bg=PANEL
    ).pack(anchor="w")

    category_var = tk.StringVar(value="General Knowledge")

    category_menu = ttk.Combobox(
        form,
        textvariable=category_var,
        values=list(question_bank.keys()),
        state="readonly",
        font=("Arial", 12),
        width=32
    )
    category_menu.pack(pady=(7, 15), ipady=5)

    def begin():

        global player_name, selected_level, selected_category

        player_name = name_entry.get().strip()
        selected_level = level_var.get()
        selected_category = category_var.get()

        if not player_name:
            error_label.config(
                text="Please enter your name!",
                fg=RED
            )
            return

        start_quiz()

    error_label = tk.Label(
        form,
        text="",
        font=("Arial", 10),
        bg=PANEL
    )
    error_label.pack(pady=5)

    tk.Button(
        form,
        text="START QUIZ",
        font=("Arial", 14, "bold"),
        bg=ACCENT,
        fg=WHITE,
        activebackground="#554CEB",
        activeforeground=WHITE,
        width=25,
        height=2,
        bd=0,
        cursor="hand2",
        command=begin
    ).pack(pady=15)

    tk.Label(
        root,
        text="Created by codewithxonzoda",
        font=("Arial", 10),
        fg=MUTED,
        bg=BG
    ).pack(side="bottom", pady=15)


# ==========================================
# START QUIZ
# ==========================================

def start_quiz():

    global current_question, score, quiz_questions

    current_question = 0
    score = 0

    # Select questions from chosen category
    available = question_bank[selected_category]

    quiz_questions = available.copy()
    random.shuffle(quiz_questions)

    # Each level has a different number of questions
    count = min(
        len(quiz_questions),
        2 if selected_level == "Beginner"
        else 3 if selected_level == "Intermediate"
        else 4
    )

    quiz_questions = quiz_questions[:count]

    show_question()


# ==========================================
# SHOW QUESTION
# ==========================================

def show_question():

    global answered

    answered = False
    clear_window()

    question, options, correct = quiz_questions[current_question]

    header = tk.Frame(root, bg=BG)
    header.pack(fill="x", padx=40, pady=25)

    tk.Label(
        header,
        text="QUIZ MASTER",
        font=("Arial", 18, "bold"),
        fg=WHITE,
        bg=BG
    ).pack(side="left")

    tk.Label(
        header,
        text=f"{player_name} | {selected_level}",
        font=("Arial", 11, "bold"),
        fg=MUTED,
        bg=BG
    ).pack(side="right")

    tk.Label(
        root,
        text=f"{selected_category}     •     QUESTION {current_question + 1}/{len(quiz_questions)}",
        font=("Arial", 11, "bold"),
        fg=ACCENT,
        bg=BG
    ).pack(pady=10)

    progress = ttk.Progressbar(
        root,
        style="Custom.Horizontal.TProgressbar",
        maximum=len(quiz_questions),
        value=current_question,
        length=750
    )
    progress.pack(pady=10)

    panel = tk.Frame(root, bg=PANEL, padx=30, pady=35)
    panel.pack(fill="x", padx=40, pady=30)

    tk.Label(
        panel,
        text=question,
        font=("Arial", 20, "bold"),
        fg=WHITE,
        bg=PANEL,
        wraplength=680,
        justify="center"
    ).pack(pady=15)

    options_frame = tk.Frame(root, bg=BG)
    options_frame.pack(fill="x", padx=65)

    global feedback_label

    feedback_label = tk.Label(
        root,
        text="Select your answer",
        font=("Arial", 11),
        fg=MUTED,
        bg=BG
    )
    feedback_label.pack(pady=15)

    shuffled = options.copy()
    random.shuffle(shuffled)

    for index, option in enumerate(shuffled):

        tk.Button(
            options_frame,
            text=f"{chr(65 + index)}.  {option}",
            font=("Arial", 12, "bold"),
            bg=PANEL,
            fg=WHITE,
            activebackground=ACCENT,
            activeforeground=WHITE,
            bd=0,
            cursor="hand2",
            height=2,
            anchor="w",
            padx=20,
            command=lambda answer=option: check_answer(answer)
        ).pack(fill="x", pady=6)


# ==========================================
# CHECK ANSWER
# ==========================================

def check_answer(selected_answer):

    global score, answered

    if answered:
        return

    answered = True

    correct_answer = quiz_questions[current_question][2]

    if selected_answer == correct_answer:

        score += 1

        feedback_label.config(
            text="CORRECT! Well done!",
            fg=GREEN
        )

    else:

        feedback_label.config(
            text=f"INCORRECT! Answer: {correct_answer}",
            fg=RED
        )

    root.after(1200, next_question)


# ==========================================
# NEXT QUESTION
# ==========================================

def next_question():

    global current_question

    current_question += 1

    if current_question < len(quiz_questions):
        show_question()
    else:
        show_results()


# ==========================================
# RESULTS
# ==========================================

def show_results():

    clear_window()

    total = len(quiz_questions)
    percentage = (score / total) * 100

    if percentage == 100:
        message = "PERFECT SCORE!"
        result_color = GREEN
    elif percentage >= 75:
        message = "EXCELLENT PERFORMANCE!"
        result_color = GREEN
    elif percentage >= 50:
        message = "GOOD EFFORT!"
        result_color = YELLOW
    else:
        message = "KEEP PRACTISING!"
        result_color = RED

    tk.Label(
        root,
        text="QUIZ COMPLETED!",
        font=("Arial", 30, "bold"),
        fg=WHITE,
        bg=BG
    ).pack(pady=(60, 10))

    tk.Label(
        root,
        text=f"Congratulations, {player_name}!",
        font=("Arial", 17),
        fg=MUTED,
        bg=BG
    ).pack(pady=10)

    tk.Label(
        root,
        text=message,
        font=("Arial", 19, "bold"),
        fg=result_color,
        bg=BG
    ).pack(pady=15)

    tk.Label(
        root,
        text=f"{score} / {total}",
        font=("Arial", 55, "bold"),
        fg=WHITE,
        bg=BG
    ).pack(pady=10)

    tk.Label(
        root,
        text=f"Accuracy: {percentage:.1f}%",
        font=("Arial", 18, "bold"),
        fg=ACCENT,
        bg=BG
    ).pack(pady=10)

    tk.Label(
        root,
        text=f"Category: {selected_category}\nLevel: {selected_level}\nCorrect answers: {score}\nIncorrect answers: {total-score}",
        font=("Arial", 13),
        fg=MUTED,
        bg=BG,
        justify="center"
    ).pack(pady=15)

    tk.Button(
        root,
        text="PLAY AGAIN",
        font=("Arial", 14, "bold"),
        bg=ACCENT,
        fg=WHITE,
        width=22,
        height=2,
        bd=0,
        cursor="hand2",
        command=start_screen
    ).pack(pady=15)

    tk.Label(
        root,
        text="Created by codewithxonzoda",
        font=("Arial", 9),
        fg=MUTED,
        bg=BG
    ).pack(side="bottom", pady=15)


# ==========================================
# RUN
# ==========================================

start_screen()
root.mainloop()
