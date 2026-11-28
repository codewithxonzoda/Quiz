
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
YELLOW = "#FFC857"

# ==========================================
# QUESTION DATABASE
# ==========================================

question_bank = {

    "General Knowledge": [
        ("How many continents are there?", ["5", "6", "7", "8"], "7"),
        ("What is the capital of France?", ["London", "Paris", "Berlin", "Madrid"], "Paris"),
        ("What is the largest ocean?", ["Atlantic", "Indian", "Pacific", "Arctic"], "Pacific"),
        ("Which animal is the largest mammal?", ["Elephant", "Blue whale", "Giraffe", "Shark"], "Blue whale"),
        ("How many days are there in a leap year?", ["364", "365", "366", "367"], "366"),
        ("Which planet is known as the Red Planet?", ["Venus", "Mars", "Jupiter", "Saturn"], "Mars"),
        ("What is the smallest prime number?", ["0", "1", "2", "3"], "2"),
        ("How many colors are traditionally in a rainbow?", ["5", "6", "7", "8"], "7"),
        ("Which language has the most native speakers?", ["English", "Spanish", "Mandarin Chinese", "French"], "Mandarin Chinese"),
        ("What is the fastest land animal?", ["Lion", "Horse", "Cheetah", "Tiger"], "Cheetah")
    ],

    "Science": [
        ("How many elements are in the periodic table?", ["116", "117", "118", "119"], "118"),
        ("Which gas do plants absorb?", ["Oxygen", "Nitrogen", "Carbon dioxide", "Hydrogen"], "Carbon dioxide"),
        ("What is the chemical symbol for gold?", ["Ag", "Au", "Fe", "Cu"], "Au"),
        ("What is the basic unit of life?", ["Atom", "Cell", "Organ", "Tissue"], "Cell"),
        ("Which organ pumps blood around the body?", ["Lungs", "Brain", "Heart", "Kidneys"], "Heart"),
        ("What force keeps planets in orbit around the Sun?", ["Friction", "Gravity", "Magnetism", "Electricity"], "Gravity"),
        ("What is the boiling point of water at sea level?", ["50°C", "75°C", "100°C", "150°C"], "100°C"),
        ("Which part of a plant absorbs water?", ["Leaves", "Flowers", "Roots", "Stem"], "Roots"),
        ("What is the nearest star to Earth?", ["Sirius", "The Sun", "Proxima Centauri", "Polaris"], "The Sun"),
        ("Which vitamin can the body produce with sunlight exposure?", ["Vitamin A", "Vitamin B12", "Vitamin C", "Vitamin D"], "Vitamin D")
    ],

    "Mathematics": [
        ("What is 12 × 8?", ["86", "92", "96", "108"], "96"),
        ("What is the square root of 144?", ["10", "11", "12", "14"], "12"),
        ("What is 25% of 200?", ["25", "40", "50", "75"], "50"),
        ("What is 15 + 27?", ["40", "41", "42", "43"], "42"),
        ("What is 15 × 6?", ["80", "85", "90", "95"], "90"),
        ("What is 144 ÷ 12?", ["10", "11", "12", "13"], "12"),
        ("What is 2 to the power of 5?", ["16", "24", "32", "64"], "32"),
        ("What is the perimeter of a square with sides of 5 cm?", ["10 cm", "15 cm", "20 cm", "25 cm"], "20 cm"),
        ("What is 3/4 expressed as a percentage?", ["25%", "50%", "75%", "80%"], "75%"),
        ("Solve: 5x = 45", ["5", "8", "9", "10"], "9")
    ],

    "Technology": [
        ("What does CPU stand for?", ["Central Processing Unit", "Computer Personal Unit", "Central Program Utility", "Control Processing User"], "Central Processing Unit"),
        ("Which language is commonly used for web page structure?", ["Python", "HTML", "C++", "Java"], "HTML"),
        ("What does AI stand for?", ["Automatic Internet", "Artificial Intelligence", "Advanced Information", "Applied Internet"], "Artificial Intelligence"),
        ("Which company developed Windows?", ["Apple", "Google", "Microsoft", "IBM"], "Microsoft"),
        ("What does RAM stand for?", ["Random Access Memory", "Read Access Machine", "Rapid Action Memory", "Remote Access Module"], "Random Access Memory"),
        ("Which of these is a programming language?", ["Python", "Photoshop", "Windows", "Google"], "Python"),
        ("What does URL stand for?", ["Uniform Resource Locator", "Universal Reading Link", "User Reference Location", "Unified Resource Language"], "Uniform Resource Locator"),
        ("Which device is used to connect computers to a network?", ["Printer", "Router", "Scanner", "Monitor"], "Router"),
        ("What is the main function of an operating system?", ["Edit photos", "Manage computer resources", "Create websites", "Print documents"], "Manage computer resources"),
        ("What does HTML stand for?", ["HyperText Markup Language", "HighText Machine Language", "HyperTool Multi Language", "Home Tool Markup Language"], "HyperText Markup Language")
    ],

    "History": [
        ("In which year did World War II end?", ["1943", "1944", "1945", "1946"], "1945"),
        ("Who was the first person to walk on the Moon?", ["Yuri Gagarin", "Neil Armstrong", "Buzz Aldrin", "John Glenn"], "Neil Armstrong"),
        ("Which ancient civilization built the pyramids at Giza?", ["Romans", "Greeks", "Egyptians", "Persians"], "Egyptians"),
        ("Where did the Renaissance begin?", ["France", "Italy", "Germany", "England"], "Italy"),
        ("In which year did World War I begin?", ["1912", "1914", "1916", "1918"], "1914"),
        ("Who was the first president of the United States?", ["Abraham Lincoln", "George Washington", "John Adams", "Thomas Jefferson"], "George Washington"),
        ("Which empire built the Colosseum?", ["Ottoman", "Roman", "Mongol", "Persian"], "Roman"),
        ("In which year did the Berlin Wall fall?", ["1985", "1987", "1989", "1991"], "1989"),
        ("Who discovered penicillin?", ["Isaac Newton", "Alexander Fleming", "Louis Pasteur", "Albert Einstein"], "Alexander Fleming"),
        ("Which ancient civilization developed democracy in Athens?", ["Romans", "Greeks", "Egyptians", "Chinese"], "Greeks")
    ],

    "Geography": [
        ("What is the largest continent?", ["Africa", "Europe", "Asia", "Australia"], "Asia"),
        ("What is the capital of Japan?", ["Seoul", "Beijing", "Tokyo", "Bangkok"], "Tokyo"),
        ("Which is the longest river in South America?", ["Nile", "Amazon", "Danube", "Yangtze"], "Amazon"),
        ("Which country has the city of Istanbul?", ["Greece", "Turkey", "Egypt", "Italy"], "Turkey"),
        ("What is the largest hot desert in the world?", ["Gobi", "Sahara", "Kalahari", "Arabian"], "Sahara"),
        ("Which country is famous for the Eiffel Tower?", ["Italy", "Spain", "France", "Germany"], "France"),
        ("What is the capital of Australia?", ["Sydney", "Melbourne", "Canberra", "Perth"], "Canberra"),
        ("Which ocean lies between Africa and Australia?", ["Atlantic", "Pacific", "Indian", "Arctic"], "Indian"),
        ("Mount Everest is located in which mountain range?", ["Andes", "Alps", "Himalayas", "Rockies"], "Himalayas"),
        ("Which country has the largest population?", ["India", "United States", "Russia", "Japan"], "India")
    ]
}

# ==========================================
# LEVEL SETTINGS
# ==========================================

level_settings = {
    "Beginner": 5,
    "Intermediate": 7,
    "Advanced": 10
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
        values=list(level_settings.keys()),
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

    available = question_bank[selected_category].copy()
    random.shuffle(available)

    count = level_settings[selected_level]

    quiz_questions = available[:count]

    show_question()


# ==========================================
# SHOW QUESTION
# ==========================================

def show_question():

    global answered, feedback_label

    answered = False
    clear_window()

    question, options, correct = quiz_questions[current_question]

    # HEADER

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

    # QUESTION NUMBER

    tk.Label(
        root,
        text=f"{selected_category}     •     QUESTION {current_question + 1}/{len(quiz_questions)}",
        font=("Arial", 11, "bold"),
        fg=ACCENT,
        bg=BG
    ).pack(pady=10)

    # PROGRESS BAR

    progress = ttk.Progressbar(
        root,
        style="Custom.Horizontal.TProgressbar",
        maximum=len(quiz_questions),
        value=current_question,
        length=750
    )
    progress.pack(pady=10)

    # QUESTION PANEL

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

    # ANSWER OPTIONS

    options_frame = tk.Frame(root, bg=BG)
    options_frame.pack(fill="x", padx=65)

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

        button = tk.Button(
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
        )

        button.pack(fill="x", pady=6)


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
        text=(
            f"Category: {selected_category}\n"
            f"Level: {selected_level}\n"
            f"Correct answers: {score}\n"
            f"Incorrect answers: {total-score}"
        ),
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
# RUN GAME
# ==========================================

start_screen()
root.mainloop()
