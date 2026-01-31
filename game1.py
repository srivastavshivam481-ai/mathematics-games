import tkinter as tk
import random

score = 0
correct_answer = 0

def generate_question():
    global correct_answer

    operator = random.choice(["+", "-", "*", "/"])

    if operator == "/":
        num2 = random.randint(1, 10)
        correct_answer = random.randint(1, 10)
        num1 = num2 * correct_answer   # ensures clean division
    else:
        num1 = random.randint(1, 10)
        num2 = random.randint(1, 10)

        if operator == "+":
            correct_answer = num1 + num2
        elif operator == "-":
            correct_answer = num1 - num2
        elif operator == "*":
            correct_answer = num1 * num2

    question_label.config(text=f"{num1} {operator} {num2}")
    answer_entry.delete(0, tk.END)

def check_answer():
    global score

    try:
        user_answer = int(answer_entry.get())

        if user_answer == correct_answer:
            score += 1
            result_label.config(text="Correct ✅", fg="green")
        else:
            result_label.config(
                text=f"Wrong ❌ Correct Answer: {correct_answer}",
                fg="red"
            )

        score_label.config(text=f"Score: {score}")
        generate_question()

    except ValueError:
        result_label.config(text="Enter numbers only!", fg="orange")

# GUI setup
root = tk.Tk()
root.title("Math Game")
root.geometry("300x320")

tk.Label(root, text="Math Game", font=("Arial", 16, "bold")).pack(pady=10)

question_label = tk.Label(root, font=("Arial", 14))
question_label.pack(pady=10)

answer_entry = tk.Entry(root, font=("Arial", 12))
answer_entry.pack(pady=5)

tk.Button(root, text="Submit", command=check_answer).pack(pady=10)

result_label = tk.Label(root, text="")
result_label.pack()

score_label = tk.Label(root, text="Score: 0")
score_label.pack(pady=10)

generate_question()
root.mainloop()
