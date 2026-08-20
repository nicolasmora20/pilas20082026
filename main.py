from client import Client
from routine import Routine
from stack import Stack

routine1 = Routine(
    "Chest and Triceps",
    [
        {"name": "Bench Press", "sets": 4, "repetitions": 10},
        {"name": "Incline Press", "sets": 3, "repetitions": 12},
        {"name": "Dips", "sets": 3, "repetitions": 10}
    ]
)

client = Client(
    "Nicolas",
    "123456789",
    routine1
)

history = Stack()

print("===== INITIAL ROUTINE =====")
client.show_client()

history.push(client.routine)

routine2 = Routine(
    "Chest and Biceps",
    [
        {"name": "Bench Press", "sets": 4, "repetitions": 8},
        {"name": "Incline Press", "sets": 4, "repetitions": 10},
        {"name": "Biceps Curl", "sets": 3, "repetitions": 12}
    ]
)

client.routine = routine2
print("\n===== MODIFIED ROUTINE =====")
client.show_client()

history.show_history()

previous_routine = history.pop()
if previous_routine:
    client.routine = previous_routine
    print("\n===== AFTER UNDO =====")
    client.show_client()
