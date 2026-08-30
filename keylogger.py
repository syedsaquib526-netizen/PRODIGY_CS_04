import tkinter as tk
from datetime import datetime


class SimpleKeylogger:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple Keylogger - Task 04")
        self.root.geometry("650x500")

        self.log_file = "keylog.txt"
        self.key_count = 0
        self.start_time = datetime.now()

        title = tk.Label(
            root,
            text="SIMPLE KEYLOGGER",
            font=("Arial", 20, "bold")
        )
        title.pack(pady=15)

        info = tk.Label(
            root,
            text="Type only test information in this window.",
            font=("Arial", 11)
        )
        info.pack()

        self.status = tk.Label(
            root,
            text="Status: Logging",
            font=("Arial", 11)
        )
        self.status.pack(pady=8)

        self.text_area = tk.Text(
            root,
            font=("Consolas", 13),
            height=12,
            width=60
        )
        self.text_area.pack(padx=20, pady=10)

        self.text_area.bind("<KeyPress>", self.record_key)

        button_frame = tk.Frame(root)
        button_frame.pack(pady=10)

        tk.Button(
            button_frame,
            text="Save Log",
            command=self.save_log,
            width=15
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            button_frame,
            text="Clear",
            command=self.clear_text,
            width=15
        ).grid(row=0, column=1, padx=5)

        tk.Button(
            button_frame,
            text="Exit",
            command=self.exit_program,
            width=15
        ).grid(row=0, column=2, padx=5)

        self.counter = tk.Label(
            root,
            text="Keys recorded: 0"
        )
        self.counter.pack(pady=5)

        self.text_area.focus_set()

    def record_key(self, event):
        self.key_count += 1

        timestamp = datetime.now().strftime("%H:%M:%S")

        if event.keysym == "space":
            key = "[SPACE]"
        elif event.keysym == "Return":
            key = "[ENTER]"
        elif event.keysym == "BackSpace":
            key = "[BACKSPACE]"
        elif event.keysym == "Tab":
            key = "[TAB]"
        else:
            key = event.keysym

        with open(self.log_file, "a", encoding="utf-8") as file:
            file.write(f"{timestamp} - {key}\n")

        self.counter.config(
            text=f"Keys recorded: {self.key_count}"
        )

    def save_log(self):
        with open(self.log_file, "a", encoding="utf-8") as file:
            file.write("\n--- Log saved ---\n")

        self.status.config(text="Status: Log saved successfully")

    def clear_text(self):
        self.text_area.delete("1.0", tk.END)
        self.status.config(text="Status: Text cleared")

    def exit_program(self):
        with open(self.log_file, "a", encoding="utf-8") as file:
            file.write(
                f"\n--- Session ended: "
                f"{datetime.now()} ---\n"
            )

        self.root.destroy()


root = tk.Tk()
app = SimpleKeylogger(root)
root.mainloop()