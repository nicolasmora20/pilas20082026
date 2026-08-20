class Routine:
    def __init__(self, name, exercises):
        self.name = name
        self.exercises = exercises

    def show_routine(self):
        print(f"\nRoutine: {self.name}")
        for exercise in self.exercises:
            print(
                f"- {exercise['name']} | "
                f"Sets: {exercise['sets']} | "
                f"Repetitions: {exercise['repetitions']}"
            )
