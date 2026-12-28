import tkinter as tk
from tkinter import messagebox
import json
import os

root = tk.Tk()
root.title("My To-Do List")
root.geometry("550x700")
root.configure(bg="#EAF0F6")
root.resizable(False, False)

FILE_NAME = "tasks.json"

BG = "#EAF0F6"
WHITE = "#FFFFFF"
DARK = "#243447"
BLUE = "#3498DB"
RED = "#E74C3C"
GREEN = "#27AE60"


def save_tasks():
    tasks = task_list.get(0, tk.END)
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


def load_tasks():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                tasks = json.load(file)

            for task in tasks:
                task_list.insert(tk.END, task)

        except (json.JSONDecodeError, OSError):
            messagebox.showwarning("Warning", "Unable to load saved tasks.")

    update_counter()


def update_counter():
    total = task_list.size()
    completed = sum(
        1 for task in task_list.get(0, tk.END)
        if task.startswith("✔")
    )

    counter_label.config(
        text=f"Total Tasks: {total}  |  Completed: {completed}"
    )


def add_task():
    task = task_entry.get().strip()

    if task == "":
        messagebox.showwarning("Warning", "Please enter a task!")
    else:
        task_list.insert(tk.END, task)
        task_entry.delete(0, tk.END)
        save_tasks()
        update_counter()


def delete_task():
    selected = task_list.curselection()

    if not selected:
        messagebox.showwarning("Warning", "Please select a task!")
    else:
        task_list.delete(selected[0])
        save_tasks()
        update_counter()


def mark_completed():
    selected = task_list.curselection()

    if not selected:
        messagebox.showwarning("Warning", "Please select a task!")
    else:
        index = selected[0]
        task = task_list.get(index)

        if task.startswith("✔"):
            messagebox.showinfo("Info", "Task already completed!")
        else:
            task_list.delete(index)
            task_list.insert(index, "✔ " + task)
            save_tasks()
            update_counter()


title = tk.Label(
    root,
    text="MY TO-DO LIST",
    font=("Arial", 26, "bold"),
    bg=BG,
    fg=DARK
)
title.pack(pady=(35, 5))

subtitle = tk.Label(
    root,
    text="Organize your day, achieve your goals!",
    font=("Arial", 11),
    bg=BG,
    fg="#607080"
)
subtitle.pack(pady=5)

input_frame = tk.Frame(root, bg=BG)
input_frame.pack(pady=25)

task_entry = tk.Entry(
    input_frame,
    font=("Arial", 14),
    width=30,
    bd=2,
    relief="solid"
)
task_entry.pack(pady=8, ipady=8)

task_list = tk.Listbox(
    root,
    font=("Arial", 13),
    width=42,
    height=13,
    bg=WHITE,
    fg=DARK,
    selectbackground=BLUE,
    selectforeground=WHITE,
    bd=0,
    relief="flat",
    highlightthickness=1,
    highlightbackground="#D0D9E2"
)
task_list.pack(pady=10)

counter_label = tk.Label(
    root,
    text="Total Tasks: 0  |  Completed: 0",
    font=("Arial", 11, "bold"),
    bg=BG,
    fg=DARK
)
counter_label.pack(pady=10)

button_frame = tk.Frame(root, bg=BG)
button_frame.pack(pady=10)

add_button = tk.Button(
    button_frame,
    text="ADD TASK",
    font=("Arial", 11, "bold"),
    bg=BLUE,
    fg=WHITE,
    width=15,
    bd=0,
    cursor="hand2",
    command=add_task
)
add_button.grid(row=0, column=0, padx=8, pady=8)

delete_button = tk.Button(
    button_frame,
    text="DELETE TASK",
    font=("Arial", 11, "bold"),
    bg=RED,
    fg=WHITE,
    width=15,
    bd=0,
    cursor="hand2",
    command=delete_task
)
delete_button.grid(row=0, column=1, padx=8, pady=8)

complete_button = tk.Button(
    button_frame,
    text="MARK COMPLETED",
    font=("Arial", 11, "bold"),
    bg=GREEN,
    fg=WHITE,
    width=34,
    bd=0,
    cursor="hand2",
    command=mark_completed
)
complete_button.grid(row=1, column=0, columnspan=2, pady=8)

task_entry.bind("<Return>", lambda event: add_task())

load_tasks()


def close_app():
    save_tasks()
    root.destroy()


root.protocol("WM_DELETE_WINDOW", close_app)

root.mainloop()