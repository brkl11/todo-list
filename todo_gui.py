import tkinter as tk
import json

try:
    with open("tasks.json", "r") as f:
        tasks = json.load(f)
except FileNotFoundError:
    tasks = []

window = tk.Tk()
window.title("To-Do List")
window.geometry("400x500")

task_listbox = tk.Listbox(window, font=("Arial",14))
task_listbox.pack(fill="both", expand=True, padx=10, pady=10)

task_entry = tk.Entry(window, font=("Arial",14))
task_entry.pack(fill="x", padx=10)

def save_tasks():
    with open("tasks.json", "w") as f:
        json.dump(tasks, f)
        
def refresh_task_listbox():
    task_listbox.delete(0, tk.END)
    for task in tasks:
        if task["done"]:
            mark = "x"
        else:
            mark = "[ ]"
        task_listbox.insert(tk.END, mark + " " + task['text'])

def add_task():
    new_task = task_entry.get()
    if new_task != "":
        tasks.append({"text": new_task, "done": False})
        task_entry.delete(0, tk.END)
        refresh_task_listbox()

def mark_done():
    selected = task_listbox.curselection()
    if selected:
        index = selected[0]
        tasks[index]["done"] = True
        refresh_task_listbox()

def delete_task():
    selected = task_listbox.curselection()
    if selected:
        index = selected[0]
        tasks.pop(index)
        refresh_task_listbox()

add_button = tk.Button(window, text="Add task", command=add_task)
add_button.pack(pady=10)

done_button = tk.Button(window, text="Mark as done", command=mark_done)
done_button.pack(pady=10)

delete_button = tk.Button(window, text="Delete task", command=delete_task)
delete_button.pack(pady=10)

window.mainloop()
