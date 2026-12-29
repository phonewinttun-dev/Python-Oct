import json

# Basic Pattern (Manual open / write / close)
# f = open("notes.txt", "w", encoding="utf-8")  # open(file_name, mode, encoding)
# f.write("မင်္ဂလာပါ တောသားတွေ\n")
# f.close()


# Context Manager (with open)

# BAD / AVOID: Manual open/close (crashes before f.close() is reached)
# f = open("notes.txt", "w", encoding="utf-8")
# f.write("Hello\n")
# # x = 1 / 0
# f.close()

# # RECOMMENDED: with statement (auto-closes file safely)
# with open("notes.txt", "w", encoding="utf-8") as f:
#     f.write("Hello\n")
#     f.write("Auto-closed safely!\n")


# Writing ("w") and Appending ("a")

# Step 1: Write Mode ("w")
# with open("notes.txt", "w", encoding="utf-8") as f:
#     f.write("Write Mode Example\n")
#     f.write("Hello Technortal\n")

# Step 2: Append Mode ("a")
# with open("notes.txt", "a", encoding="utf-8") as f:
#     f.write("JSON Save & Load\n")


# 3 Ways to Read a Text File

# 1. f.read() - reads entire file as one string
# with open("notes.txt", "r", encoding="utf-8") as f:
#     text = f.read()
#     print(text)

# 2. f.readlines() - reads lines into a list
# with open("notes.txt", "r", encoding="utf-8") as f:
#     lines = f.readlines()
#     print(lines[0])
#     print(lines[1])
#     print(lines[2])
# # open file (line) -> convert line to list -> loop the list -> print each line(index)

# # 3. for line in f (Best) - reads line by line, memory efficient
# with open("notes.txt", "r", encoding="utf-8") as f:
#     for line in f:
#         print(line.strip())


# # Encoding ("utf-8")
# # open("notes.txt", "w")

# # GOOD everywhere (Windows / Mac / Linux):
# # open("notes.txt", "w", encoding="utf-8")


# Defensive Coding (try / except FileNotFoundError) ---

# BAD: Without error handling -> Program crashes with FileNotFoundError
# with open("missing_notes.txt", "r", encoding="utf-8") as f:
#     text = f.read()

# GOOD: Safe with try / except
# try:
#     with open("missing_notes.txt", "r", encoding="utf-8") as f:
#         text = f.read()
# except FileNotFoundError:
#     print("No file found. Creating a new file...")
#     text = ""

# # Writing JSON (json.dump)
# expenses = [
#     {"item": "Coffee", "amount": 3500, "paid": True, "note": None},
#     {"item": "Taxi", "amount": 5000, "paid": True, "note": "Work to home"},
# ]

# with open("expenses.json", "w", encoding="utf-8") as f:
#     json.dump(expenses, f, indent=2, ensure_ascii=False)


# Reading JSON (json.load) & dumps / loads

# with open("expenses.json", "r", encoding="utf-8") as f:
#     loaded = json.load(f)

# print(type(loaded))
# print(loaded[0]["item"], "->", loaded[0]["amount"])
# total = sum(e["amount"] for e in loaded)
# print("Total:", total, "MMK")

# # String example (no file needed): dumps / loads
# s = json.dumps({"name": "Aung", "score": 95})
# obj = json.loads(s)


# Read -> Modify -> Write Pattern
# read json
def load_tasks(filepath):
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


# write json
def save_tasks(filepath, tasks):
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2, ensure_ascii=False)


# 1. Read -> 2. Modify in Python -> 3. Write back
tasks = load_tasks("tasks.json")
tasks.append({"title": "File Handling လေ့ကျင့်မယ်", "done": False})
save_tasks("tasks.json", tasks)

# read tasks.json
# if tasks.json doesn't exist, create tasks.json
# write new task to tasks.json or append new tasks.
# save tasks.json
