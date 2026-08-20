import tkinter as tk
from tkinter import ttk

from client import Client
from routine import Routine
from stack import Stack


class GymRoutineApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Gym Routine Manager")
        self.geometry("760x500")
        self.minsize(620, 420)

        self.client = Client(
            "Nicolas",
            "123456789",
            Routine(
                "Chest and Triceps",
                [
                    {"name": "Bench Press", "sets": 4, "repetitions": 10},
                    {"name": "Incline Press", "sets": 3, "repetitions": 12},
                    {"name": "Dips", "sets": 3, "repetitions": 10},
                ],
            ),
        )
        self.history = Stack()
        self.history.push(self.client.routine)

        self._build_ui()
        self.refresh_view()

    def _build_ui(self):
        container = ttk.Frame(self, padding=16)
        container.pack(fill="both", expand=True)

        top = ttk.Frame(container)
        top.pack(fill="x", pady=(0, 12))

        ttk.Label(top, text="Client name:", font=("Segoe UI", 10, "bold")).pack(anchor="w")
        self.name_var = tk.StringVar(value=self.client.name)
        ttk.Label(top, textvariable=self.name_var, font=("Segoe UI", 11)).pack(anchor="w", pady=(2, 8))

        ttk.Label(top, text="Document:", font=("Segoe UI", 10, "bold")).pack(anchor="w")
        self.document_var = tk.StringVar(value=self.client.document)
        ttk.Label(top, textvariable=self.document_var, font=("Segoe UI", 11)).pack(anchor="w")

        buttons = ttk.Frame(container)
        buttons.pack(fill="x", pady=(0, 12))

        ttk.Button(buttons, text="Change routine", command=self.change_routine).pack(side="left", padx=(0, 8))
        ttk.Button(buttons, text="Undo", command=self.undo_routine).pack(side="left")

        content = ttk.Frame(container)
        content.pack(fill="both", expand=True)

        left = ttk.LabelFrame(content, text="Current routine")
        left.pack(side="left", fill="both", expand=True, padx=(0, 12))

        self.routine_text = tk.Text(left, height=16, width=45, wrap="word", font=("Consolas", 10))
        self.routine_text.pack(fill="both", expand=True, padx=8, pady=8)
        self.routine_text.configure(state="disabled")

        right = ttk.LabelFrame(content, text="History")
        right.pack(side="right", fill="y")
        self.history_list = tk.Listbox(right, width=28, height=15, font=("Segoe UI", 10))
        self.history_list.pack(fill="y", expand=True, padx=8, pady=8)

    def _routine_to_text(self, routine):
        lines = [f"Routine: {routine.name}"]
        for exercise in routine.exercises:
            lines.append(
                f"- {exercise['name']} | Sets: {exercise['sets']} | "
                f"Repetitions: {exercise['repetitions']}"
            )
        return "\n".join(lines)

    def refresh_view(self):
        self.name_var.set(self.client.name)
        self.document_var.set(self.client.document)

        self.routine_text.configure(state="normal")
        self.routine_text.delete("1.0", tk.END)
        self.routine_text.insert(tk.END, self._routine_to_text(self.client.routine))
        self.routine_text.configure(state="disabled")

        self.history_list.delete(0, tk.END)
        for index, routine in enumerate(self.history.history, start=1):
            self.history_list.insert(tk.END, f"{index}. {routine.name}")

    def change_routine(self):
        new_routine = Routine(
            "Chest and Biceps",
            [
                {"name": "Bench Press", "sets": 4, "repetitions": 8},
                {"name": "Incline Press", "sets": 4, "repetitions": 10},
                {"name": "Biceps Curl", "sets": 3, "repetitions": 12},
            ],
        )
        self.history.push(self.client.routine)
        self.client.routine = new_routine
        self.refresh_view()

    def undo_routine(self):
        previous_routine = self.history.pop()
        if previous_routine is not None:
            self.client.routine = previous_routine
            self.refresh_view()


if __name__ == "__main__":
    app = GymRoutineApp()
    app.mainloop()
