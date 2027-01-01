class Student:
    def __init__(self, roll_no: int, name: str, marks: float):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks

    def display(self) -> str:
        return f"Roll No: {self.roll_no} | Name: {self.name} | Marks: {self.marks}"
