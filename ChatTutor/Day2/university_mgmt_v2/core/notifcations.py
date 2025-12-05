# Simple Observer Pattern for students.

class Student:
    def __init__(self, name):
        self.name = name


    def update(self, message):
        print(f"📩 {self.name} received notification: {message}")