import tkinter as tk
from tkinter import messagebox
import os

FILENAME = "tasks_gui.txt"

def load_tasks():
    tasks = []
    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as file:
            for line in file:
                tasks.append(line.strip())
    return tasks


def save_tasks(tasks):
    with open(FILENAME, "w") as file:
        for task in tasks:
            file.write(task + "\n")


def add_task():
    task = entry.get()
    if task == "":
        messagebox.showwarning("Warning", "Please enter a task")
        return

    listbox.insert(tk.END, task)
    save_tasks(listbox.get(0, tk.END))
    entry.delete(0, tk.END)


def delete_task():
    try:
        selected = listbox.curselection()[0]
        listbox.delete(selected)
        save_tasks(listbox.get(0, tk.END))
    except IndexError:
        messagebox.showwarning("Warning", "Please select a task to delete")


def mark_done():
    try:
        selected = listbox.curselection()[0]
        task = listbox.get(selected)
        listbox.delete(selected)
        listbox.insert(selected, "✔ " + task)
        save_tasks(listbox.get(0, tk.END))
    except IndexError:
        messagebox.showwarning("Warning", "Please select a task to mark done")


root = tk.Tk()
root.title("To-Do List Application")
root.geometry("400x500")
root.config(bg="#f0f0f0")

entry = tk.Entry(root, width=30, font=("Arial", 14))
entry.pack(pady=10)

add_btn = tk.Button(root, text="Add Task", width=15, command=add_task)
add_btn.pack(pady=5)

listbox = tk.Listbox(root, width=40, height=15, font=("Arial", 12))
listbox.pack(pady=10)

frame = tk.Frame(root)
frame.pack(pady=5)

delete_btn = tk.Button(frame, text="Delete Task", command=delete_task)
delete_btn.grid(row=0, column=0, padx=5)

done_btn = tk.Button(frame, text="Mark as Done", command=mark_done)
done_btn.grid(row=0, column=1, padx=5)

tasks = load_tasks()
for task in tasks:
    listbox.insert(tk.END, task)

root.mainloop()