class Stack:
    def __init__(self):
        self.history = []

    def push(self, routine):
        self.history.append(routine)

    def pop(self):
        if not self.is_empty():
            return self.history.pop()
        print("There are no changes to undo.")
        return None

    def peek(self):
        if not self.is_empty():
            return self.history[-1]
        print("The history is empty.")
        return None

    def is_empty(self):
        return len(self.history) == 0

    def show_history(self):
        print("\n--- ROUTINE HISTORY ---")
        if self.is_empty():
            print("(no previous routines saved)")
            return
        for i, routine in enumerate(self.history, start=1):
            print(f"{i}. {routine.name}")
