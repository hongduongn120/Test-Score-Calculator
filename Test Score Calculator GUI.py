from tkinter import *
from tkinter import messagebox, simpledialog


def calculate_averages():
    try:
        num_students = int(num_students_entry.get())
        if num_students <= 0:
            raise ValueError("The number of students must be a positive integer.")

        averages_text.delete('1.0', END)
        for student in range(1, num_students + 1):
            student_window = Toplevel(window)
            student_window.title(f"Student {student} Test Scores")
            Label(student_window, text=f"Student {student}").grid(row=0, column=0)

            scores = []

            num_tests = simpledialog.askinteger(
                "Input",f"Enter the number of test scores for Student {student}",
                minvalue=1, parent=student_window
            )
            if not num_tests:
                return

            total_score = 0
            for test in range(1, num_tests + 1):
                score = simpledialog.askinteger(
                    "Input", f"Enter score {test} for Student {student}",
                    minvalue=1, parent=student_window
                )
                if score is None:
                    return
                scores.append(score)
                total_score += score

            average = total_score / num_tests
            averages_text.insert(END, f"Test scores for Student {student}: {scores}\n")
            averages_text.insert(END, f"Average score for Student {student}: {average:.2f}\n")

    except ValueError:
        messagebox.showerror("Input Error", "Please enter a valid positive integer for the number of students.")


window = Tk()
window.title("Student Test Score Averager")

Label(window, text="Enter the number of students:").pack()
num_students_entry = Entry(window)
num_students_entry.pack()

Button(window, text="Calculate Averages", command=calculate_averages).pack()
averages_text = Text(window, width=40, height=10)
averages_text.pack()

window.mainloop()
