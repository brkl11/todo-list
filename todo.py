import json

try:
    with open("tasks.json", "r") as file:
        tasks = json.load(file)
except FileNotFoundError:
    tasks = []

print("Commands: add  |  done  |  list  |  delete  |  quit")

while True:
    command = input("> ")

    if command == "add":
        new_task = input("Enter a new task: ")
        tasks.append({"text": new_task, "done": False})
        print("Task added")

    elif command == "list":
        print("Your tasks: ")
        for number, task in enumerate(tasks, start=1):
            if task["done"]:
                mark = "[x]"
            else:
                mark = "[ ]"
            print(f"{number}. {mark} {task['text']}")

    elif command == "done":
        number = input("Which task number is done? ")
        index = int(number) - 1
        tasks[index]["done"] = True
        print("Task marked as done")

    elif command == "delete":
        number = input("Which task number do you want to delete? ")
        index = int(number) - 1
        removed = tasks.pop(index)
        print("Task deleted:", removed["text"])

    elif command == "quit":
        with open("tasks.json", "w") as file:
            json.dump(tasks, file)
        break

    else:
        print("Unknown command. Please try again.")