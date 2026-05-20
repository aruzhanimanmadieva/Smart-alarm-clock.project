import tkinter as tk
from tkinter import messagebox
import random
from data_manager import DataManager

# BASE TASK CLASS
class GameTask:

    def __init__(self, game_window, app):
        self.game_window = game_window
        self.app = app

    def clear_window(self):

        for widget in self.game_window.winfo_children():
            widget.destroy()

    def show_fail(self, label):

        label.config(text=random.choice(self.app.memes))
        self.app.shake_window(self.game_window)

    def start(self):
        pass


# GUESS NUMBER TASK
class GuessNumberTask(GameTask):

    def start(self):

        self.clear_window()

        secret_number = random.randint(1, 10)

        tk.Label(
            self.game_window,
            text="🎯 Guess Number (1-10)",
            font=("Arial", 18, "bold"),
            fg="#00FFCC",
            bg="#1A1A1A"
        ).pack(pady=25)

        result = tk.Label(
            self.game_window,
            text="",
            bg="#1A1A1A",
            fg="white"
        )
        result.pack()

        entry = tk.Entry(
            self.game_window,
            font=("Arial", 16),
            justify="center"
        )
        entry.pack(pady=15)

        def check():

            try:

                if int(entry.get()) == secret_number:

                    math_task = MathTask(self.game_window, self.app)
                    math_task.start()

                else:
                    self.show_fail(result)

            except ValueError:
                self.show_fail(result)

        tk.Button(
            self.game_window,
            text="SUBMIT",
            font=("Arial", 12, "bold"),
            bg="#00FFCC",
            command=check
        ).pack(pady=20)


# MATH TASK
class MathTask(GameTask):

    def start(self):

        self.clear_window()

        tasks = [
            {"q": "5 + 7 = ?", "a": "12"},
            {"q": "9 × 2 = ?", "a": "18"},
            {"q": "10 - 3 = ?", "a": "7"},
            {"q": "15 ÷ 3 = ?", "a": "5"}
        ]

        task = random.choice(tasks)

        tk.Label(
            self.game_window,
            text=task["q"],
            font=("Arial", 18, "bold"),
            fg="#00FFCC",
            bg="#1A1A1A"
        ).pack(pady=25)

        result = tk.Label(
            self.game_window,
            text="",
            bg="#1A1A1A",
            fg="white"
        )
        result.pack()

        entry = tk.Entry(
            self.game_window,
            font=("Arial", 16),
            justify="center"
        )
        entry.pack(pady=15)

        def check():

            if entry.get().strip() == task["a"]:

                history_task = HistoryTask(self.game_window, self.app)
                history_task.start()

            else:
                self.show_fail(result)

        tk.Button(
            self.game_window,
            text="SUBMIT",
            font=("Arial", 12, "bold"),
            bg="#00FFCC",
            command=check
        ).pack(pady=20)


#  HISTORY TASK
class HistoryTask(GameTask):

    def start(self):

        self.clear_window()

        questions = [
            {
"q": "1916 жылы не болды?",
                "options": [
                    "A) Тәуелсіздік",
                    "B) Көтеріліс",
                    "C) Соғыс"
                ],
                "answer": "B"
            },
            {
                "q": "Қазақстан астанасы?",
                "options": [
                    "A) Алматы",
                    "B) Шымкент",
                    "C) Астана"
                ],
                "answer": "C"
            }
        ]

        question = random.choice(questions)

        tk.Label(
            self.game_window,
            text=question["q"],
            font=("Arial", 16, "bold"),
            fg="#00FFCC",
            bg="#1A1A1A",
            wraplength=350
        ).pack(pady=15)

        var = tk.StringVar()

        for option in question["options"]:

            tk.Radiobutton(
                self.game_window,
                text=option,
                variable=var,
                value=option[0],
                fg="white",
                bg="#1A1A1A",
                selectcolor="#333333"
            ).pack(anchor="w")

        result = tk.Label(
            self.game_window,
            text="",
            bg="#1A1A1A",
            fg="white"
        )
        result.pack(pady=10)

        def check():

            if var.get() == question["answer"]:

                self.app.alarm_running = False

                # SAVE DATA
                self.app.data["wins"] += 1

                if self.app.current_score > self.app.data["best_score"]:
                    self.app.data["best_score"] = self.app.current_score

                DataManager.save_data(self.app.data)

                messagebox.showinfo(
                    "WIN",
                    "🔥 You woke up successfully!"
                )

                self.game_window.destroy()

            else:
                self.show_fail(result)

        tk.Button(
            self.game_window,
            text="SUBMIT",
            font=("Arial", 12, "bold"),
            bg="#00FFCC",
            command=check
        ).pack(pady=20)

