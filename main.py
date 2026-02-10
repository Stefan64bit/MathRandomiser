#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import tkinter as tk
from tkinter import ttk, messagebox
import random
from fractions import Fraction
import sys


class MathRandomizer:

    def __init__(self, root):
        self.root = root
        self.root.title("Math Practice")
        self.root.geometry("700x600")

        self.user_entries = []
        self.correct_answers = []

        self.setup_ui()

    # -----------------------
    # Validation
    # -----------------------
    def validate_input(self, value):
        if value == "":
            return True

        if value.count("/") > 1:
            return False

        for c in value:
            if not (c.isdigit() or c == "/"):
                return False

        return True

    # -----------------------
    # UI
    # -----------------------
    def setup_ui(self):

        vcmd = (self.root.register(self.validate_input), "%P")
        self.vcmd = vcmd

        title = tk.Label(
            self.root,
            text="Math Practice Randomizer",
            font=("Arial", 18, "bold")
        )
        title.pack(pady=10)

        settings = tk.LabelFrame(self.root, text="Settings", padx=10, pady=10)
        settings.pack(fill="x", padx=10)

        tk.Label(settings, text="Difficulty:").grid(row=0, column=0, sticky="w")

        self.difficulty_var = tk.StringVar(value="Medium")
        self.diff_combo = ttk.Combobox(
            settings,
            textvariable=self.difficulty_var,
            values=["Easy", "Medium", "Hard"],
            state="readonly",
            width=10
        )
        self.diff_combo.grid(row=0, column=1, sticky="w", padx=5)

        tk.Label(settings, text="Problem Types:").grid(row=1, column=0, sticky="nw")

        self.type_vars = {}
        types = ["Addition", "Subtraction", "Multiplication", "Division", "Fractions"]

        type_frame = tk.Frame(settings)
        type_frame.grid(row=1, column=1, sticky="w")

        for i, t in enumerate(types):
            var = tk.BooleanVar(value=True)
            self.type_vars[t] = var
            tk.Checkbutton(type_frame, text=t, variable=var).grid(
                row=i, column=0, sticky="w"
            )

        self.generate_btn = tk.Button(
            self.root,
            text="Generate Problems",
            command=self.generate_problems
        )
        self.generate_btn.pack(pady=10)

        self.problem_area = tk.Frame(self.root)
        self.problem_area.pack(fill="both", expand=True, padx=15)

        self.submit_btn = tk.Button(
            self.root,
            text="Submit Answers",
            command=self.check_answers,
            state="disabled"
        )
        self.submit_btn.pack(pady=10)

    # -----------------------
    # Generation
    # -----------------------
    def generate_problems(self):

        print("\n=== GENERATING PROBLEMS ===")

        for w in self.problem_area.winfo_children():
            w.destroy()

        self.user_entries.clear()
        self.correct_answers.clear()

        selected = [t for t, v in self.type_vars.items() if v.get()]

        if not selected:
            messagebox.showerror("Error", "Select at least one problem type.")
            return

        diff = self.difficulty_var.get()

        for i in range(5):

            ptype = random.choice(selected)
            text, answer = self.create_problem(ptype, diff)

            print(f"Problem {i+1}: {text}  | answer = {answer}")

            row = tk.Frame(self.problem_area)
            row.pack(fill="x", pady=5)

            lbl = tk.Label(
                row,
                text=text,
                font=("Arial", 13),
                anchor="w"
            )
            lbl.pack(side="left", padx=5)

            entry = tk.Entry(
                row,
                width=10,
                font=("Arial", 13),

                # macOS dark mode visibility fix
                bg="white",
                fg="black",
                insertbackground="black",

                validate="key",
                validatecommand=self.vcmd,

                relief="solid",
                bd=2
            )
            entry.pack(side="right", padx=5)

            self.user_entries.append(entry)
            self.correct_answers.append(str(answer))

        self.submit_btn.config(state="normal")

    # -----------------------
    # Problem creation
    # -----------------------
    def create_problem(self, ptype, difficulty):

        if difficulty == "Easy":
            lo, hi = 1, 10
        elif difficulty == "Medium":
            lo, hi = 1, 50
        else:
            lo, hi = 1, 100

        if ptype == "Addition":
            a = random.randint(lo, hi)
            b = random.randint(lo, hi)
            return f"{a} + {b} = ?", a + b

        if ptype == "Subtraction":
            a = random.randint(lo, hi)
            b = random.randint(lo, a)
            return f"{a} - {b} = ?", a - b

        if ptype == "Multiplication":
            if difficulty == "Easy":
                a = random.randint(1, 10)
                b = random.randint(1, 10)
            elif difficulty == "Medium":
                a = random.randint(1, 12)
                b = random.randint(1, 12)
            else:
                a = random.randint(1, 20)
                b = random.randint(1, 20)

            return f"{a} * {b} = ?", a * b

        if ptype == "Division":

            if difficulty == "Easy":
                b = random.randint(2, 10)
                res = random.randint(1, 10)
            elif difficulty == "Medium":
                b = random.randint(2, 12)
                res = random.randint(1, 12)
            else:
                b = random.randint(2, 15)
                res = random.randint(1, 15)

            a = b * res
            return f"{a} / {b} = ?", res

        if ptype == "Fractions":

            if difficulty == "Easy":
                d = random.randint(2, 8)
                n1 = random.randint(1, d - 1)
                n2 = random.randint(1, d - 1)

                op = random.choice(["+", "-"])

                if op == "+":
                    r = Fraction(n1, d) + Fraction(n2, d)
                    text = f"{n1}/{d} + {n2}/{d} = ?"
                else:
                    if n1 < n2:
                        n1, n2 = n2, n1
                    r = Fraction(n1, d) - Fraction(n2, d)
                    text = f"{n1}/{d} - {n2}/{d} = ?"

            else:
                d1 = random.randint(2, 6 if difficulty == "Medium" else 10)
                d2 = random.randint(2, 6 if difficulty == "Medium" else 10)

                n1 = random.randint(1, d1 - 1)
                n2 = random.randint(1, d2 - 1)

                f1 = Fraction(n1, d1)
                f2 = Fraction(n2, d2)

                op = random.choice(["+", "-"])

                if op == "+":
                    r = f1 + f2
                    text = f"{n1}/{d1} + {n2}/{d2} = ?"
                else:
                    if f1 < f2:
                        f1, f2 = f2, f1
                        n1, d1, n2, d2 = n2, d2, n1, d1

                    r = f1 - f2
                    text = f"{n1}/{d1} - {n2}/{d2} = ?"

            if r.denominator == 1:
                return text, r.numerator
            else:
                return text, f"{r.numerator}/{r.denominator}"

    # -----------------------
    # Checking
    # -----------------------
    def check_answers(self):

        print("\n=== CHECKING ANSWERS ===")

        all_ok = True

        for i, (entry, correct) in enumerate(
                zip(self.user_entries, self.correct_answers)):

            user = entry.get().strip()

            print(f"Problem {i+1}: user='{user}'  correct='{correct}'")

            if not user:
                entry.config(bg="lightcoral")
                all_ok = False
                continue

            try:
                if "/" in correct:
                    ok = user == correct
                else:
                    ok = int(user) == int(correct)

            except Exception as e:
                print("  parse error:", e)
                ok = False

            if ok:
                entry.config(bg="lightgreen")
            else:
                entry.config(bg="lightcoral")
                all_ok = False

        print("ALL CORRECT =", all_ok)

        if all_ok:
            messagebox.showinfo("Perfect", "All answers are correct!")
            print("EXITING APP")
            sys.exit(0)
        else:
            print("REGENERATING NEW PROBLEMS")
            self.generate_problems()


if __name__ == "__main__":
    root = tk.Tk()
    app = MathRandomizer(root)
    root.mainloop()
