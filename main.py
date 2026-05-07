import customtkinter as ctk 
import time
import threading
import random
import winsound
import os
import json


ctk.set_appearance_mode("dark")


BG = "#0b0b0b"
CARD = "#141414"
ACCENT = "#f26440"
HOVER = "#d9532f"
TEXT = "#ffffff"


SAVE_FILE = "save.json"


# ================= QUESTIONS =================
question_bank = {
    "Beginner": [
        (1, "What symbol ends a statement in C++?", ["A. ;", "B. :", "C. ,"], "A"),
        (2, "What is 2 + 2?", ["A. 3", "B. 4", "C. 5"], "B"),
        (3, "Which keyword is used to define a function in Python?", ["A. func", "B. define", "C. def"], "C"),
        (4, "What does HTML stand for?", ["A. Hyper Text Markup Language", "B. High Text Machine Language", "C. Home Tool Markup Language"], "A"),
        (5, "Which symbol is used for comments in Python?", ["A. //", "B. #", "C. <!-- -->"], "B"),
        (6, "What data type is 'Hello'?", ["A. int", "B. string", "C. float"], "B"),
        (7, "Which keyword is used for loops in Python?", ["A. loop", "B. for", "C. repeat"], "B"),
        (8, "Which is used to display output in Python?", ["A. echo", "B. print", "C. show"], "B"),
        (9, "What is the correct file extension for Python?", ["A. .pt", "B. .py", "C. .pyt"], "B"),
        (10, "Which operator is used for assignment?", ["A. =", "B. ==", "C. :="], "A"),
    ],


    "Intermediate": [
        (11, "What is a pointer?", ["A. Loop", "B. Memory address", "C. Function"], "B"),
        (12, "Which data structure uses LIFO?", ["A. Queue", "B. Stack", "C. Tree"], "B"),
        (13, "Which loop is guaranteed to run at least once?", ["A. for", "B. while", "C. do-while"], "C"),
        (14, "What does OOP stand for?", ["A. Object Oriented Programming", "B. Output Operation Process", "C. Object Open Program"], "A"),
        (15, "Which is a Python list symbol?", ["A. ()", "B. []", "C. {}"], "B"),
        (16, "What is recursion?", ["A. Loop inside loop", "B. Function calling itself", "C. Variable loop"], "B"),
        (17, "Which keyword defines a class in Python?", ["A. class", "B. def", "C. struct"], "A"),
        (18, "Which is used for conditional statements?", ["A. if", "B. loop", "C. def"], "A"),
        (19, "What does IDE stand for?", ["A. Integrated Development Environment", "B. Internal Data Editor", "C. Input Debug Engine"], "A"),
        (20, "Which is NOT a data structure?", ["A. Array", "B. Stack", "C. Compile"], "C"),
    ],


    "Expert": [
        (21, "Queue follows?", ["A. LIFO", "B. FIFO", "C. Random"], "B"),
        (22, "What is the average time complexity of binary search?", ["A. O(n)", "B. O(log n)", "C. O(n log n)"], "B"),
        (23, "Which traversal visits Root, Left, Right?", ["A. Inorder", "B. Postorder", "C. Preorder"], "C"),
        (24, "What is hashing used for?", ["A. Sorting", "B. Fast lookup", "C. Looping"], "B"),
        (25, "Which data structure uses FIFO?", ["A. Stack", "B. Queue", "C. Tree"], "B"),
        (26, "What is the time complexity of linear search?", ["A. O(1)", "B. O(n)", "C. O(log n)"], "B"),
        (27, "Which structure uses LIFO?", ["A. Queue", "B. Stack", "C. Graph"], "B"),
        (28, "DFS uses which structure?", ["A. Queue", "B. Stack", "C. Array"], "B"),
        (29, "BFS uses which structure?", ["A. Queue", "B. Stack", "C. Recursion"], "A"),
        (30, "Which is a balanced tree?", ["A. AVL Tree", "B. Array", "C. Linked List"], "A"),
    ]
}


# ================= STATE =================
alarms = []
difficulty_selected = "Beginner"
wrong_tracker = {}
correct_tracker = {}


# ================= SAVE SYSTEM =================
def load_data():
    global difficulty_selected, correct_tracker, wrong_tracker


    if os.path.exists(SAVE_FILE):
        with open(SAVE_FILE, "r") as f:
            data = json.load(f)
            difficulty_selected = data.get("difficulty", "Beginner")
            correct_tracker = data.get("correct_tracker", {})
            wrong_tracker = data.get("wrong_tracker", {})




def save_data():
    data = {
        "difficulty": difficulty_selected,
        "correct_tracker": correct_tracker,
        "wrong_tracker": wrong_tracker
    }


    with open(SAVE_FILE, "w") as f:
        json.dump(data, f, indent=4)




def reset_data():
    global difficulty_selected, correct_tracker, wrong_tracker, alarms


    difficulty_selected = "Beginner"
    correct_tracker = {}
    wrong_tracker = {}
    alarms = []


    if os.path.exists(SAVE_FILE):
        os.remove(SAVE_FILE)


# ================= SOUND =================
def start_alarm():
    try:
        if os.path.exists("alarm.wav"):
            winsound.PlaySound(
                "alarm.wav",
                winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_LOOP
            )
        else:
            winsound.MessageBeep()
    except:
        winsound.MessageBeep()




def stop_alarm():
    try:
        winsound.PlaySound(None, winsound.SND_PURGE)
    except:
        pass


# ================= APP =================
class CodeWake(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.iconbitmap("alarmlogo.ico") 

        self.geometry("420x650")
        self.title("CodeWake")
        self.configure(fg_color=BG)


        load_data()


        self.alarm_active = False


        self.container = ctk.CTkFrame(self, fg_color=BG)
        self.container.pack(fill="both", expand=True)


        self.show_splash()


        threading.Thread(target=self.check_alarm, daemon=True).start()


    # ================= SWITCH =================
    def switch(self, func):
        for w in self.container.winfo_children():
            w.destroy()
        func()


    # ================= SPLASH =================
    def show_splash(self):
        self.switch(self._splash)


    def _splash(self):
        ctk.CTkLabel(
            self.container,
            text="CodeWake",
            font=("Arial", 32),
            text_color=ACCENT
        ).pack(pady=200)


        if os.path.exists(SAVE_FILE):
            ctk.CTkButton(
                self.container,
                text="Continue",
                fg_color=ACCENT,
                hover_color=HOVER,
                command=self.show_main
            ).pack(pady=5)


            ctk.CTkButton(
                self.container,
                text="Reset Progress",
                fg_color="#333333",
                hover_color="#444444",
                command=self.reset_progress
            ).pack(pady=5)
        else:
            ctk.CTkButton(
                self.container,
                text="Start",
                fg_color=ACCENT,
                hover_color=HOVER,
                command=self.show_difficulty
            ).pack()


    def reset_progress(self):
        confirm = ctk.CTkInputDialog(
            text="Type RESET to confirm",
            title="Reset Progress"
        ).get_input()


        if confirm == "RESET":
            reset_data()
            self.show_difficulty()


    # ================= DIFFICULTY =================
    def show_difficulty(self):
        self.switch(self._diff)


    def _diff(self):
        ctk.CTkLabel(
            self.container,
            text="Choose Difficulty",
            font=("Arial", 24),
            text_color=TEXT
        ).pack(pady=40)


        for d in ["Beginner", "Intermediate", "Expert"]:
            ctk.CTkButton(
                self.container,
                text=d,
                fg_color=ACCENT,
                hover_color=HOVER,
                command=lambda x=d: self.set_diff(x)
            ).pack(pady=10)


    def set_diff(self, d):
        global difficulty_selected
        difficulty_selected = d
        save_data()
        self.show_main()


    # ================= MAIN =================
    def show_main(self):
        self.switch(self._main)


    def _main(self):
        ctk.CTkLabel(
            self.container,
            text="Alarms",
            font=("Arial", 20),
            text_color=ACCENT
        ).pack(pady=10)


        self.list_frame = ctk.CTkFrame(self.container, fg_color="transparent")
        self.list_frame.pack(fill="both", expand=True, padx=10, pady=10)


        bottom = ctk.CTkFrame(self.container, fg_color="transparent")
        bottom.pack(pady=10)


        self.hour = ctk.CTkOptionMenu(bottom, values=[f"{i:02d}" for i in range(24)])
        self.hour.pack(side="left", padx=5)


        self.minute = ctk.CTkOptionMenu(bottom, values=[f"{i:02d}" for i in range(60)])
        self.minute.pack(side="left", padx=5)


        ctk.CTkButton(
            bottom,
            text="Add Alarm",
            width=40,
            fg_color=ACCENT,
            hover_color=HOVER,
            command=self.add_alarm
        ).pack(side="left", padx=5)


        self.refresh()


    # ================= ALARMS =================
    def add_alarm(self):
        alarms.append({
            "hour": int(self.hour.get()),
            "minute": int(self.minute.get()),
            "active": True,
            "last_triggered_date": None
        })
        self.refresh()


    def toggle(self, a):
        a["active"] = not a["active"]
        self.refresh()


    def delete(self, a):
        if a in alarms:
            alarms.remove(a)
        self.refresh()


    def refresh(self):
        for w in self.list_frame.winfo_children():
            w.destroy()


        if not alarms:
            ctk.CTkLabel(
                self.list_frame,
                text="No alarms yet",
                text_color="#888888",
                font=("Arial", 15)
            ).pack(pady=20)
            return


        for a in alarms:
            row = ctk.CTkFrame(self.list_frame, fg_color=CARD, corner_radius=15)
            row.pack(fill="x", pady=5, padx=5)


            ctk.CTkLabel(
                row,
                text=f"{a['hour']:02d}:{a['minute']:02d}",
                text_color=TEXT,
                font=("Arial", 16)
            ).pack(side="left", padx=12, pady=10)


            ctk.CTkButton(
                row,
                text="🗑",
                width=35,
                fg_color="transparent",
                hover_color="#222222",
                command=lambda x=a: self.delete(x)
            ).pack(side="right", padx=5)


            ctk.CTkButton(
                row,
                text="●",
                width=35,
                fg_color=ACCENT if a["active"] else "#333333",
                hover_color=HOVER if a["active"] else "#444444",
                command=lambda x=a: self.toggle(x)
            ).pack(side="right", padx=5)


    # ================= LOOP =================
    def check_alarm(self):
        while True:
            now = time.localtime()
            current_hour = now.tm_hour
            current_minute = now.tm_min
            today = (now.tm_year, now.tm_mon, now.tm_mday)


            for a in alarms:
                if (
                    a["active"]
                    and (a["hour"], a["minute"]) == (current_hour, current_minute)
                    and a["last_triggered_date"] != today
                ):
                    a["last_triggered_date"] = today
                    self.after(0, self.trigger_alarm)


            time.sleep(1)


    # ================= QUESTION LOGIC =================
    def get_question(self, exclude_id=None):
        questions = question_bank[difficulty_selected]


        available = [q for q in questions if correct_tracker.get(q[0], 0) < 10]


        if not available:
            available = questions[:]


        if exclude_id is not None:
            filtered = [q for q in available if q[0] != exclude_id]
            if filtered:
                available = filtered


        return random.choice(available)


    def trigger_alarm(self):
        if self.alarm_active:
            return


        self.alarm_active = True
        start_alarm()


        win = ctk.CTkToplevel(self)
        win.geometry("400x420")
        win.title("Wake Up Challenge")
        win.configure(fg_color=BG)
        win.grab_set()


        win.protocol("WM_DELETE_WINDOW", lambda: None)


        ctk.CTkLabel(
            win,
            text="Answer correctly to stop the alarm",
            font=("Arial", 18),
            text_color=ACCENT
        ).pack(pady=(20, 10))


        label = ctk.CTkLabel(
            win,
            wraplength=320,
            text_color=TEXT,
            font=("Arial", 18)
        )
        label.pack(pady=20)


        frame = ctk.CTkFrame(win, fg_color="transparent")
        frame.pack(pady=10)


        status_label = ctk.CTkLabel(win, text="", text_color="#ff6666")
        status_label.pack(pady=10)


        def load(prev=None):
            q_id, text, choices, ans = self.get_question(exclude_id=prev)
            label.configure(text=text)
            status_label.configure(text="")


            for w in frame.winfo_children():
                w.destroy()


            def check(choice):
                if choice == ans:
                    correct_tracker[q_id] = correct_tracker.get(q_id, 0) + 1
                    save_data()
                    stop_alarm()
                    self.alarm_active = False
                    win.destroy()
                else:
                    wrong_tracker[q_id] = wrong_tracker.get(q_id, 0) + 1
                    save_data()
                    status_label.configure(text="Wrong answer!")
                    win.after(400, lambda: load(prev=q_id))


            for c in choices:
                ctk.CTkButton(
                    frame,
                    text=c,
                    width=220,
                    fg_color=ACCENT,
                    hover_color=HOVER,
                    command=lambda x=c[0]: check(x)
                ).pack(pady=6)


        load()


# ================= RUN =================
if __name__ == "__main__":
    app = CodeWake()
    app.mainloop()

