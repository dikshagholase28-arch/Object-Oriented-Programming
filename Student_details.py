class Student:
    def __init__(self, roll_no, name, marks):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks

    def display(self):
        print(f"Roll No={self.roll_no} Name={self.name} Marks={self.marks}")

s1 = Student(1, "Diksha", 85)
s1.display()

print("----------------------")

s2 = Student(2, "Sakshi", 90)
s2.display()