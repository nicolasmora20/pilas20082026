class Client:
    def __init__(self, name, document, routine):
        self.name = name
        self.document = document
        self.routine = routine

    def show_client(self):
        print(f"\nClient: {self.name}")
        print(f"Document: {self.document}")
        self.routine.show_routine()
