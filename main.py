from playsound import playsound
import threading
import time
from datetime import datetime
from data_manager import DataManager
from game_tasks import *

# MAIN APP
class AlarmClock:

    def __init__(self, root):

        self.root = root
        self.root.title("WakeUp.exe")
        self.root.geometry("520x520")
        self.root.config(bg="#121212")

        self.alarm_running = False
        self.current_score = 0

        # LOAD DATA
        self.data = DataManager.load_data()

        # MEMES
        self.memes = [
            "💀 Wake up!",
            "☠️ Try again!",
            "😭 Focus!",
            "🤡 Wrong answer!",
            "😈 No sleep!"
        ]

        # TITLE
        tk.Label(
            root,
            text="⏰ SMART ALARM CLOCK",
            font=("Helvetica", 22, "bold"),
            fg="#00FFCC",
            bg="#121212"
        ).pack(pady=20)

        tk.Label(
            root,
            text="AI Sleep Destroyer 😈",
            font=("Arial", 11),
            fg="white",
            bg="#121212"
        ).pack()

        # CLOCK
        self.clock_label = tk.Label(
            root,
            text="",
            font=("Arial", 32, "bold"),
            fg="#00FFCC",
            bg="#121212"
        )

        self.clock_label.pack(pady=20)

        # STATS
        self.stats_label = tk.Label(
            root,
            text="",
            font=("Arial", 11),
            fg="white",
            bg="#121212"
        )

        self.stats_label.pack()

        # HOUR
        self.hour_entry = tk.Entry(
            root,
            font=("Arial", 16),
            justify="center"
        )

        self.hour_entry.pack(pady=10)
        self.hour_entry.insert(0, "HH")

        # MINUTE
        self.minute_entry = tk.Entry(
            root,
            font=("Arial", 16),
            justify="center"
        )

        self.minute_entry.pack(pady=10)
        self.minute_entry.insert(0, "MM")

        # BUTTON
        tk.Button(
            root,
            text="SET ALARM",
            font=("Arial", 14, "bold"),
bg="#00FFCC",
            command=self.set_alarm
        ).pack(pady=20)

        self.status_label = tk.Label(
            root,
            text="",
            bg="#121212",
            fg="white"
        )

        self.status_label.pack()

        self.update_clock()
        self.update_stats()

    # CLOCK
    def update_clock(self):

        self.clock_label.config(
            text=datetime.now().strftime("%H:%M:%S")
        )

        self.root.after(1000, self.update_clock)

    #  STATS
    def update_stats(self):

        self.stats_label.config(
            text=f"""
Wins: {self.data['wins']}
Alarms Used: {self.data['alarms_used']}
Best Score: {self.data['best_score']}
"""
        )

    # SET ALARM
    def set_alarm(self):
        hour = self.hour_entry.get()
        minute = self.minute_entry.get()

        try:
            hour_int = int(hour)
            minute_int = int(minute)

            if hour_int < 0 or hour_int > 23:
                raise ValueError

            if minute_int < 0 or minute_int > 59:
                raise ValueError

            alarm_time = f"{hour_int:02}:{minute_int:02}"

            self.status_label.config(
                text=f"✅ Alarm set for {alarm_time}"
            )

            self.data["alarms_used"] += 1
            DataManager.save_data(self.data)
            self.update_stats()

            threading.Thread(
                target=self.check_alarm,
                args=(alarm_time,),
                daemon=True
            ).start()

        except ValueError:

            messagebox.showerror(
                "ERROR",
                "Enter valid time!"
            )

    # CHECK ALARM
    def check_alarm(self, alarm_time):

        while True:
            current_time = datetime.now().strftime("%H:%M")
            if current_time == alarm_time:
                self.start_alarm()
                break
            time.sleep(1)

    # START ALARM
    def start_alarm(self):

        self.alarm_running = True
        self.current_score = random.randint(10, 100)

        threading.Thread(
            target=self.play_sound,
            daemon=True
        ).start()

        self.show_game_window()

    # PLAY SOUND
    def play_sound(self):

        while self.alarm_running:

            try:
                playsound("sound.mp3")

            except:
                messagebox.showerror(
                    "ERROR",
                    "sound.mp3 not found!"
                )
                break

    # SHAKE WINDOW
    def shake_window(self, window):

        for _ in range(10):

            x = random.randint(-10, 10)
            y = random.randint(-10, 10)

            window.geometry(f"+{200 + x}+{200 + y}")

            window.update()

            time.sleep(0.05)

    # GAME WINDOW
    def show_game_window(self):
        game_window = tk.Toplevel(self.root)
        game_window.title("Wake Up Challenge")
        game_window.geometry("420x340")
        game_window.config(bg="#1A1A1A")
        guess_game = GuessNumberTask(game_window, self)
        guess_game.start()


# RUN APP
root = tk.Tk()

app = AlarmClock(root)

root.mainloop()