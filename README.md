# ⏰ WakeUp.exe — Smart Alarm Clock Game

WakeUp.exe is an interactive desktop alarm clock application developed using Python and Tkinter.

The main idea of the project is simple:
the alarm cannot be turned off until the user successfully completes several mini-games and challenges.

The application combines productivity, entertainment, and game mechanics to help users wake up and stay focused.

Group name:SE-2514

Group members:Aruzhan Imanmdiyeva,Ulzhan Askar

---

# 🎮 Features

- Real-time digital clock
- Custom alarm setup
- Alarm sound system
- Interactive mini-games
- Funny meme responses for wrong answers
- Window shaking animation
- User statistics system
- JSON data saving system
- Modern dark-themed GUI
- Multiple game stages

---

# 🕹 Mini Games Included

## 1. Guess the Number
The player must guess a random number between 1 and 10.

## 2. Math Quiz
The player solves random mathematical questions.

## 3. History Quiz
The player answers history-related multiple-choice questions.

The alarm only stops after all challenges are completed successfully.

---

# 🛠 Technologies Used

- Python 3
- Tkinter
- JSON
- Threading
- playsound library
- datetime module
- random module

---

# 📂 Project Structure

WakeUp.exe/
│
├── main.py
├── game_tasks.py
├── data_manager.py
├── data.json
├── sound.mp3
├── README.md
└── screenshots/

---

# ⚙️ Installation

## Step 1 — Clone the Repository

git clone https://github.com/aruzhanimanmadieva/Smart-alarm-clock.project.git

## Step 2 — Open the Project Folder

cd wakeup-exe

## Step 3 — Install Required Library

pip install playsound

---

# ▶️ How to Run the Program

Run the following command in the terminal:

python main.py

---

# 🧠 Object-Oriented Programming (OOP)

The project follows Object-Oriented Programming principles.

## Classes Used

- AlarmClock
- GameTask
- GuessNumberTask
- MathTask
- HistoryTask
- DataManager

## Inheritance

The following classes inherit from the base GameTask class:

- GuessNumberTask
- MathTask
- HistoryTask

This helps avoid code duplication and improves code organization.

## Polymorphism

Each game task implements its own version of the start() method.

---

# 💾 Data Persistence

The application saves user statistics into a JSON file.

Saved information includes:

- Number of wins
- Number of alarms used
- Best score

The program automatically loads and saves data using the DataManager class.

---

# 🛡 Exception Handling

The application uses exception handling to prevent crashes.

Handled exceptions include:

- Invalid time input
- Missing JSON file
- Corrupted JSON file
- Invalid user answers
- Missing sound file

---

# 🧩 Code Structure

The code is divided into separate modules:

## main.py
Contains:
- Main application window
- Alarm system
- GUI logic
- Sound system

## game_tasks.py
Contains:
- All mini-game classes
- Game logic
- Question handling

## data_manager.py
Contains:
- JSON file handling
- Data loading and saving

This modular structure improves readability, maintainability, and code organization.

---

# 📸 Screenshots

- Main window
  <img width="1834" height="1019" alt="image" src="https://github.com/user-attachments/assets/c3c9d51a-dc66-4f92-a303-cc507e3f3b58" />

- Alarm setup screen
  <img width="650" height="692" alt="image" src="https://github.com/user-attachments/assets/874070c5-8d16-4e59-9a28-2a4b5a43abcd" />

- Mini-games
  <img width="1231" height="740" alt="image" src="https://github.com/user-attachments/assets/a8797db1-7716-44fd-92ec-dbb667cccb94" />
  <img width="1441" height="909" alt="image" src="https://github.com/user-attachments/assets/240f0e39-2fd1-4282-8f75-9bc2d9cda6df" />


- Statistics display
  <img width="720" height="761" alt="image" src="https://github.com/user-attachments/assets/912787aa-2b27-441d-8ab7-91c861896834" />


---

# 👥 Team Member Roles

## Aruzhan
- Alarm system implementation
- Mini-game logic development
- JSON data management
- Exception handling
- Project functionality and debugging
- OOP class implementation

## Ulzhan 
- GUI styling and visual design
- Main application structure
- README documentation
- User interface improvements
- Sound and interface integration

---

# 🚀 Future Improvements

Possible future updates:

- More mini-games
- Difficulty levels
- Better animations
- Sound settings
- User profiles
- Leaderboard system
- AI-generated questions

---

# 📚 Educational Purpose

This project was created as a final Python programming project.

The application demonstrates practical use of:

- Object-Oriented Programming
- GUI development
- File handling
- Event-driven programming
- Multithreading
- Exception handling

---

# 📄 License

This project is intended for academic and educational purposes only.
